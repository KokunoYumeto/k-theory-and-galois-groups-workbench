#!/usr/bin/env python3
"""GPT-6 Astra Pro: new exact linear checks for the cyclic-covering formulas.
Requires python-flint and SymPy. No original historical fixtures were recovered.
"""
from pathlib import Path
from math import gcd
import json,time
from flint import nmod_mat,fmpz_mat
import sympy as sp
from sympy.matrices.normalforms import smith_normal_form

def rank_mod(rows,p):return nmod_mat([[x%p for x in r] for r in rows],p).rank()

def cyclic_case(M,p):
    # All Laurent monomials X^aY^b, with exponents reduced modulo M.
    mons=[(a,b) for a in range(M) for b in range(M)];d=len(mons)
    def image(a,b):
        out=[0]*(3*M)
        for block,e in enumerate((a,b,a-b)):
            out[block*M+(e+1)%M]+=1;out[block*M+e%M]-=1
        return out
    R=[[0]*d for _ in range(3*M)];E=[[0]*d for _ in range(6*M)]
    for col,(a,b) in enumerate(mons):
        u=image(a,b);v=image(b,a)
        # Antisymmetry and the cyclic hexagon from the printed commutator-module substitutions.
        cyc=[u0+v0+w0 for u0,v0,w0 in zip(u,image(-1-b,a-1-b),image(b-a,-1-a))]
        for i in range(3*M):R[i][col]=u[i];E[i][col]=u[i]-v[i];E[i+3*M][col]=cyc[i]
    rkR=rank_mod(R,p);rkE=rank_mod(E,p)
    # E factors through the quotient represented by R; check this directly.
    assert rank_mod(R+E,p)==rkR
    dim=rkR-rkE
    assert dim==M//2,(M,p,rkR,rkE,dim)
    # Independent coefficients of symmetric augmentation elements (including p|M).
    symmetric=[]
    for j in range(1,M//2+1):
        v=[0]*M;v[j%M]+=1;v[-j%M]+=1;v[0]-=2;symmetric.append(v)
    assert rank_mod(symmetric,p)==dim
    # Evaluate the explicit lifting polynomial A_j from the submitted proof exactly
    # in Z[X^+-1,Y^+-1]/(X^M-1,Y^M-1), without any division in F_p[C_M].
    def add(a,b,scale=1):
        o=dict(a)
        for k,v in b.items():o[k]=o.get(k,0)+scale*v
        return {k:v for k,v in o.items() if v}
    def mul(a,b):
        o={}
        for (i,j),v in a.items():
            for (k,l),w in b.items():o[((i+k)%M,(j+l)%M)]=o.get(((i+k)%M,(j+l)%M),0)+v*w
        return {k:v for k,v in o.items() if v}
    lifts=[]
    for j in range(1,M//2+1):
        # (X^j+X^-j-2)/(X-1)=sum_(0..j-1)X^i - sum_(-j..-1)X^i.
        S={}
        for i in range(j):S[i%M]=S.get(i%M,0)+1
        for i in range(-j,0):S[i%M]=S.get(i%M,0)-1
        A=add({(i,0):v for i,v in S.items()},{(0,i):v for i,v in S.items()})
        T={(i,0):1 for i in range(j)}
        correction=mul(mul(mul({(1,0):1,(0,0):-1},{(0,1):1,(0,0):-1}),{((1-j)%M,0):1}),mul(T,T))
        A=add(A,correction,-1);vec=[A.get(ab,0) for ab in mons]
        e=[sum(x*y for x,y in zip(row,vec)) for row in E]
        assert all(x%p==0 for x in e)
        rv=[sum(x*y for x,y in zip(row,vec))%p for row in R]
        expected=[x%p for x in symmetric[j-1]]*2+[0]*M
        assert rv==expected,(M,p,j,rv,expected)
        lifts.append({'j':j,'terms':[[a,b,c] for (a,b),c in sorted(A.items())]})
    all_m=all_multipliers(M,p,rkR)
    return {'M':M,'n':p,'all_admissible_m':all_m,'total_hexagon_pairs':sum(c['hexagon_pairs'] for c in all_m),'ambient_monomials':d,'commutator_image_dimension':rkR,'hexagon_constraint_rank':rkE,'multiplier_one_dimension':dim,'multiplier_one_count':p**dim,'lifts':lifts}

def all_multipliers(M,p,commutator_rank):
    # Full affine hexagons in the actual metabelian commutator quotient.
    # Independent word-level Schreier coordinates are used here, rather than
    # reusing the specialized multiplier-one Laurent-polynomial equations above.
    from check_coinvariants import coordinates,substitute,iv
    w=[1,2,-1,-2]
    def data(word):
        c=coordinates(word,M)
        assert all(c[(j+1)*(M+1)-1]==0 for j in range(3))
        return sum((c[j*(M+1):j*(M+1)+M] for j in range(3)),[])
    columns=[]
    for a in range(M):
        for b in range(M):
            h=[1]*a+[2]*b;f=h+w+iv(h)
            columns.append([data(f),data(substitute(f,{1:[2],2:[1]})),
                            data(substitute(f,{1:[-2,-1],2:[1]})),
                            data(substitute(f,{1:[2],2:[-2,-1]}))])
    R=list(map(list,zip(*(c[0] for c in columns))))
    assert rank_mod(R,p)==commutator_rank
    first=list(map(list,zip(*([a+b for a,b in zip(c[0],c[1])] for c in columns))))
    def shifted(v,a,b):
        return [v[j*M+(i-shift)%M] for j,shift in enumerate((a,-b,b-a)) for i in range(M)]
    cases=[]
    for m in range(M*p):
        lam=2*m+1
        if gcd(lam,M*p)!=1:continue
        base=data([1]*m+[-2,-1]*m+[2]*m)
        second=list(map(list,zip(*([a+b+d for a,b,d in zip(shifted(c[2],m,0),shifted(c[3],0,-m),c[0])] for c in columns))))
        E=first+second;rhs=[0]*(3*M)+[-a for a in base]
        rk=rank_mod(E,p);aug=rank_mod([row+[v] for row,v in zip(E,rhs)],p)
        assert rk==aug and commutator_rank-rk==M//2
        cases.append({'m':m,'lambda_mod_2Mn':lam,'constraint_rank':rk,'augmented_rank':aug,'hexagon_pairs':p**(M//2)})
    assert len(cases)==sum(gcd(a,2*M*p)==1 for a in range(2*M*p))
    return cases

def distribution(M):
    rows=[]
    for j in range(1,M):
        a=[0]*(M-1);a[j-1]+=1;a[M-j-1]-=1;rows.append(a)
    for d in sp.divisors(M):
        d=int(d)
        if not 1<d<M:continue
        for i in range(1,M//d):
            a=[0]*(M-1);a[d*i-1]+=1
            for j in range(1,M):
                if (j-i)%(M//d)==0:a[j-1]-=1
            rows.append(a)
    s=smith_normal_form(sp.Matrix(rows),domain=sp.ZZ)
    inv=[abs(int(s[i,i])) for i in range(min(s.shape)) if s[i,i]]
    tors=[x for x in inv if x>1];rank=M-1-len(inv)
    expect=1 if M==2 else int(sp.totient(M))//2+len(sp.factorint(M))-1
    assert rank==expect,(M,rank,expect)
    assert all(x&(x-1)==0 for x in tors),(M,tors)
    return {'M':M,'generators':M-1,'relation_rows':len(rows),'relation_rank':len(inv),'free_rank':rank,'expected_rank':expect,'nonunit_invariant_factors':tors}

def main():
    start=time.perf_counter()
    # Explicit replacement suite: ALL 30 pairs, rather than inventing the 14 unspecified historical inputs.
    cyc=[cyclic_case(M,p) for M in range(2,17) for p in (3,5)]
    dist=[distribution(M) for M in range(2,67)]
    r={'provenance':'New implementation and explicit range; not replay of unidentified historical 14 pairs.','cyclic_cases':cyc,'distribution_cases':dist,'status':'PASS','elapsed_seconds':time.perf_counter()-start}
    Path(__file__).with_name('cyclic_linear_results.json').write_text(json.dumps(r,indent=2)+'\n')
    print(json.dumps({'status':'PASS','cyclic_cases':len(cyc),'distribution_cases':len(dist),'nontrivial_torsion_cases':[x for x in dist if x['nonunit_invariant_factors']],'elapsed_seconds':r['elapsed_seconds']},indent=2))
if __name__=='__main__':main()

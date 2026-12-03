#!/usr/bin/env python3
"""GPT-6 Astra Pro: integral free-Lie checks of the THREE displayed grt equations.
No cabling equation is added. A Lyndon Z-basis is embedded in the free associative
algebra. The pentagon is evaluated in t4 = t3 semidirect Lie(x=t14,y=t24,z=t34).
All coefficients are integers; exact FLINT rational ranks and ranks mod 2,3,5,7,11
are compared. This is new code after reading the submitted assertion.
"""
from pathlib import Path
from functools import lru_cache
from itertools import product
import json,time,hashlib
from flint import fmpz_mat,nmod_mat

# Homogeneous associative polynomials are dict(base-encoded word -> Z coefficient).
def add(*ps):
    out={}
    for scale,p in ps:
        for w,c in p.items():out[w]=out.get(w,0)+scale*c
    return {w:c for w,c in out.items() if c}

def bracket(A,da,B,db,base):
    out={};pa=base**da;pb=base**db
    for a,c in A.items():
        for b,d in B.items():
            out[a*pb+b]=out.get(a*pb+b,0)+c*d
            out[b*pa+a]=out.get(b*pa+a,0)-d*c
    return {w:c for w,c in out.items() if c}

@lru_cache(None)
def lyndon(w):return all(w<w[i:]+w[:i] for i in range(1,len(w)))
@lru_cache(None)
def split(w):
    assert len(w)>1
    i=next(i for i in range(1,len(w)) if lyndon(w[i:]))
    assert lyndon(w[:i]);return w[:i],w[i:]

def derive(P,degree,D,d):
    """D has homogeneous degree d and D(letter) has degree d+1."""
    out={}
    for word,c in P.items():
        for j in range(degree):
            tail=degree-j-1;powtail=3**tail
            left,rest=divmod(word,3**(tail+1));letter,right=divmod(rest,powtail)
            head=left*3**(d+1+tail)+right
            for image,v in D[letter].items():
                k=head+image*powtail;out[k]=out.get(k,0)+c*v
    return {w:c for w,c in out.items() if c}

x,y,z={0:1},{1:1},{2:1}
xy=bracket(x,1,y,1,3);yz=bracket(y,1,z,1,3)
D0=(xy,{w:-c for w,c in xy.items()},{})
D1=({},yz,{w:-c for w,c in yz.items()})

@lru_cache(None)
def derivation(w):
    if len(w)==1:return D0 if w[0]==0 else D1
    u,v=split(w);Du,Dv=derivation(u),derivation(v)
    return tuple(add((1,derive(Dv[i],len(v)+1,Du,len(u))),(-1,derive(Du[i],len(u)+1,Dv,len(v)))) for i in range(3))

@lru_cache(None)
def mixed(w):
    """Free-Lie(3) component of w(t12,t23+t24)."""
    if len(w)==1:return {} if w[0]==0 else y
    u,v=split(w);U,V=mixed(u),mixed(v)
    return add((1,derive(V,len(v),derivation(u),len(u))),(-1,derive(U,len(u),derivation(v),len(v))),(1,bracket(U,len(u),V,len(v),3)))

subs2=[({0:1},{1:1}),({1:1},{0:1}),({1:1},{0:-1,1:-1}),({0:-1,1:-1},{0:1})]
subs3=[({1:-1,2:-1},{2:1}),({0:-1,1:-1,2:-1},{1:1,2:1}),({0:-1,1:-1,2:-1},{2:1})]
@lru_cache(None)
def evaluate(w,base,tag):
    a,b=(subs2 if base==2 else subs3)[tag]
    if len(w)==1:return a if w[0]==0 else b
    u,v=split(w);return bracket(evaluate(u,base,tag),len(u),evaluate(v,base,tag),len(v),base)

def polynomial(w,base,tag):
    # Avoid caching degree-ten outputs (the proper Lyndon subwords remain cached).
    if len(w)==1:return evaluate(w,base,tag)
    u,v=split(w);return bracket(evaluate(u,base,tag),len(u),evaluate(v,base,tag),len(v),base)

def column(w):
    a=polynomial(w,2,0)
    anti=add((1,a),(1,polynomial(w,2,1)))
    cyc=add((1,a),(1,polynomial(w,2,2)),(1,polynomial(w,2,3)))
    # t3-components psi(t12,t23) cancel. The other three terms become inner
    # derivations on a free subalgebra, giving these exact substitutions.
    pent=add((1,polynomial(w,3,0)),(1,polynomial(w,3,1)),(-1,polynomial(w,3,2)),(-1,mixed(w)))
    return {**{('a',i):c for i,c in anti.items()},**{('c',i):c for i,c in cyc.items()},**{('p',i):c for i,c in pent.items()}}

def run_degree(n):
    t=time.perf_counter();basis=[w for w in product(range(2),repeat=n) if lyndon(w)];cols=[column(w) for w in basis]
    keys=sorted(set().union(*(c.keys() for c in cols)));rows=[[c.get(k,0) for c in cols] for k in keys]
    A=fmpz_mat(rows) if rows else fmpz_mat(0,len(basis))
    rank=A.rank();N,nullity=A.nullspace();assert nullity==len(basis)-rank and (A*N).is_zero()
    dims={str(p):len(basis)-nmod_mat(rows,p).rank() for p in (2,3,5,7,11)} if rows else {str(p):len(basis) for p in (2,3,5,7,11)}
    # The kernel over Z is saturated. Its reduction has rank equal to rank_Q kernel;
    # thus a modular nullity increase is precisely a nonliftable solution of these
    # integral homogeneous equations. Primitive FLINT vectors themselves need not
    # form a saturated lattice basis; we do NOT use them to count lift dimensions.
    result={'degree':n,'lyndon_basis':[''.join('xy'[i] for i in w) for w in basis],'basis_dimension':len(basis),'nonzero_equation_rows':len(rows),'rational_rank':rank,'rational_nullity':nullity,'modular_nullities':dims,'matrix_sha256':hashlib.sha256(json.dumps(rows,separators=(',',':')).encode()).hexdigest(),'elapsed_seconds':time.perf_counter()-t}
    assert dims['2']==nullity,('mod2-extra',result)
    if n+1 in (3,5,7,11):assert dims[str(n+1)]>nullity,('missing-odd-extra',result)
    # Save the full integral matrix compressed, so the exact rank problem is replayable
    # independently of the Lie evaluator without dumping huge human-readable tables.
    import gzip
    dest=Path(__file__).with_name('free_lie_matrices');dest.mkdir(exist_ok=True)
    with gzip.open(dest/f'degree_{n}.json.gz','wt',encoding='utf-8') as f:json.dump({'degree':n,'basis':result['lyndon_basis'],'row_keys':keys,'matrix':rows},f,separators=(',',':'))
    print(json.dumps({k:v for k,v in result.items() if k!='lyndon_basis'}),flush=True)
    return result

def main():
    start=time.perf_counter();records=[]
    for n in range(2,11):records.append(run_degree(n))
    result={'provenance':'New integral Lyndon-basis implementation; no original script or historical fixture recovered.','equations':['antisymmetry','three-cycle with z=-x-y','infinitesimal braid pentagon'],'cabling_equation_included':False,'degrees':records,'status':'PASS','elapsed_seconds':time.perf_counter()-start}
    Path(__file__).with_name('free_lie_results.json').write_text(json.dumps(result,indent=2)+'\n')
if __name__=='__main__':main()

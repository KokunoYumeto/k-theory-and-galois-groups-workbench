#!/usr/bin/env python3
"""GPT-6 Astra Pro: new exact Schreier/Fox model for cyclic-target coinvariants.
Explicit replacement suite M=2,...,6, coefficient primes7 and11. The original
reported M<=6 run did not specify its coefficient moduli. No historical replay
is claimed. Matrices use python-flint exact finite-field arithmetic.
"""
from pathlib import Path
import json,time
from flint import nmod_mat

# Words use 1=x,2=y and negative integers for inverses.
def iv(w):return [-a for a in reversed(w)]
def substitute(w,images):return sum((images[a] if a>0 else iv(images[-a]) for a in w),[])
THETA={1:[2],2:[1]};TAU={1:[2],2:[-2,-1]}

def r_coordinates(word,M):
    # Schreier abelianization of ker(F2 -> C_M), x->1,y->0.
    a=0;out=[0]*(M+1)
    for letter in word:
        if letter==1:
            if a==M-1:out[M]+=1
            a=(a+1)%M
        elif letter==-1:
            if a==0:out[M]-=1
            a=(a-1)%M
        else:out[a]+=1 if letter==2 else -1
    assert a==0
    return out

def coordinates(word,M):
    out=[]
    for _ in range(3):out+=r_coordinates(word,M);word=substitute(word,TAU)
    return out

def schreier_basis(M):
    def rep(a,b):return [1]*a+[2]*b
    words=[];edges=[]
    for a in range(M):
        for b in range(M):
            for letter in (1,2):
                # Tree edges: x along b=0 without wrap, y at every a without wrap.
                is_tree=(letter==1 and b==0 and a<M-1) or (letter==2 and b<M-1)
                if is_tree:continue
                aa=(a+(letter==1))%M;bb=(b+(letter==2))%M
                words.append(rep(a,b)+[letter]+iv(rep(aa,bb)));edges.append((a,b,letter))
    assert len(words)==M*M+1
    return words,edges

def pivots(A):
    R,r=A.rref();cols=[]
    for i in range(r):cols.append(next(j for j in range(R.ncols()) if R[i,j]))
    return cols

def exterior_square(T):
    n=T.nrows();p=T.modulus();pairs=[(i,j) for i in range(n) for j in range(i+1,n)]
    return nmod_mat([[T[a,i]*T[b,j]-T[a,j]*T[b,i] for i,j in pairs] for a,b in pairs],p)

def matrix_list(A):return [[int(A[i,j]) for j in range(A.ncols())] for i in range(A.nrows())]
def matrix_power(A,n):
    p=A.modulus();r=nmod_mat([[int(i==j) for j in range(A.nrows())] for i in range(A.nrows())],p)
    while n:
        if n&1:r=r*A
        A=A*A;n//=2
    return r

def run_case(M,p):
    words,edges=schreier_basis(M);cols=[coordinates(w,M) for w in words]
    C=nmod_mat(list(map(list,zip(*cols))),p);r=C.rank();assert r==3*M-1
    chosen=pivots(C);B=nmod_mat([[C[i,j] for j in chosen] for i in range(C.nrows())],p)
    rows=pivots(B.transpose());square=nmod_mat([[B[i,j] for j in range(r)] for i in rows],p);Bi=square.inv()
    actions=[]
    for images in (THETA,TAU):
        all_image=nmod_mat(list(map(list,zip(*(coordinates(substitute(w,images),M) for w in words)))),p)
        wanted=nmod_mat([[all_image[i,j] for j in chosen] for i in range(C.nrows())],p)
        T=Bi*nmod_mat([[wanted[i,j] for j in range(r)] for i in rows],p)
        assert B*T==wanted
        # All Schreier generators, including the dependent ones, obey the same action.
        coefficients=Bi*nmod_mat([[C[i,j] for j in range(C.ncols())] for i in rows],p)
        assert B*T*coefficients==all_image
        actions.append(T)
    S,R=actions;I=matrix_power(S,0)
    assert S*S==I and R*R*R==I and matrix_power(S*R,2*M)==I
    exterior=[exterior_square(T) for T in actions];d=r*(r-1)//2
    relation=[]
    for T in exterior:
        relation+= [[int(T[i,j])-int(i==j) for i in range(d)] for j in range(d)]
    rk=nmod_mat(relation,p).rank();assert rk==d
    return {'M':M,'coefficient_prime':p,'schreier_rank':len(words),'A_dimension':r,'exterior_dimension':d,'coinvariant_relation_rank':rk,'coinvariant_dimension':d-rk,'schreier_words':words,'chosen_basis_columns':chosen,'theta_matrix':matrix_list(S),'tau_matrix':matrix_list(R)}

def main():
    t=time.perf_counter();cases=[run_case(M,p) for M in range(2,7) for p in (7,11)]
    result={'provenance':'New exact suite with explicit M and coefficient primes; original unspecified M<=6 experiments not replayed.','cases':cases,'status':'PASS','elapsed_seconds':time.perf_counter()-t}
    Path(__file__).with_name('coinvariants_results.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'status':'PASS','cases':len(cases),'dimensions':[(r['M'],r['coefficient_prime'],r['A_dimension'],r['coinvariant_dimension']) for r in cases],'elapsed_seconds':result['elapsed_seconds']},indent=2))
if __name__=='__main__':main()

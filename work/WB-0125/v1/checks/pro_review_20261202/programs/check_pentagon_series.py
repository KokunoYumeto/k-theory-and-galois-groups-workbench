#!/usr/bin/env python3
"""GPT-6 Astra Pro: new exact Artin/Magnus check of the displayed B pentagon.
Integer noncommutative series in four variables, truncated in total degree four.
The test verifies equality of the two braid actions through degree four. Together
with the injective associated graded Artin action of pure braids this proves that
the quotient of the two sides belongs to gamma_4(PB4); this script alone does not
assert a universal theorem identifying the group filtration.
"""
from pathlib import Path
import json,time,hashlib
D=4
ONE={():1}
X=[{(i,):1} for i in range(4)]

def add(a,b,scale=1):
    z=dict(a)
    for w,c in b.items():z[w]=z.get(w,0)+scale*c
    return {w:c for w,c in z.items() if c}

def mul(a,b):
    z={}
    for u,c in a.items():
        for v,d in b.items():
            if len(u)+len(v)<=D:z[u+v]=z.get(u+v,0)+c*d
    return {w:c for w,c in z.items() if c}

def inverse(a):
    assert a.get((),0)==1
    h=add(a,ONE,-1);z=dict(ONE);power=dict(ONE)
    for j in range(1,D+1):power=mul(power,h);z=add(z,power,(-1)**j)
    assert mul(a,z)==ONE==mul(z,a)
    return z

G=[add(ONE,x) for x in X]
ID=tuple(G)
def compose(A,B):
    variables=[add(a,ONE,-1) for a in A];cache={():ONE}
    def monomial(w):
        if w not in cache:cache[w]=mul(monomial(w[:-1]),variables[w[-1]])
        return cache[w]
    def substitute(p):
        z={}
        for w,c in p.items():z=add(z,monomial(w),c)
        return z
    return tuple(substitute(b) for b in B)

def braid_word(word):
    z=ID
    for s in word:z=compose(z,S[s])
    return z

def inverse_word(word):return [-s for s in reversed(word)]
def product_word(*words):return sum((list(w) for w in words),[])
def comm_word(a,b):return product_word(a,b,inverse_word(a),inverse_word(b))
S={}
for i in range(3):
    s=list(G);s[i]=mul(mul(G[i],G[i+1]),inverse(G[i]));s[i+1]=G[i];S[i+1]=tuple(s)
    t=list(G);t[i]=G[i+1];t[i+1]=mul(mul(inverse(G[i+1]),G[i]),G[i+1]);S[-i-1]=tuple(t)
    assert compose(S[i+1],S[-i-1])==ID==compose(S[-i-1],S[i+1])
for i in (1,2):assert braid_word([i,i+1,i])==braid_word([i+1,i,i+1])
assert braid_word([1,3])==braid_word([3,1])

def main():
    t=time.perf_counter();pure={}
    for i in range(1,4):
        for j in range(i+1,5):
            h=list(range(j-1,i,-1));pure[i,j]=h+[i,i]+inverse_word(h)
    a=pure[1,2];b=pure[2,3];c=pure[3,4];u=pure[1,3];v=pure[2,4]
    values=[comm_word(a,b),comm_word(b,c),comm_word(a+u,v+c),comm_word(a,b+v),comm_word(u+b,c)]
    left=values[1]+values[2]+values[0];right=values[3]+values[4]
    L=braid_word(left);R=braid_word(right);assert L==R
    # The correction term in the automorphism begins no earlier than degree five.
    # Record actual nonidentity action data of the equal sides, avoiding a vacuous test.
    terms=[{str(d):sum(len(w)==d and c!=0 for w,c in p.items()) for d in range(D+1)} for p in L]
    assert L!=ID
    r={'provenance':'New exact implementation from displayed coface maps; historical script unavailable.','truncation_total_degree':D,'coface_commutator_braid_words':values,'left_braid_word':left,'right_braid_word':right,'left_right_actions_equal':True,'common_action_is_identity':False,'common_action_nonzero_terms_by_degree':terms,'pure_braid_generators':{f'x{i}{j}':w for (i,j),w in pure.items()},'status':'PASS','elapsed_seconds':time.perf_counter()-t}
    Path(__file__).with_name('pentagon_series_results.json').write_text(json.dumps(r,indent=2)+'\n');print(json.dumps(r,indent=2))
if __name__=='__main__':main()

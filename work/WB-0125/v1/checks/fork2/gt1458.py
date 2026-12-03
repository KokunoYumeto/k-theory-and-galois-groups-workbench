# Independent check of Proposition 9.1 (fork 2): the group B_3/N of order 1458 and its GT-shadows; coset enumeration by sympy, not fork 2's program (main, Claude Opus 5.5 at effort max, 1 Dec 2026)
import sympy, time, itertools
from sympy.combinatorics.free_groups import free_group
from sympy.combinatorics.fp_groups import FpGroup
F,s,t=free_group("s,t")
x,y=s**2,t**2
def com(a,b): return a*b*a**-1*b**-1
c0=(s*t)**3
w=com(x,y)
rels=[s*t*s*(t*s*t)**-1, c0, s**18, w**3, com(w,x), com(w,y)]
G=FpGroup(F,rels)
t0=time.time()
H=G.subgroup([]) if False else None
C=G.coset_enumeration([],max_cosets=4000) if hasattr(G,'coset_enumeration') else None
print("enum",time.time()-t0)
C.compress(); C.standardize()
n=len(C.table); print("order",n)
perm={}
for g,gen in ((s,s),(t,t)):
    perm[str(g)]=None
import pickle
# generator permutations: column of generator in table
A=C.A; gi={str(a):i for i,a in enumerate(A)}
print(A)
S=tuple(C.table[k][gi['s']] for k in range(n)); T=tuple(C.table[k][gi['t']] for k in range(n))
pickle.dump((n,S,T),open('gt1458.pkl','wb'))
print(len(set(S)),len(set(T)))

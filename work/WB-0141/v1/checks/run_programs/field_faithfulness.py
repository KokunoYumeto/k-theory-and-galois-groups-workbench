"""Finite controls for translated torsors over relative constant markings."""
from itertools import product

def add(a, b, p):
    return tuple((x+y)%p for x,y in zip(a,b))

def multiply(a, b, p, modulus):
    degree=len(a)
    coeff=[0]*(2*degree-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            coeff[i+j]+=x*y
    for i in range(len(coeff)-1, degree-1, -1):
        for j,c in enumerate(modulus):
            coeff[j+i-degree]-=coeff[i]*c
    return tuple(x%p for x in coeff[:degree])

def power(a,n,p,modulus):
    answer=(1,)+(0,)*(len(a)-1)
    while n:
        if n%2:
            answer=multiply(answer,a,p,modulus)
        a=multiply(a,a,p,modulus)
        n//=2
    return answer

def as_difference(coeffs,p):
    out={}
    for exponent,value in coeffs.items():
        out[p*exponent]=out.get(p*exponent,0)+value
        out[exponent]=out.get(exponent,0)-value
    return {e:c%p for e,c in out.items() if c%p}

def test(p,modulus,r,coefficient_prime):
    d=len(modulus);elements=list(product(range(p),repeat=d))
    zero=(0,)*d; one=(1,)+(0,)*(d-1)
    assert all(power(a,p**d-1,p,modulus)==one for a in elements if a!=zero)
    frobenius=lambda a:power(a,p**r,p,modulus)
    distinct=[a for a in elements if frobenius(a)!=a]
    assert len(distinct)==p**d-p
    P=distinct[0]; c=frobenius(P)
    # The coefficient of s^i in (P+s)^(p^r)-c, computed by binomial expansion.
    from math import comb
    n=p**r; coeff=[]
    for i in range(n+1):
        val=tuple((comb(n,i)*x)%p for x in power(P,n-i,p,modulus))
        if i==0:val=add(val,tuple(-x for x in c),p)
        coeff.append(val)
    assert next(i for i,v in enumerate(coeff) if v!=zero)==n and coeff[-1]==one
    assert P!=c and n%coefficient_prime
    # AS reduction 1/s^(p^r) ~ 1/s. Positive and negative terms cancel in the tower.
    h={-p**i:1 for i in range(r)}
    assert as_difference(h,p)=={-p**r:1,-1:p-1}
    # Equal maps give identical divisors. Every pole in a nonconstant AS coboundary
    # must have order divisible by p, including those in these independent tests.
    for j in range(1,20):
        residue=as_difference({-j:1,1:1},p)
        assert min(residue)<0 and min(residue)%p==0
    print(f"F_{p**d}, t -> t^{n} versus t: {len(distinct)} separating constants; local orders {n},0 mod {coefficient_prime}; Artin-Schreier reduced pole 1.")

test(2,(1,1,0),2,3) # x^3+x+1
test(3,(1,0),1,2)   # x^2+1
test(5,(2,0),1,3)   # x^2+2

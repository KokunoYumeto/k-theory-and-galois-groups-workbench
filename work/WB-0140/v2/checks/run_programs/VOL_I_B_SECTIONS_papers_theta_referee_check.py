"""Referee's independent finite computations, written from the displayed equations."""
from itertools import product
from math import isqrt


def pmul(a,b):
    ans=0
    while b:
        if b&1: ans ^= a
        b >>= 1; a <<= 1
    return ans


def mod(a,poly):
    while a.bit_length() >= poly.bit_length():
        a ^= poly << (a.bit_length()-poly.bit_length())
    return a


def pgcd(a,b):
    while b: a,b=b,mod(a,b)
    return a


def verify_norms():
    for poly,n in [(0b10011,13),(0b1011,15),(0b111,7)]:
        order=1<<(poly.bit_length()-1)
        def mul(a,b): return mod(pmul(a,b),poly)
        def pw(a,k):
            out=1
            for _ in range(k):out=mul(out,a)
            return out
        def product_poly(a,b):
            out=[0]*(len(a)+len(b)-1)
            for i,x in enumerate(a):
                for j,y in enumerate(b):
                    out[i+j]^=mul(x,y)
            return out
        def add_poly(*groups):
            out=[0]*max(map(len,groups))
            for g in groups:
                for i,x in enumerate(g):out[i]^=x
            while out and out[-1]==0:out.pop()
            return out
        def value(f,r):
            s=0
            for v in f[::-1]:s=mul(s,r)^v
            return s
        if n==13:
            u=next(a for a in range(order) if pw(a,2)^a^1==0)
            v=next(a for a in range(order) if pw(a,2)^mul(pw(u,2),a)^1==0)
            A=[pw(u,2),u,mul(u,v)^1,mul(u,v^1),u,mul(pw(u,2),v),mul(u,v^1)]
            B=[1,1,0,u,1]; f=[0,1,0,0,0,1]; r=u;y=v
        elif n==15:
            z=2; zz=pw(z,2)
            A=[z,z^1,zz^z,zz^z^1,zz^z,0,zz^1,zz^z^1]
            B=[1,z^1,zz,zz^z,zz^z^1,1]; f=[0,1,0,z^1,0,1];r=zz;y=z
            assert pw(r,4)==z!=1
        else:
            u=2; A=[0,1]; B=[u,1]; f=[u,u,pw(u,2),u,1,1]; r=1; y=u
        norm=add_poly(product_poly(A,A),[0,0]+product_poly(A,B),product_poly(f,product_poly(B,B)))
        expected=[1]
        for _ in range(n):expected=product_poly(expected,[r,1])
        assert norm==expected
        assert pw(y,2)^mul(pw(r,2),y)==value(f,r)
        assert (value(A,r)^mul(value(B,r),y))==0
        assert (value(A,r)^mul(value(B,r),y^pw(r,2)))!=0
    print('Orders 7,13,15: exact norm polynomials and all paired zero/nonzero evaluations pass.')


def primitive():
    polynomial=sum(1<<i for i in (38,14,10,9,8,5,2,1,0))
    x=2
    for h in range(1,39):
        x=mod(pmul(x,x),polynomial)
        if h in (2,19):assert pgcd(polynomial,x^2)==1
    assert x==2
    primes=[t for t in range(20,705,19) if all(t%d for d in range(2,isqrt(t)+1))]
    pairs=[(t,next(j for j in range(1,t) if pow(2,j,t)==1)) for t in primes]
    assert pairs==[(191,95),(229,76),(419,418),(457,76),(571,114),(647,323)]
    g=pow(2,19,419)
    assert all((pow(g,i,419)-pow(g,j,419))%419==2 for i,j in [(0,11),(19,20),(9,8)])
    a,b=2,1
    for _ in range(2,8):a,b=b,b-4*a
    assert 1-b+4**7==4*4159
    assert next(n for n in range(1,4159) if pow(2,n,4159)==1)==2079
    print('Rabin degree-38 test, primitive-root exclusion and Jacobian order 16636 pass.')


def symmetric():
    q=3;count=0
    def invertible(M):
        A=[r[:] for r in M]
        for i in range(4):
            k=next((j for j in range(i,4) if A[j][i]%q),None)
            if k is None:return False
            A[i],A[k]=A[k],A[i]
            for j in range(i+1,4):
                scale=A[j][i]*pow(A[i][i],-1,q)%q
                for z in range(i,4):A[j][z]=(A[j][z]-scale*A[i][z])%q
        return True
    for vals in product(range(q),repeat=10):
        m=[[0]*4 for _ in range(4)];index=0
        for i in range(4):
            for j in range(i,4):
                m[i][j]=m[j][i]=vals[index];index+=1
        count+=invertible(m)
    assert count==q**6*(q-1)*(q**3-1)==37908
    print('Full enumeration of 59049 ternary symmetric 4x4 matrices: 37908 invertible.')


if __name__=='__main__':
    verify_norms(); primitive(); symmetric()

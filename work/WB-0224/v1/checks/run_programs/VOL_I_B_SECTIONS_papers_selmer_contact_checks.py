"""Independent checks of the local logarithms from the elliptic j-series."""
from fractions import Fraction
from math import gcd


def valuation(n, p):
    if n == 0:
        raise ValueError("valuation of zero")
    n = Fraction(n)
    a, b, v = n.numerator, n.denominator, 0
    while a % p == 0:
        a //= p
        v += 1
    while b % p == 0:
        b //= p
        v -= 1
    return v


def rational_mod(z, modulus):
    z = Fraction(z)
    return z.numerator * pow(z.denominator, -1, modulus) % modulus


def nome(a, p, precision):
    """Invert 1/j = q product(1-q^n)^24/E4(q)^3 by contraction."""
    j = 256 * (a*a-a+1)**3 / (a*(1-a))**2
    m = p**precision
    z = rational_mod(1/j, m)
    q = z
    for count in range(precision + 1):
        e4, delta, power = 1, 1, q
        for n in range(1, precision + 1):
            if power == 0:
                break
            e4 = (e4 + 240*n**3 * power * pow(1-power, -1, m)) % m
            delta = (delta * pow(1-power, 24, m)) % m
            power = power*q % m
        q_next = z * pow(e4,3,m) * pow(delta,-1,m) % m
        if q == q_next:
            return q
        q = q_next
    raise AssertionError("fixed point did not stabilize")


def log_mod(u, p, precision):
    """Iwasawa log on a unit; account for p in the series denominators."""
    m = p**(precision+3)
    w = (pow(rational_mod(u,m),p-1,m)-1) % m
    total = Fraction(0)
    for i in range(1, 2*precision+3):
        total += Fraction((-1)**(i-1)*w**i,i)
    return rational_mod(total/(p-1),p**precision)


def contact_test():
    a = Fraction(5, 14)
    for p,height in [(3,4),(5,2)]:
        q = nome(a,p,13)
        assert valuation(q,p)==height
        d = log_mod(q//p**height,p,6)
        if p==3:
            assert d%27==9
            rhs=-2*log_mod(80,p,6)
            assert valuation(rhs,p)==4
        else:
            assert valuation(d,p)==1
            assert valuation(10*log_mod(2,p,6),p)==2
            assert valuation(2*log_mod(7,p,6),p)==2
        print(f"5/14 at {p}: v(q)={height}, log(q/p^{height}) = {d} modulo {p**6}.")
    assert valuation(log_mod(7,5,6),5)==2
    assert valuation(log_mod(Fraction(81,8),5,6),5)==3
    print("25/81 at five: logarithmic valuations 2 and 3.")


def marked_cubic():
    n=0
    for num in range(-28,29):
        for den in range(1,14):
            if gcd(num,den)!=1 or num in (0,den):
                continue
            a=Fraction(num,den)
            b=1-a; d=a*b
            x=4*(1-d); y=4*(a-b)*(d+2)
            assert y*y==x**3-432*d*d
            assert (y==0)==(a in (-1,Fraction(1,2),2))
            assert x>0 and x**3!=1728*d*d
            n+=1
    print(f"Marked cubic: checked the Mordell equation and harmonic torsion test at {n} rational parameters.")


if __name__=="__main__":
    contact_test()
    marked_cubic()

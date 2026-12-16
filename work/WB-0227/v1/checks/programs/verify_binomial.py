#!/usr/bin/env python3
"""Exact finite checks of identities used in the paper; these are not general proofs."""
from fractions import Fraction
from math import comb, factorial, lcm
import json


def trim(p):
    p = list(p)
    while len(p) > 1 and p[-1] == 0:
        p.pop()
    return p


def add(p, q):
    out = [Fraction(0)] * max(len(p), len(q))
    for i, a in enumerate(p):
        out[i] += a
    for i, a in enumerate(q):
        out[i] += a
    return trim(out)


def scale(p, a):
    return trim([a * v for v in p])


def mul(p, q):
    out = [Fraction(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i+j] += a*b
    return trim(out)


def binomial_poly(k, m=1):
    p = [Fraction(1)]
    for j in range(k):
        p = mul(p, [Fraction(-j), Fraction(m)])
    return scale(p, Fraction(1, factorial(k)))


def clean2(p):
    return {k: v for k, v in p.items() if v != 0}


def add2(p, q):
    out = dict(p)
    for k, v in q.items():
        out[k] = out.get(k, 0) + v
    return clean2(out)


def subst_sum(p):
    out = {}
    for degree, a in enumerate(p):
        for i in range(degree+1):
            out[(i, degree-i)] = out.get((i, degree-i), 0) + a*comb(degree, i)
    return clean2(out)


def outer(p, q):
    return clean2({(i, j): a*b for i, a in enumerate(p) for j, b in enumerate(q)})


checks = {}

# The denominator-cleared Lagrange identity on a basis of monomials.
count = 0
for degree in range(1, 13):
    for power in range(degree+1):
        lhs = [Fraction(0)] * power + [Fraction(factorial(degree))]
        rhs = [Fraction(0)]
        for i in range(degree+1):
            basis = [Fraction(1)]
            for j in range(degree+1):
                if j != i:
                    basis = mul(basis, [Fraction(-j), Fraction(1)])
            coeff = (-1)**(degree-i) * comb(degree, i) * (i**power)
            rhs = add(rhs, scale(basis, coeff))
        assert trim(lhs) == trim(rhs), (degree, power)
        count += 1
checks['lagrange_basis_identities'] = count

# Integral structure constants for the binomial ring.
count = 0
for i in range(11):
    for j in range(11):
        lhs = mul(binomial_poly(i), binomial_poly(j))
        rhs = [Fraction(0)]
        for k in range(max(i, j), i+j+1):
            den = factorial(k-i)*factorial(k-j)*factorial(i+j-k)
            assert factorial(k) % den == 0
            c = factorial(k)//den
            rhs = add(rhs, scale(binomial_poly(k), c))
        assert lhs == rhs, (i, j)
        count += 1
checks['binomial_product_identities'] = count

# Both the original sufficient exponent and the sharp improved exponent.
count = 0
small_bounds = []
for r in range(1, 26):
    sharp = lcm(*range(1, r)) if r > 1 else 1
    old = factorial(r-1)
    for m in (sharp, old):
        for k in range(r):
            p = binomial_poly(k, m)
            assert all(a.denominator == 1 for a in p), (r, m, k)
            if k:
                assert p[1] == Fraction((-1)**(k-1)*m, k)
            count += 1
    if r <= 10:
        small_bounds.append({'r': r, 'sharp_lcm': sharp, 'factorial_bound': old})
checks['scaled_integrality_cases'] = count
checks['small_bounds'] = small_bounds

# Vandermonde identity after scaling; this is the Gm model modulo epsilon^r.
count = 0
for r in range(1, 14):
    m = lcm(*range(1, r)) if r > 1 else 1
    for k in range(r):
        lhs = subst_sum(binomial_poly(k, m))
        rhs = {}
        for i in range(k+1):
            rhs = add2(rhs, outer(binomial_poly(i, m), binomial_poly(k-i, m)))
        assert lhs == rhs, (r, k)
        count += 1
checks['two_variable_vandermonde_cases'] = count

# Bounded-characteristic nilpotent exponent control for h=1+epsilon.
count = 0
for modulus in range(2, 13):
    for r in range(1, 41):
        q = (r-1).bit_length()
        exponent = modulus**q
        assert 2**q >= r
        for k in range(1, r):
            assert comb(exponent, k) % modulus == 0, (modulus, r, q, k)
        count += 1
checks['bounded_characteristic_gm_cases'] = count

# The first obstruction: r=3, m=1 has a nonintegral coefficient.
assert binomial_poly(2, 1) == [Fraction(0), Fraction(-1, 2), Fraction(1, 2)]
assert binomial_poly(2, 2) == [Fraction(0), Fraction(-1), Fraction(2)]
checks['r3_obstruction'] = 'm=1 nonintegral; m=2 integral, with coefficient 2t^2-t'
checks['status'] = 'all exact finite controls passed'
checks['limitations'] = 'Finite polynomial controls only; no scheme-theoretic or human verification.'
print(json.dumps(checks, indent=2, sort_keys=True))

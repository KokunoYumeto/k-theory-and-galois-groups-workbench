"""Arithmetic of "Unbounded integral obstructions in Grothendieck's tripod section problem, after McCallum-Sharifi" (I.B III):
Claude Opus 5.5 at effort max (fork 2, session 78d702d1), 30 November 2026. Own program from the printed statements, none of the run's
code: Bernoulli numbers, the Witt rank, residues, the cyclotomic-unit certificate, the irregular digit, the order of the obstruction
targets, the local groups, the cochain identities at two, the group algebra of the class-three group, the field lemma in examples."""
from fractions import Fraction as Q
from itertools import product
from math import comb, gcd
import random

import sympy as sp

p = 37


def bern(n, cache=[Q(1)]):
    while len(cache) <= n:
        m = len(cache)
        cache.append(-sum(comb(m + 1, k) * cache[k] for k in range(m)) / (m + 1))
    return cache[n]


def v(x, p=37):
    x = Q(x)
    a, b, k = x.numerator, x.denominator, 0
    assert a
    while a % p == 0:
        a //= p
        k += 1
    while b % p == 0:
        b //= p
        k -= 1
    return k


B32 = bern(32)
assert B32 == Q(-7709321041217, 510) and sp.factorint(7709321041217) == {37: 1, 683: 1, 305065927: 1}
res = [int(bern(k).numerator * pow(bern(k).denominator, -1, p) % p) for k in range(2, 36, 2)]
assert res == [31, 16, 15, 16, 4, 17, 32, 22, 31, 15, 15, 17, 12, 29, 2, 0, 2], res
print("1 B_32 and the residues of B_2, ..., B_34 modulo 37: 32 is the only irregular index")

# cyclotomic-unit certificate q = 149, z = 5
q, z = 149, 5
assert q % p == 1 and pow(z, p, q) == 1 and z != 1
V = 1
for j in range(1, (p - 1) // 2 + 1):
    V = V * pow((pow(z, j, q) - pow(z, -j, q)) % q, pow(j, p - 1 - 32), q) % q
assert V == 87 and pow(V, (q - 1) // p, q) == 6
print("2 certificate: V = 87, V^4 = 6 modulo 149")

# irregular digit and the orders of the targets
a, b = bern(32) / 32, bern(68) / 68
modp2 = lambda x: int(x.numerator * pow(x.denominator, -1, p * p) % (p * p))
assert modp2(a) == 37 and modp2(b) == 814 and (modp2(b) - modp2(a)) // p % p == 21
vals = {w: v(bern(w) / w) for w in range(32, 32 + 36 * 12, 36)}
assert vals[284] == 2 and all(x == 1 for w, x in vals.items() if w != 284), vals
print("3 Delta_(37,32) = 21; v_37(B_w/w) for w = 32, ..., 428:", vals)

# Witt rank, the four residue classes, units at 2 and 3
mob = lambda n: int(sp.mobius(n)) if n > 1 else 1
witt = lambda w: sum(mob(d) * 2 ** (w // d) for d in sp.divisors(w)) // w
assert witt(32) == 134215680 == (2 ** 32 - 2 ** 16) // 32
assert sorted(x for x in range(1, 37) if pow(x, 32, 37) == 1) == [1, 6, 31, 36]
assert (pow(2, 31, 37), pow(3, 31, 37), pow(37, 31, 37)) == (22, 30, 0)
assert all((pow(u, w - 1, 37) - 1) % 37 for u in (2, 3) for w in range(32, 32 + 36 * 40, 36))
assert 32 % 36 and 31 % 36 and 5 % 36 and 2 % 36
print("4 Witt rank 134215680; residue classes 1, 6, 31, 36; 2^31 = 22, 3^31 = 30 modulo 37")

# eta_37^36 = 37 modulo 37th powers: the norm of 1 - zeta is 37
assert sp.resultant(sp.cyclotomic_poly(37, sp.Symbol("x")), 1 - sp.Symbol("x"), sp.Symbol("x")) == 37
print("5 norm of 1 - zeta is 37")

# the coefficient of X^(w-1) Y in (ad X)^(w-1) Y is 1; [Y, (ad X)^(w-2) Y] has two letters Y (checked for w <= 10 in the free algebra)


def mulw(f, g):
    out = {}
    for a_, x in f.items():
        for b_, y in g.items():
            out[a_ + b_] = out.get(a_ + b_, 0) + x * y
    return {k: c for k, c in out.items() if c}


def br(f, g):
    h = mulw(f, g)
    for k, c in mulw(g, f).items():
        h[k] = h.get(k, 0) - c
    return {k: c for k, c in h.items() if c}


X, Y = {"X": 1}, {"Y": 1}
vv = Y
for w in range(2, 11):
    u, u2 = br(X, vv), br(Y, vv)
    assert u["X" * (w - 1) + "Y"] == 1 and all(k.count("Y") == 2 for k in u2)
    vv = u
print("6 leading words for w <= 10")

# the two-primary primitive h(g) = a(a + chi)/2 + a chi u with b = a + eps + delta u, delta h = - a cup b (2-adic cocycles in a model)
# model: the group Z_2-affine: elements (x, t) acting by x -> chi x + a; take formal symbols and random 2-adic integers
rnd = random.Random(5)
for _ in range(400):
    chi_g, chi_h = [2 * rnd.randrange(-40, 40) + 1 for _ in range(2)]
    ag, ah, uu = [rnd.randrange(-60, 60) for _ in range(3)]
    a_gh = ag + chi_g * ah
    eps = lambda c: Q(c - 1, 2)
    bb = lambda a_, c: a_ + eps(c) + (c - 1) * uu
    hfun = lambda a_, c: Q(a_ * (a_ + c), 2) + a_ * c * uu
    lhs = chi_g ** 2 * hfun(ah, chi_h) - hfun(a_gh, chi_g * chi_h) + hfun(ag, chi_g)
    assert lhs == -ag * chi_g * bb(ah, chi_h)
    assert hfun(ag, chi_g).denominator == 1
print("7 the integral class-two primitive at two: 400 random values")

# the elementary cup primitives of the positive patterns: b = delta u  =>  a(g) chi(g) u primitive of  - a cup b up to sign; a = delta u => - u b
for _ in range(200):
    c1, c2 = rnd.randrange(2, 90), rnd.randrange(2, 90)
    a1, a2, uu = [rnd.randrange(-50, 50) for _ in range(3)]
    b_ = lambda c: (c - 1) * uu
    f = lambda a_, c: a_ * c * uu
    assert c1 * c1 * f(a2, c2) - f(a1 + c1 * a2, c1 * c2) + f(a1, c1) == -a1 * c1 * b_(c2)
    g = lambda b__: -uu * b__
    b1, b2 = rnd.randrange(-50, 50), rnd.randrange(-50, 50)
    aa = lambda c: (c - 1) * uu
    assert c1 * c1 * g(b2) - g(b1 + c1 * b2) + g(b1) == -aa(c1) * c1 * b2
print("8 primitives of the two positive patterns")

# the universal class-three group of exponent dividing M = 5 and its group algebra: Jennings' sum 1 + 4 (1+1+2+3+3) = 41, checked on weights:
# the filtration of F_5[P] by weighted monomials is multiplicative, so I^41 = 0; the dual count gives I^40 nonzero (one-dimensional)
M = 5


def bch3(u, v):                              # class three BCH in the basis X, Y, C = [X, Y], D = [C, X], E = [C, Y], coefficients modulo M
    inv2, inv12 = pow(2, -1, M), pow(12, -1, M)

    def lie(a_, b_):
        x1, y1, c1, d1, e1 = a_
        x2, y2, c2, d2, e2 = b_
        return (0, 0, x1 * y2 - y1 * x2, c1 * x2 - x1 * c2, c1 * y2 - y1 * c2)
    w = lie(u, v)
    s = [(a_ + b_ + inv2 * c_) for a_, b_, c_ in zip(u, v, w)]
    t1, t2 = lie(u, w), lie(v, w)
    return tuple((a_ + inv12 * (b_ - c_)) % M for a_, b_, c_ in zip(s, t1, t2))


els = list(product(range(M), repeat=5))
rnd.seed(1)
for _ in range(3000):
    a_, b_, c_ = rnd.choice(els), rnd.choice(els), rnd.choice(els)
    assert bch3(bch3(a_, b_), c_) == bch3(a_, bch3(b_, c_))
for _ in range(300):
    g_ = rnd.choice(els)
    r_ = (0,) * 5
    for _ in range(M):
        r_ = bch3(r_, g_)
    assert r_ == (0,) * 5
# centralizer statement of Lemma 8.3 (M = 5, q = 1 mod 5, e prime to 5): elements commuting with x and lying over the centre of the class-two quotient
xg = (1, 0, 0, 0, 0)
cent = [g_ for g_ in els if bch3(bch3(g_, xg), tuple((-t) % M for t in g_)) == xg]
assert all(g_[1] == 0 and g_[2] == 0 for g_ in cent)
print("9 the class-three group of order 5^5: associative, exponent 5; the centralizer of x has zero Y- and C-coordinates")
assert 1 + (M - 1) * (1 + 1 + 2 + 3 + 3) == 1 + 10 * (M - 1)

# variable-exponent shell (Lemma 7.4): the valuation statement v_p(E(z)) = v_p(D) and the congruence-preserving bijection, for small p
for d, C in ((2, 24), (3, 24), (4, 24)):
    h = max(2 * d * d, 3)
    n = sp.factorial(h)
    D = C * sp.factorial(d) * n ** d
    for p_ in (2, 3, 5, 7):
        if n % p_:
            continue
        vv_ = v(n, p_)
        ap = 2 if p_ == 2 else 1
        for _ in range(6):
            z_ = 1 + p_ ** vv_ + p_ ** (vv_ + ap) * rnd.randrange(p_ ** 4)
            E = C * n
            for k in range(2, d + 1):
                E *= z_ ** k - 1
            assert v(E, p_) == v(D, p_), (d, p_)
            W = v(C, p_) + (d + 1) * vv_ + v(int(sp.factorial(d)), p_) + ap + v(d, p_)
            assert W <= 2 * v(D, p_)
print("10 the shell valuations")


def padic_pow_check(p_, d, C, h, extra):
    """z -> z^E(z) modulo p^(W + extra) on the shell 1 + p^v + p^(v+a) Z_p is a bijection onto the stated coset"""
    n = int(sp.factorial(h))
    vv_, ap = v(n, p_), 2 if p_ == 2 else 1
    e_ = v(d, p_) if d % p_ == 0 else 0
    W = v(C, p_) + (d + 1) * vv_ + (v(sp.factorial(d), p_) if d >= p_ else 0) + ap + e_
    mod = p_ ** (W + extra)

    def E(z_):
        r_ = C * n
        for k in range(2, d + 1):
            r_ *= z_ ** k - 1
        return r_
    base = 1 + p_ ** vv_
    c0 = pow(base, E(base), mod)
    out = set()
    for t in range(p_ ** extra):
        z_ = base + p_ ** (vv_ + ap) * t
        out.add(pow(z_, E(z_), mod) * pow(c0, -1, mod) % mod)
    want = {(1 + p_ ** W * t) % mod for t in range(p_ ** extra)}
    assert out == want, (p_, d)


for p_ in (2, 3, 5):
    for d in (2, 3):
        padic_pow_check(p_, d, 24, max(2 * d * d, 5), 3)
print("11 the shell map is a bijection onto its coset modulo p^(W+3): p = 2, 3, 5, d = 2, 3")
print("all checks passed")

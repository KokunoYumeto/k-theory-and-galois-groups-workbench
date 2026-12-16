# Section "Integral splitting of adjacent geometric weights": Magnus expansions modulo
# degree four in rank two, the formula for phi_a on A_2(F) = Gamma_2/Gamma_4, the
# involution tau = phi_{-1}, the section s_2, and the controls (ii), (iv), (v).
from fractions import Fraction
from collections import defaultdict
from math import comb
DEG = 3
n = 0
def ok(c, msg):
    global n
    assert c, msg
    n += 1
def mul(P, Q):
    R = defaultdict(Fraction)
    for w1, c1 in P.items():
        for w2, c2 in Q.items():
            if len(w1) + len(w2) <= DEG:
                R[w1 + w2] += c1 * c2
    return {w: c for w, c in R.items() if c}
def add(P, Q, s=1):
    R = defaultdict(Fraction, P)
    for w, c in Q.items(): R[w] += s * c
    return {w: c for w, c in R.items() if c}
ONE = {(): Fraction(1)}
def series_pow(Xpoly, a):
    """(1+X)^a truncated, for any integer a (binomial series)"""
    R = dict(ONE); P = dict(ONE)
    for k in range(1, DEG + 1):
        P = mul(P, Xpoly)
        c = Fraction(1)
        for i in range(k): c *= Fraction(a - i)
        for i in range(1, k + 1): c /= i
        R = add(R, {w: c * v for w, v in P.items()})
    return R
X = {('X',): Fraction(1)}; Y = {('Y',): Fraction(1)}
def elt(gen_poly): return add(ONE, gen_poly)
def inv(g):
    Xp = add(g, ONE, -1)
    return series_pow(Xp, -1)
def comm(g, h):  # [g,h] = g h g^-1 h^-1
    return mul(mul(g, h), mul(inv(g), inv(h)))
x = elt(X); y = elt(Y)
def P(s):  # polynomial from a string like 'XY-YX'
    R = defaultdict(Fraction)
    import re
    for sign, coef, word in re.findall(r'([+-]?)(\d*)([XY]+)', s):
        c = Fraction(int(coef) if coef else 1) * (-1 if sign == '-' else 1)
        R[tuple(word)] += c
    return dict(R)
W2 = P('XY-YX'); W3 = P('YXX-XYX-XYY+YXY'); U = P('XXY-2XYX+YXX'); V = P('2YXY-YYX-XYY')
w = comm(x, y); u = comm(x, w); v = comm(y, w)
ok(w == add(add(ONE, W2), W3), 'w = 1 + W2 + W3')
ok(u == add(ONE, U), 'u = 1 + U')
ok(v == add(ONE, V), 'v = 1 + V')
Sx = add(add(add(P('XXY'), P('YXX'), -1), P('XYY')), P('YYX'), -1)
ok(add({k: 2*c for k, c in W3.items()}, Sx) == add(U, V), '2W3 + S = U + V')
def coords(g):
    """class in A_2 with Magnus expansion 1 + alpha W2 + alpha W3 + beta U + gamma V + O(4)"""
    deg2 = {k: c for k, c in g.items() if len(k) == 2}
    alpha = deg2.get(('X', 'Y'), Fraction(0))
    assert add(deg2, {k: alpha * c for k, c in W2.items()}, -1) == {}, 'degree two part not a multiple of W2'
    deg3 = {k: c for k, c in g.items() if len(k) == 3}
    rest = add(deg3, {k: alpha * c for k, c in W3.items()}, -1)
    beta = rest.get(('X', 'X', 'Y'), Fraction(0))
    gamma = -rest.get(('Y', 'Y', 'X'), Fraction(0))
    chk = add(add(rest, {k: beta * c for k, c in U.items()}, -1), {k: gamma * c for k, c in V.items()}, -1)
    assert chk == {}, ('degree three part not in span', rest)
    return alpha, beta, gamma
for a in range(-4, 7):
    if a == 0: continue
    xa = series_pow(X, a); ya = series_pow(Y, a)
    al, be, ga = coords(comm(xa, ya))
    ok((al, be, ga) == (a*a, Fraction(a**3 - a*a, 2), Fraction(a**3 - a*a, 2)), f'phi_{a}(w)')
    ok(coords(comm(xa, comm(xa, ya))) == (0, a**3, 0), f'phi_{a}(u)')
    ok(coords(comm(ya, comm(xa, ya))) == (0, 0, a**3), f'phi_{a}(v)')
# tau = phi_{-1}: tau(w) = w - u - v
ok(coords(comm(series_pow(X, -1), series_pow(Y, -1))) == (1, -1, -1), 'tau(w) = w - u - v')
# section: s_2(w) = w - (u+v)/2 is fixed by phi_a up to a^2: phi_a(s) = a^2 s
for a in range(-4, 7):
    if a == 0: continue
    al, be, ga = (a*a, Fraction(a**3 - a*a, 2), Fraction(a**3 - a*a, 2))
    # phi_a(w - (u+v)/2) = (a^2, be - a^3/2, ga - a^3/2) should equal a^2 (1, -1/2, -1/2)
    ok((al, be - Fraction(a**3, 2), ga - Fraction(a**3, 2)) == (a*a, -Fraction(a*a, 2), -Fraction(a*a, 2)), 'exact weight two')
# (ii) conjugation by w^{-1} sends x to x u modulo Gamma_4: x^{-1} w^{-1} x w = u mod degree 4
winv = inv(w)
ok(mul(mul(inv(x), winv), mul(x, w)) == u, 'x^-1 w^-1 x w = u mod deg 4')
# (iv) g_1 = conjugation by x^{-1}: g_1(x) = x, g_1(y) = x^{-1} y x; g_1(w) = w - u in A_2
g1w = comm(x, mul(mul(inv(x), y), x))
ok(coords(g1w) == (1, -1, 0), 'g_1(w) = w - u')
# (v) psi = conjugation by x: (x, x y x^{-1}); psi(w) = w + u
psiw = comm(x, mul(mul(x, y), inv(x)))
ok(coords(psiw) == (1, 1, 0), 'psi(w) = w + u')
# (iii) at p = 2 a fixed lift w + b u + d v of w-bar under tau needs 2b = 2d = -1
ok(all((2*b) % 2 == 0 for b in range(-5, 6)), '2b = -1 has no integer solution')
print('ALL PASS', n)

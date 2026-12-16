r"""Own checks for "Recognizing Selmer sections of the thrice-punctured line, after Stix", written from the paper's statements by Claude Opus 5.5
at effort max (fork 2), 1 December 2026. Exact integers, rationals, p-adic integers modulo p^W and sympy identities; no code of the run.
usage: python -I -B fork2_legendre_check.py"""
import itertools
import math
import sys
from fractions import Fraction as Fr

import sympy as sp

sys.stdout.reconfigure(encoding="utf-8")


def ok(name, cond=True):
    print(("ok   " if cond else "FAIL ") + name)
    assert cond, name


def val(x, p):
    x = Fr(x)
    if x == 0:
        return math.inf
    n, d, v = x.numerator, x.denominator, 0
    while n % p == 0:
        n //= p
        v += 1
    while d % p == 0:
        d //= p
        v -= 1
    return v


def factor(n):
    n = abs(n)
    return {int(a): int(b) for a, b in sp.factorint(n).items()}


def res(x, p, W):
    """a p-integral rational modulo p^W"""
    x = Fr(x)
    m = p ** W
    return x.numerator * pow(x.denominator, -1, m) % m


def plog_int(u, p, W):
    """log_p of a unit residue u modulo p^W, returned modulo p^(W-3) (argument known modulo p^W, W large)"""
    e = p - 1 if p > 2 else 2
    m = p ** W
    z = (pow(u, e, m) - 1) % m
    s = Fr(0)
    k = 1
    while k * (1 if p > 2 else 3) - math.log(k, p) < W + 2:
        s += Fr((-1) ** (k + 1), k) * z ** k
        k += 1
    s = s / e
    v = val(s, p)
    assert v >= 1
    return res(s, p, W - 3)


def plog(r, p, W=12):
    """log_p(r) for a nonzero rational r with log_p(p) = 0, modulo p^(W-3)"""
    r = Fr(r)
    r = r / Fr(p) ** val(r, p)
    return plog_int(res(r, p, W), p, W)


def sv(x, p, W):
    """valuation of a residue known modulo p^W"""
    return W if x % p ** W == 0 else val(x % p ** W, p)


def jinv(t):
    t = Fr(t)
    return 256 * (t * t - t + 1) ** 3 / (t * t * (1 - t) ** 2)


def nome(j, p, W):
    """the small Tate parameter: (N, unit part modulo p^W)"""
    r = 1 / Fr(j)
    N = val(r, p)
    assert N > 0
    K = W // N + 3
    M = W + N + 4
    m = p ** M
    # C0(q) = E4^3 / prod (1-q^n)^24, integer coefficients
    E4 = [1] + [240 * sum(d ** 3 for d in range(1, n + 1) if n % d == 0) for n in range(1, K + 1)]

    def mul(a, b):
        out = [0] * (K + 1)
        for i, x in enumerate(a):
            if x:
                for k in range(0, K + 1 - i):
                    out[i + k] += x * b[k]
        return out
    num = mul(mul(E4, E4), E4)
    den = [1] + [0] * K
    for n in range(1, K + 1):
        f = [0] * (K + 1)
        f[0] = 1
        f[n] = -1
        for _ in range(24):
            den = mul(den, f)
    inv = [1] + [0] * K
    for n in range(1, K + 1):
        inv[n] = -sum(den[k] * inv[n - k] for k in range(1, n + 1))
    C0 = mul(num, inv)
    assert C0[1] == 744 and C0[2] == 196884
    rr = res(r / Fr(p) ** N, p, M) * p ** N % m
    q = rr
    for _ in range(M):
        q = rr * sum(c * pow(q, i, m) for i, c in enumerate(C0)) % m
    assert q % p ** N == 0
    return N, (q // p ** N) % p ** W


def Dp(a, p, W=12):
    N, u = nome(jinv(a), p, W)
    return N, plog_int(u, p, W)


# ---------------------------------------------------------------- 1. monodromy, cusps, the Tate series
M = sp.Matrix
M0, M1, Mi = M([[1, 2], [0, 1]]), M([[1, 0], [-2, 1]]), M([[1, -2], [2, -3]])
ok("M_0 M_1 M_inf = I, M_inf^2 - I = [[-4,4],[-4,4]]", M0 * M1 * Mi == sp.eye(2) and Mi ** 2 - sp.eye(2) == M([[-4, 4], [-4, 4]]))
ok("the three kernel lines reduce to (1:0), (0:1), (1:1)", (M0 - sp.eye(2)) * M([1, 0]) == M([0, 0]) and (M1 - sp.eye(2)) * M([0, 1]) == M([0, 0]) and (Mi ** 2 - sp.eye(2)) * M([1, 1]) == M([0, 0]))
t = sp.symbols("t")
ser = sp.series(t ** 2 * (1 - t) ** 2 / (256 * (1 - t + t ** 2) ** 3), t, 0, 9).removeO()
# q = J - 744 J^2 + ... by inverting 1/j(q)
q = sp.symbols("q")
Kmax = 5
E4 = 1 + 240 * sum(sum(d ** 3 for d in range(1, n + 1) if n % d == 0) * q ** n for n in range(1, Kmax + 1))
den = sp.prod([(1 - q ** n) ** 24 for n in range(1, Kmax + 1)])
Jq = sp.series(q * den / E4 ** 3, q, 0, Kmax + 1).removeO()
inv = q
for _ in range(Kmax):
    inv = sp.series(sp.expand(q - (Jq - q).subs(q, inv)), q, 0, Kmax + 1).removeO()
ok("1/j(q) = q - 744 q^2 + ..., inverse q + 744 J^2 + 750420 J^3", sp.Poly(inv, q).coeff_monomial(q ** 2) == 744 and sp.Poly(inv, q).coeff_monomial(q ** 3) == 750420)
Fser = sp.expand(sp.series(sp.expand(inv.subs(q, ser)) * 256 / t ** 2, t, 0, 7).removeO())
co = [sp.Poly(Fser, t).coeff_monomial(t ** i) for i in range(7)]
ok("F(t) = 1 + t + ..., coefficients with denominators powers of two", co[0] == 1 and co[1] == 1 and all(sp.Rational(c).q & (sp.Rational(c).q - 1) == 0 for c in co))
tt = sp.symbols("tt")
ok("j(t) is invariant under 1-t and 1/t", sp.simplify(256 * (t ** 2 - t + 1) ** 3 / (t ** 2 * (1 - t) ** 2) - (256 * (tt ** 2 - tt + 1) ** 3 / (tt ** 2 * (1 - tt) ** 2)).subs(tt, 1 - t)) == 0
   and sp.simplify(256 * (t ** 2 - t + 1) ** 3 / (t ** 2 * (1 - t) ** 2) - (256 * (tt ** 2 - tt + 1) ** 3 / (tt ** 2 * (1 - tt) ** 2)).subs(tt, 1 / t)) == 0)
ok("1 - 1728/j = (t-2)^2 (t+1)^2 (2t-1)^2 / (4 (t^2-t+1)^3)", sp.simplify(1 - 1728 * t ** 2 * (1 - t) ** 2 / (256 * (t ** 2 - t + 1) ** 3) - (t - 2) ** 2 * (t + 1) ** 2 * (2 * t - 1) ** 2 / (4 * (t ** 2 - t + 1) ** 3)) == 0)

# ---------------------------------------------------------------- 2. the twenty-one parameters
S23 = set()
for s1 in (1, -1):
    for i in range(-14, 15):
        for k in range(-10, 11):
            x = s1 * Fr(2) ** i * Fr(3) ** k
            y = 1 - x
            if y != 0 and all(pp in (2, 3) for pp in {**factor(y.numerator), **factor(y.denominator)}):
                S23.add(x)
orb = lambda x: {x, 1 - x, 1 / x, 1 / (1 - x), x / (x - 1), (x - 1) / x}
orbits = {frozenset(orb(x)) for x in S23}
ok("U(Z[1/6]) in the box |exponents| <= 14, 10: 21 elements, orbits of sizes 3, 6, 6, 6 of 2, 3, 4, 9", len(S23) == 21 and sorted(len(o) for o in orbits) == [3, 6, 6, 6]
   and {frozenset(orb(Fr(x))) for x in (2, 3, 4, 9)} == orbits)
tab = {2: (1728, 6, 3), 3: (Fr(21952, 9), 6, -2), 4: (Fr(35152, 9), 4, -2), 9: (Fr(1556068, 81), 2, -4)}
ok("their j-invariants and valuations", all(jinv(x) == v[0] and val(v[0], 2) == v[1] and val(v[0], 3) == v[2] for x, v in tab.items()))


def sqc(x):
    x = Fr(x)
    s = 1 if x > 0 else -1
    for pp, e in factor(x.numerator * x.denominator).items():
        if e % 2:
            s *= pp
    return s


ok("the ordered squareclass pairs of the 21 parameters are distinct", len({(sqc(x), sqc(1 - x)) for x in S23}) == 21)
rows = {-8: (-2, 1), -3: (-3, 1), -2: (-2, 3), -1: (-1, 2), Fr(-1, 2): (-2, 6), Fr(-1, 3): (-3, 3), Fr(-1, 8): (-2, 2), Fr(1, 9): (1, 2), Fr(1, 4): (1, 3), Fr(1, 3): (3, 6),
        Fr(1, 2): (2, 2), Fr(2, 3): (6, 3), Fr(3, 4): (3, 1), Fr(8, 9): (2, 1), Fr(9, 8): (2, -2), Fr(4, 3): (3, -3), Fr(3, 2): (6, -2), 2: (2, -1), 3: (3, -2), 4: (1, -3), 9: (1, -2)}
ok("the printed table of squareclasses", len(rows) == 21 and all((sqc(x), sqc(1 - Fr(x))) == v for x, v in rows.items()))

# ---------------------------------------------------------------- 3. torsion: halves of the two-torsion, three-division, resolvent
a, b, c, ii = sp.symbols("a b c I_")
I = sp.I


def dbl(P, e1, e2, e3):
    x, y = P
    f = lambda X: (X - e1) * (X - e2) * (X - e3)
    X = sp.symbols("X")
    lam = sp.diff(f(X), X).subs(X, x) / (2 * y)
    x3 = sp.simplify(lam ** 2 + (e1 + e2 + e3) - 2 * x)
    return x3


A_, B_, C_ = sp.symbols("A_ B_ C_")
# e1 - e2 = A^2, e1 - e3 = B^2, e2 - e3 = C^2 with e1 = 0: e2 = -A^2, e3 = -B^2, C^2 = B^2 - A^2
R1 = (A_ * B_, -A_ * B_ * (A_ + B_))
ok("R_1 = (e_1 + ab, -ab(a+b)) lies on the curve and 2R_1 = (e_1, 0)", sp.expand(R1[1] ** 2 - R1[0] * (R1[0] + A_ ** 2) * (R1[0] + B_ ** 2)) == 0 and sp.simplify(dbl(R1, 0, -A_ ** 2, -B_ ** 2)) == 0)
# base point P_2: roots ia, c about e_2 (translate e_2 = 0, e_1 = A^2, e_3 = -C^2)
R2 = (I * A_ * C_, -I * A_ * C_ * (I * A_ + C_))
ok("R_2 = (e_2 + iac, -iac(ia+c)) lies on the curve and 2R_2 = (e_2, 0)", sp.expand(R2[1] ** 2 - R2[0] * (R2[0] - A_ ** 2) * (R2[0] + C_ ** 2)) == 0 and sp.simplify(dbl(R2, 0, A_ ** 2, -C_ ** 2)) == 0)
al, be = sp.symbols("alpha beta")
R = (al, I * al * (al - 1))
S = (1 + be, be * (1 + be))
ok("the points R, S of the four-torsion proposition: on the curve, doubles with x = 0 and 1", sp.expand(R[1] ** 2 - R[0] * (R[0] - 1) * (R[0] - al ** 2)) == 0
   and sp.expand(S[1] ** 2 - S[0] * (S[0] - 1) * (S[0] - (1 - be ** 2))) == 0 and sp.simplify(dbl(R, 0, 1, al ** 2)) == 0 and sp.simplify(dbl(S, 0, 1, 1 - be ** 2)) == 1)
r = sp.symbols("r1:5")
x = sp.symbols("x")
psi = 3 * x ** 4 - 4 * (1 + t) * x ** 3 + 6 * t * x ** 2 - t ** 2
z = sp.symbols("z")
e1, e2, e3, e4 = 4 * (1 + t) / 3, 2 * t, sp.Integer(0), -t ** 2 / 3
resolvent = z ** 3 - e2 * z ** 2 + (e1 * e3 - 4 * e4) * z - (e3 ** 2 + e1 ** 2 * e4 - 4 * e2 * e4)
ok("the cubic resolvent of the three-division polynomial is (z - 2t/3)^3 + 16 t^2 (1-t)^2 / 27", sp.expand(resolvent - ((z - 2 * t / 3) ** 3 + 16 * t ** 2 * (1 - t) ** 2 / 27)) == 0)
g = x * (x - 1) * (x - t)
ok("g'^2 - 4g(3x - (1+t)) = -psi and psi' = 12 g", sp.expand(sp.diff(g, x) ** 2 - 4 * g * (3 * x - (1 + t)) + psi) == 0 and sp.expand(sp.diff(psi, x) - 12 * g) == 0)
ok("psi at t = 32/27 vanishes at x = 4/3, where y^2 = 16/243", psi.subs({t: sp.Rational(32, 27), x: sp.Rational(4, 3)}) == 0 and g.subs({t: sp.Rational(32, 27), x: sp.Rational(4, 3)}) == sp.Rational(16, 243))

# ---------------------------------------------------------------- 4. dyadic contacts
for v in (1, 3, 5, 7, 9, 11, 13, 15, -1, -3, -5, 17, 33):
    for k, want in ((1, (4, 7, 6)), (2, (4, 6, 8)), (3, (4, 6, 10))):
        T = 2 ** k * v
        c4, c6, dd = 16 * (T * T - T + 1), 32 * (T + 1) * (2 * T - 1) * (T - 2), 16 * T * T * (1 - T) ** 2
        assert val(c4, 2) == want[0] and val(dd, 2) == want[2] and (val(c6, 2) >= 7 if k == 1 else val(c6, 2) == want[1])
    # infinity rows: y^2 = X(X-A)(X-B)
    for (A, B), want in (((4, 2 * v), (6, 10, 12)), ((4, v), (4, 6, 8)), ((16, 2 * v), (6, 9, 16))):
        c4 = 16 * (A * A - A * B + B * B)
        c6 = 32 * (A + B) * (2 * A * A - 5 * A * B + 2 * B * B)
        dd = 16 * A * A * B * B * (A - B) ** 2
        assert val(c4, 2) == want[0] and val(dd, 2) == want[2] and (val(c6, 2) >= 10 if want[0] == 6 and want[2] == 12 else val(c6, 2) == want[1]), (v, A, B, val(c4, 2), val(c6, 2), val(dd, 2))
ok("valuations of (c_4, c_6, Delta) at the contacts 1, 2, 3 (13 units, all labels)")
vv, W = sp.symbols("vv W")
f4 = sp.expand(psi.subs({t: 4 * vv, x: 2 * (1 + W)}) / 16)
ok("k = 2: the displayed quartic", sp.expand(f4 - (3 * W ** 4 + (10 - 8 * vv) * W ** 3 + (12 - 18 * vv) * W ** 2 + (6 - 12 * vv) * W + (1 - 2 * vv - vv ** 2))) == 0 and all(val(1 - 2 * u - u * u, 2) == 1 for u in range(-99, 100, 2)))
pi = sp.symbols("pi_")
f2 = sp.expand(sp.expand(psi.subs({t: 2 * vv, x: pi * (1 + W)})) / 4)
f2 = sp.expand(sp.rem(sp.Poly(f2, pi), sp.Poly(pi ** 2 - 2, pi)).as_expr())
P2 = sp.Poly(f2, W)
ok("k = 1: the coefficients of W^3, W^2, W, 1 after X = sqrt2 (1 + W)", [sp.expand(P2.coeff_monomial(W ** i) - e) for i, e in
   ((3, 12 - 2 * pi * (1 + 2 * vv)), (2, 18 + 6 * vv - 6 * pi * (1 + 2 * vv)), (1, 12 + 12 * vv - 6 * pi * (1 + 2 * vv)), (0, 3 + 6 * vv - vv ** 2 - 2 * pi * (1 + 2 * vv)))] == [0, 0, 0, 0]
   and all(min(val(x0, 2) for x0 in (12, 18 + 6 * u, 12 + 12 * u, 3 + 6 * u - u * u)) >= 2 for u in range(-99, 100, 2)))
X, Y = sp.symbols("X Y")
ok("contact four: Y^2 + XY = X^3 + 4vX^2 + vX is E_16v twisted by -1, discriminant v^2 (1-16v)^2", sp.expand(((8 * Y + 4 * X) ** 2 - 4 * X * (4 * X + 1) * (4 * X + 16 * vv)) / 64 - (Y ** 2 + X * Y - X ** 3 - (1 + 16 * vv - 1) / 4 * X ** 2 - vv * X)) == 0)
a1, a2, a4 = 1, 4 * vv, vv
b2, b4, b6 = a1 ** 2 + 4 * a2, 2 * a4, 0
b8 = a1 ** 2 * 0 + 4 * a2 * 0 - a4 ** 2
ok("its discriminant", sp.expand(-b2 ** 2 * b8 - 8 * b4 ** 3 - 27 * b6 ** 2 + 9 * b2 * b4 * b6 - vv ** 2 * (1 - 16 * vv) ** 2) == 0)
pts = [(X0, Y0) for X0 in range(2) for Y0 in range(2) if (Y0 * Y0 + X0 * Y0 - X0 ** 3 - X0) % 2 == 0]
ok("Y^2 + XY = X^3 + X over F_2 has four points, trace -1, discriminant -7; the centralizer of a Jordan block modulo 7 has square determinants", len(pts) + 1 == 4 and 1 - 4 * 2 == -7)
fr = M([[0, -2], [1, -1]])
cent = [(p0, q0) for p0 in range(7) for q0 in range(7) if (p0 * p0 - p0 * q0 + 2 * q0 * q0) % 7]
ok("every invertible p + q Frob modulo 7 has square determinant", all((p0 * p0 - p0 * q0 + 2 * q0 * q0) % 7 in (1, 2, 4) for p0, q0 in cent) and (fr ** 2 + fr + 2 * sp.eye(2)).applyfunc(lambda e: e % 7) == sp.zeros(2))
ok("log_3(2) = 6 modulo 9", plog(2, 3) % 9 == 6)


# ---------------------------------------------------------------- 5. the scalar test of Theorem 7.1 (rational parameters with dyadic contact 1 or 3)
def packet(a):
    a = Fr(a)
    P = sorted(pp for pp in {**factor(a.numerator), **factor(a.denominator), **factor((1 - a).numerator)} if pp != 2 and (val(a, pp), val(1 - a, pp)) != (0, 0))
    mm = {pp: val(a, pp) for pp in P + [2]}
    nn = {pp: val(1 - a, pp) for pp in P + [2]}
    lab = {pp: 0 if mm[pp] > 0 else 1 if nn[pp] > 0 else "i" for pp in P}
    return P, mm, nn, lab


def scalar_test(a):
    P, m, n, lab = packet(a)
    h = max(abs(m[2]), abs(n[2]))
    assert h in (1, 3)
    O = set()
    hist = []
    while True:
        new = set()
        for p in P:
            if p in O:
                continue
            e = {q: {0: n[q], 1: m[q], "i": n[q] - m[q]}[lab[p]] for q in P}
            d = {0: n[2], 1: m[2], "i": n[2] - m[2]}[lab[p]]
            R = Fr(2) ** d
            for q in O:
                R *= Fr(q) ** e[q]
            U, V = R.numerator, R.denominator
            C0 = U ** (p - 1) - V ** (p - 1)
            Cq = [V ** (p - 1) * e[q] * (q ** (p - 1) - 1) for q in P if q not in O and q != p]
            allc = [C0] + Cq
            if all(x0 == 0 for x0 in allc):
                continue
            bp = min(val(x0, p) for x0 in allc if x0)
            c0 = C0 // p ** bp % p
            cs = [x0 // p ** bp % p for x0 in Cq]
            sq = sorted({u * u % p for u in range(1, p)})
            vals = {c0}
            for c1 in cs:
                vals = {(w + c1 * s) % p for w in vals for s in sq}
            if 0 not in vals:
                new.add(p)
        if not new:
            break
        O |= new
        hist.append(sorted(new))
    rest = {lab[p] for p in P if p not in O}
    return len(rest) <= 1, sorted(O), sorted(rest, key=str), hist


ok("the scalar test recognizes 3/5, 3/11, 5/13, 7/9, 13/19 and 6/13", all(scalar_test(x)[0] for x in (Fr(3, 5), Fr(3, 11), Fr(5, 13), Fr(7, 9), Fr(13, 19), Fr(6, 13))))
ok("6/13: first three, then thirteen", scalar_test(Fr(6, 13))[3][:2] == [[3], [13]])
ok("5/14: no exclusion at all; 3/17: only three; 2/19: none", scalar_test(Fr(5, 14))[1] == [] and scalar_test(Fr(3, 17))[1] == [3] and scalar_test(Fr(2, 19))[1] == [] and not any(scalar_test(x)[0] for x in (Fr(5, 14), Fr(3, 17), Fr(2, 19))))
ok("3/5: L_3 = log_3 2 / log_3 5 is 2 modulo 3", (plog(2, 3) // 3) * pow(plog(5, 3) // 3, -1, 3) % 3 == 2)
L = lambda r0, p: plog(r0, p) // p % p

# ---------------------------------------------------------------- 6. joint tests: 3/17, 2/19, 5/14
N7, D7 = Dp(Fr(3, 17), 7)
ok("3/17 at seven: logs 5, 1, 4; D_7/7 = 0 and the numerator 3 modulo 7", (L(2, 7), L(3, 7), L(17, 7)) == (5, 1, 4) and N7 == 2 and D7 // 7 % 7 == 0 and D7 % 7 == 0 and (-6 * L(2, 7) - 2 * L(3, 7)) % 7 == 3)
ok("3/17 at three: log_3(2)/3 = log_3(7)/3 = 2, log_3(17)/3 = 0 modulo 3", (L(2, 3), L(7, 3), L(17, 3)) == (2, 2, 0))
N17, D17 = Dp(Fr(2, 19), 17)
ok("2/19 at seventeen: logs 4, 13; C/17 = 11, D/17 = 2, ratio 14 a nonsquare", (L(2, 17), L(19, 17)) == (4, 13) and (-10 * L(2, 17)) % 17 == 11 and D17 // 17 % 17 == 2 and 11 * pow(2, -1, 17) % 17 == 14 and 14 not in {u * u % 17 for u in range(1, 17)})
N5, D5 = Dp(Fr(5, 14), 5)
N3, D3 = Dp(Fr(5, 14), 3)
ok("5/14: v_5(log_5 2) = 1, v_5(log_5 7) = 2, v_5(D_5) = 1; D_3 = 9 modulo 27, v_3(log_3 80) = 4", sv(plog(2, 5), 5, 8) == 1 and sv(plog(7, 5), 5, 8) == 2 and sv(D5, 5, 8) == 1 and D3 % 27 == 9 and sv(plog(80, 3), 3, 9) == 4 and N5 == 2 and N3 == 4)

# ---------------------------------------------------------------- 7. integral parameters 2..31: the dyadic table and the exceptional ten
tabl = {}
for lam in (12, 13, 15, 20, 21, 22, 28, 29):
    pa = lambda y0: (val(y0, 2), (Fr(y0) / Fr(2) ** val(y0, 2)))
    va, uA = pa(lam)
    vb, uB = pa(1 - lam)
    uA, uB = int(uA) % 8, int(uB) % 8
    sols = []
    for m in range(1, 5):
        if (m - va) % 2 == 0 and (0 - vb) % 2 == 0 and (uB - (1 - 2 ** m * uA)) % 8 == 0:
            sols.append((m, 0))
        if (0 - va) % 2 == 0 and (m - vb) % 2 == 0 and (uA - (1 - 2 ** m * uB)) % 8 == 0:
            sols.append((0, m))
        if (m - va) % 2 == 0 and (m - vb) % 2 == 0 and (uB - (2 ** m - uA)) % 8 == 0:
            sols.append((-m, -m))
    tabl[lam] = ((uA, uB), sorted(sols))
want = {12: ((3, 5), [(-4, -4), (2, 0)]), 13: ((5, 5), [(0, 2), (2, 0)]), 15: ((7, 1), [(0, 1)]), 20: ((5, 5), [(0, 2), (2, 0)]), 21: ((5, 3), [(-4, -4), (0, 2)]), 22: ((3, 3), [(1, 0)]),
        28: ((7, 5), [(-2, -2), (2, 0)]), 29: ((5, 1), [(0, 2), (4, 0)])}
ok("the dyadic table of the parameters 12, 13, 15, 20, 21, 22, 28, 29", tabl == {k: (v[0], sorted(v[1])) for k, v in want.items()}, )
ok("15: v_5(log_5 2) = 1, v_5(log_5 7) = 2; 21: 3^4-1 = 80, 7^4-1 = 2400; 22: v_11(3^10-1) = 2, v_11(7^10-1) = 1", val(2 ** 4 - 1, 5) == 1 and val(7 ** 4 - 1, 5) == 2 and val(80, 5) == 1 and val(2400, 5) == 2 and val(3 ** 10 - 1, 11) == 2 and val(7 ** 10 - 1, 11) == 1)
cov = set(range(2, 32))
single = {lam for lam in cov if len([p for p in factor(lam * (lam - 1)) if p != 2]) <= 1}
ppn = {lam for lam in cov if len(factor([y0 for y0 in (lam, lam - 1) if y0 % 2][0])) == 1 and max(val(lam, 2), val(lam - 1, 2)) % 2 == 1 and [y0 for y0 in (lam, lam - 1) if y0 % 2][0] > 1}
ok("the parameters left after 2..9 and the prime-power-neighbour criterion are exactly 12, 13, 15, 16, 17, 20, 21, 22, 28, 29 (17 has one odd bad prime and is also covered by the one-label theorem)", cov - set(range(2, 10)) - ppn == {12, 13, 15, 16, 17, 20, 21, 22, 28, 29} and {3, 4, 5, 8, 9, 17} <= single)
ok("the prime-power-neighbour list includes 10, 11, 14, 18, 19, 23, 24, 25, 26, 27, 30, 31", {10, 11, 14, 18, 19, 23, 24, 25, 26, 27, 30, 31} <= ppn)
ok("j(6) = 1906624/225, j(7) = 5088448/441", jinv(6) == Fr(1906624, 225) and jinv(7) == Fr(5088448, 441))

# ---------------------------------------------------------------- 8. 34, 35, 36, 52, 288, 10/23, 11/50, 88, 120
ok("34: (3^16-1)/17 = 10, (11^16-1)/17 = 9, -10/9 = 14 a nonsquare modulo 17; log residues 5, 3 at eleven", (3 ** 16 - 1) // 17 % 17 == 10 and (11 ** 16 - 1) // 17 % 17 == 9 and -10 * pow(9, -1, 17) % 17 == 14
   and (2 ** 10 - 1) // 11 % 11 == 5 and (17 ** 10 - 1) // 11 % 11 == 3 and -5 * pow(3, -1, 11) % 11 == 2 and 2 not in {u * u % 11 for u in range(1, 11)} and sv(plog(2, 3), 3, 8) == 1 and sv(plog(17, 3), 3, 8) == 2)
n17, d17 = Dp(35, 17)
n5, d5 = Dp(35, 5)
ok("35 at seventeen: numerator 10, denominator 8, ratio 14", L(2, 17) == 4 and (-6 * 4) % 17 == 10 and d17 // 17 % 17 == 8 and 10 * pow(8, -1, 17) % 17 == 14)
ok("35 at five: log_5 (2, 17, 7) = 10, 5, 0 modulo 25, log_5(q_5) = 5 modulo 25; alpha = 3, beta = 4", [plog(x0, 5) % 25 for x0 in (2, 17, 7)] == [10, 5, 0] and d5 % 25 == 5 and -10 // 5 * pow(1, -1, 5) % 5 == 3 and (-80 // 5) * pow(1, -1, 5) % 5 == 4)
n7, d7 = Dp(36, 7)
ok("36: log_5 2 = 10, log_5 3 = 20 modulo 25; at seven numerator 4, denominator 6, ratio 3", plog(2, 5) % 25 == 10 and plog(3, 5) % 25 == 20 and (L(5, 7), L(2, 7)) == (1, 5) and (2 - 40) % 7 == 4 and d7 // 7 % 7 == 6 and 4 * pow(6, -1, 7) % 7 == 3)
ok("52: residues 4, 12 at 17; 2, 1 at 3; 10, 5, 4 at 13 and the exclusions", (L(2, 17), L(13, 17)) == (4, 12) and (L(2, 3), L(13, 3)) == (2, 1) and (L(2, 13), L(3, 13), L(17, 13)) == (10, 5, 4)
   and [(-4 * e) * pow(12, -1, 17) % 17 for e in (2, 0, -2)] == [5, 0, 12] and not {5, 12} & {u * u % 17 for u in range(1, 17)} and (20 - 4) * pow(5, -1, 13) % 13 == 11 and 11 not in {u * u % 13 for u in range(1, 13)})
n41, d41 = Dp(288, 41)
ok("288: log_2(7)/8 = 3, log_2(41)/8 = 1 modulo 8; at seven 5, 1 give 5, a nonsquare; at forty-one 18, 4: 28, 21, ratio 15 a nonsquare", plog(7, 2, 16) // 8 % 8 == 3 and plog(41, 2, 16) // 8 % 8 == 1
   and -5 * 5 * pow(2 * 1, -1, 7) % 7 == 5 and 5 not in {1, 2, 4} and (L(2, 41), L(7, 41)) == (18, 4) and (2 * 4 - 8 * 18) % 41 == 28 and d41 // 41 % 41 == 21 and 28 * pow(21, -1, 41) % 41 == 15 and pow(15, 20, 41) == 40)
a0 = Fr(10, 23)
rowsT = {}
for p in (5, 13, 23):
    P, m, n, lab = packet(a0)
    reg = {0: [n[2] * L(2, p) % p, 0, n[13] * (L(13, p) if p != 13 else 0) % p, n[23] * (L(23, p) if p != 23 else 0) % p],
           1: [m[2] * L(2, p) % p, m[5] * (L(5, p) if p != 5 else 0) % p, 0, m[23] * (L(23, p) if p != 23 else 0) % p],
           "i": [(n[2] - m[2]) * L(2, p) % p, (0 - m[5]) * (L(5, p) if p != 5 else 0) % p, n[13] * (L(13, p) if p != 13 else 0) % p, 0]}[lab[p]]
    nnn, ddd = Dp(a0, p)
    f = {0: m, 1: n, "i": {k: -v for k, v in m.items()}}[lab[p]]
    tate = [(2 * f[2] - 8) * L(2, p) % p] + [2 * f[q0] * (L(q0, p) if q0 != p else 0) % p for q0 in (5, 13, 23)]
    tate[[5, 13, 23].index(p) + 1] = -(ddd // p) % p
    rowsT[p] = (reg, tate)
sol = {5: (4, 1, 4), 13: (10, 12, 1), 23: (2, 3, 2)}
printed = {5: ((0, 0, 3, 3), (3, 2, 0, 1)), 13: ((10, 12, 0, 0), (11, 0, 11, 0)), 23: ((17, 14, 8, 0), (9, 5, 0, 2))}


def prop(u, v, p):
    return any(all((k * x0 - y0) % p == 0 for x0, y0 in zip(u, v)) for k in range(1, p))


ok("   printed rows proportional to the recomputed ones, and the printed square-unit solutions solve them", all(prop(rowsT[p][0], printed[p][0], p) and prop(rowsT[p][1], printed[p][1], p)
   and all((r0[0] + sum(x0 * y0 for x0, y0 in zip(r0[1:], sol[p]))) % p == 0 for r0 in printed[p]) and all(s0 in {u * u % p for u in range(1, p)} for s0 in sol[p]) for p in (5, 13, 23)), )
five = [(u, v, w) for u in (1, 4) for v in (1, 4) for w in (1, 4) if (3 * v + 3 * w) % 5 == 0 and (3 + 2 * u + w) % 5 == 0]
ok("   at five the only square-unit tuple is (4, 1, 4); modulo eleven 7 + 2 = 9", five == [(4, 1, 4)] and 2 * pow(5, 9, 11) * pow(23, -9, 11) % 11 == 7 and 13 * pow(23, -9, 11) % 11 == 2)
ok("   at thirteen the logs are 10, 12, 0 and the sum is 9", (L(2, 13), L(5, 13), L(23, 13)) == (10, 12, 0) and (10 + 12) % 13 == 9)
a1_ = Fr(11, 50)
printed = {3: (2, 0, 1, 2, 1, 1), 5: (2, 4, 0, 2, 3, 4), 11: (6, 0, 4, 0, 1, 3), 13: (10, 5, 12, 3, 0, 10)}
for p, want_ in printed.items():
    got = tuple(0 if q0 == p else L(q0, p) for q0 in (2, 3, 5, 11, 13)) + ((Dp(a1_, p)[1] // p) % p,)
    assert got == want_, (p, got, want_)
ok("11/50: the table of logarithms and D_p/p at 3, 5, 11, 13; j = 64*2071^3/(625*121*1521)", jinv(a1_) == Fr(64 * 2071 ** 3, 625 * 121 * 1521))
sq11 = {u * u % 11 for u in range(1, 11)}
sols = sorted((v, w, z0) for v in sq11 for w in sq11 for z0 in sq11 if (5 + 3 * v + z0) % 11 == 0 and (6 + 6 * v + 8 * w) % 11 == 0)
ok("11/50 at eleven: exactly (1, 4, 3) and (9, 9, 1)", sols == [(1, 4, 3), (9, 9, 1)], )


def AB23(u, v, w, z0):
    i2 = pow(2, -1, 23)
    return pow(11, w, 23) * i2 * pow(5, -2 * v, 23) % 23, pow(3, u, 23) * pow(13, z0, 23) * i2 * pow(5, -2 * v, 23) % 23


ok("   modulo twenty-three: (14, 9) and (15, 9)", AB23(1, 1, 15, 3) == (14, 9) and AB23(1, 9, 9, 1) == (15, 9))


def count(t0, p):
    return 1 + sum(sum(1 for y0 in range(p) if (y0 * y0 - x0 * (x0 - 1) * (x0 - t0)) % p == 0) for x0 in range(p))


ok("   #E_20(F_23) = 32, #E_15(F_23) = 16 and 11/50 = 20 modulo 23", count(20, 23) == 32 and count(15, 23) == 16 and 11 * pow(50, -1, 23) % 23 == 20)
ok("   at thirteen: v = 10 a square, z = 8 a nonsquare", (6 + 2 * 10) % 13 == 0 and (1 + 4 * 10 + 3 * 8) % 13 == 0 and 10 in {u * u % 13 for u in range(1, 13)} and 8 not in {u * u % 13 for u in range(1, 13)})
ok("88: v_11(3^10-1) = 2, v_11(29^10-1) = 1; 120: weights 1, 2 / 2, 1", val(3 ** 10 - 1, 11) == 2 and val(29 ** 10 - 1, 11) == 1 and (val(48, 3), val(288, 3), val(2400, 5), val(83520, 5)) == (1, 2, 2, 1) and 17 ** 4 - 1 == 83520)

# ---------------------------------------------------------------- 9. the congruence part: H_2, SL_2(F_3), A_5, genera
x2, y2 = M([[1, 2], [0, 1]]), M([[1, 0], [-2, 1]])
com = lambda u, v: u * v * u.inv() * v.inv()
cc = com(x2, y2)
ok("[U(2), L(-2)] = [[13, 8], [8, 5]]", cc == M([[13, 8], [8, 5]]))
ok("the integer matrices c^4, [x, c], [y, c]", cc ** 4 == M([[75025, 46368], [46368, 28657]]) and com(x2, cc) == M([[465, -752], [128, -207]]) and com(y2, cc) == M([[81, -128], [-112, 177]]))
lead = lambda g: (g - sp.eye(2)).applyfunc(lambda e: (e // 16) % 2)
ok("leading terms I, I + e_12, I + e_21", lead(cc ** 4) == sp.eye(2) and lead(com(x2, cc)) == M([[1, 1], [0, 1]]) and lead(com(y2, cc)) == M([[1, 0], [1, 1]]))


def gen(gs, mod):
    idt = (1, 0, 0, 1)
    mu = lambda u, v: ((u[0] * v[0] + u[1] * v[2]) % mod, (u[0] * v[1] + u[1] * v[3]) % mod, (u[2] * v[0] + u[3] * v[2]) % mod, (u[2] * v[1] + u[3] * v[3]) % mod)
    seen, todo = {idt}, [idt]
    while todo:
        g0 = todo.pop()
        for h0 in gs:
            k = mu(g0, h0)
            if k not in seen:
                seen.add(k)
                todo.append(k)
    return seen, mu


G16, mu = gen([(1, 2, 0, 1), (1, 0, 14, 1)], 16)
invm = lambda u, mod: (u[3] % mod, -u[1] % mod, -u[2] % mod, u[0] % mod)
cset = {mu(mu(u, v), mu(invm(u, 16), invm(v, 16))) for u in G16 for v in ((1, 2, 0, 1), (1, 0, 14, 1))}
D16, _ = gen(sorted(cset), 16)
ok("|H_2 mod 16| = 256, derived subgroup of order 4 generated by c, abelianization of order 64", len(G16) == 256 and len(D16) == 4 and (13, 8, 8, 5) in D16)
G32, _ = gen([(1, 2, 0, 1), (1, 0, 30, 1)], 32)
ok("|H_2 mod 32| = 2048", len(G32) == 2048)
G3, mu3 = gen([(1, 1, 0, 1), (1, 0, 1, 1)], 3)
inv3 = lambda u: (u[3] % 3, -u[1] % 3, -u[2] % 3, u[0] % 3)
D3g, _ = gen(sorted({mu3(mu3(u, v), mu3(inv3(u), inv3(v))) for u in G3 for v in G3}), 3)
ok("SL_2(F_3) has order 24, derived subgroup of order 8, and U(2), L(-2) have the same nontrivial class", len(G3) == 24 and len(D3g) == 8 and (1, 2, 0, 1) not in D3g and mu3((1, 2, 0, 1), inv3((1, 0, 1, 1))) in D3g)
for N0, dd0, e0, g0 in ((3, 12, 3, 1), (4, 4, 2, 0), (5, 60, 5, 13), (7, 168, 7, 49)):
    assert 2 * g0 - 2 == dd0 * (1 - Fr(3, e0)), N0
ok("genera 1, 0, 13, 49 of the projective covers")
zz = sp.symbols("zz")
tz = 4 * zz ** 2 / (1 + zz ** 2) ** 2
ok("J(t(z)) = 16 (z^8 + 14 z^4 + 1)^3 / (z^4 (z^4-1)^4)", sp.simplify(256 * (tz ** 2 - tz + 1) ** 3 / (tz ** 2 * (1 - tz) ** 2) - 16 * (zz ** 8 + 14 * zz ** 4 + 1) ** 3 / (zz ** 4 * (zz ** 4 - 1) ** 4)) == 0)
for l0 in (5, 7, 11, 13, 17, 19, 23):
    idx = 6 * (l0 + 1)
    assert 1 + Fr(idx, 12) - Fr(6, 2) == Fr(l0 - 3, 2)
ok("genus of X_0(4l) is (l-3)/2")
# centralizer statement at three
Fm32 = [((3 + 4 * i) % 32, (2 + 4 * j) % 32, (2 + 4 * k) % 32, (-3 - 4 * i) % 32) for i in range(8) for j in range(8) for k in range(8)]
Fm32 = [f0 for f0 in Fm32 if (f0[0] * f0[3] - f0[1] * f0[2]) % 32 == 3]
m32 = lambda u, v: ((u[0] * v[0] + u[1] * v[2]) % 32, (u[0] * v[1] + u[1] * v[3]) % 32, (u[2] * v[0] + u[3] * v[2]) % 32, (u[2] * v[1] + u[3] * v[3]) % 32)
bad32 = sum(1 for f0 in Fm32 for h0 in G32 if m32(f0, h0) == m32(h0, f0) and tuple(x0 % 16 for x0 in h0) not in D16)
ok("an element of H_2 mod 32 commuting with a Frobenius matrix at three (trace 0, determinant 3, [[3,2],[2,1]] mod 4) has zero abelian image (%d matrices)" % len(Fm32), len(Fm32) > 5 and bad32 == 0)
# five Klein four subgroups of PSL_2(F_5)
norm5 = lambda u: min(tuple(x0 % 5 for x0 in u), tuple(-x0 % 5 for x0 in u))
mu5 = lambda u, v: norm5((u[0] * v[0] + u[1] * v[2], u[0] * v[1] + u[1] * v[3], u[2] * v[0] + u[3] * v[2], u[2] * v[1] + u[3] * v[3]))
Vs = [[(0, 1, 4, 0), (0, 2, 2, 0), (2, 0, 0, 3)], [(1, 1, 3, 4), (2, 0, 1, 3), (2, 2, 0, 3)], [(1, 2, 4, 4), (2, 0, 3, 3), (2, 4, 0, 3)], [(1, 3, 1, 4), (2, 0, 2, 3), (2, 1, 0, 3)], [(1, 4, 2, 4), (2, 0, 4, 3), (2, 3, 0, 3)]]
Vs = [frozenset(norm5(u) for u in v) for v in Vs]
id5 = norm5((1, 0, 0, 1))
closed = all(all(mu5(u, v) in V | {id5} for u in V for v in V) for V in Vs)
inv5 = lambda u: norm5((u[3], -u[1], -u[2], u[0]))
perm = lambda g0: [Vs.index(frozenset(mu5(mu5(g0, u), inv5(g0)) for u in V)) + 1 for V in Vs]
pA, pB = perm((1, 2, 0, 1)), perm((1, 0, 3, 1))
ok("the five subgroups are closed and permuted by U(2), L(-2) as 5-cycles %s %s" % (pA, pB), closed and pA == [2, 3, 4, 5, 1] and sorted(pB) == [1, 2, 3, 4, 5] and all(pB[i] != i + 1 for i in range(5)))

# ---------------------------------------------------------------- 10. the parameter 254
p1, p2 = 127, 23
n127, d127 = Dp(254, 127)
n23, d23 = Dp(254, 23)
ok("254: logs 109, 35, 90, 110 at 127 and 6, 16, 5, 19 at 23", (L(2, 127), L(11, 127), L(23, 127), d127 // 127 % 127) == (109, 35, 90, 110) and (L(2, 23), L(11, 23), L(127, 23), d23 // 23 % 23) == (6, 16, 5, 19))
a127 = -6 * 109 * pow(110, -1, 127) % 127
b127 = -35 * pow(90, -1, 127) % 127
a23 = -6 * pow(5, -1, 23) % 23
b23 = (2 * 16 - 8 * 6) * pow(19, -1, 23) % 23
ok("   (31, 49) modulo 127 and (8, 4) modulo 23, with square roots 44, 7 and 10, 2", (a127, b127, a23, b23) == (31, 49, 8, 4) and (44 ** 2 % 127, 7 ** 2 % 127, 10 ** 2 % 23, 2 ** 2 % 23) == (31, 49, 8, 4))
ok("   modulo forty-seven both residues are 33", 2 * pow(127, 31, 47) % 47 == 33 and -11 * pow(23, 27, 47) % 47 == 33 and 31 % 2 == 1 and 31 % 23 == 8 and 27 % 2 == 1 and 27 % 23 == 4)
ok("   discriminant 2^6 11^2 23^2 127^2; at eleven both logs 6, ratio 10 a nonsquare", 16 * 254 ** 2 * 253 ** 2 == 2 ** 6 * 11 ** 2 * 23 ** 2 * 127 ** 2 and (2 ** 10 - 1) // 11 * pow(10, -1, 11) % 11 == L(2, 11) and L(2, 11) == L(127, 11) == 6 and 10 not in sq11)

# ---------------------------------------------------------------- 11. cubics
aa = sp.symbols("aa")
bb = 1 - aa
d = aa * bb
k = d ** 2 / 4
U, V_ = sp.symbols("U V_")
ok("the degree-three map and the three-isogeny identities", sp.expand((U ** 3 + k) * (U ** 3 - 8 * k) ** 2 - (U ** 3 + 4 * k) ** 3 + 27 * k * U ** 6) == 0)
Xs, Ys, Zs = sp.symbols("Xs Ys Zs")
lhs = (d * (aa * Xs ** 3 - bb * Ys ** 3) / 2) ** 2 - (-d * Xs * Ys) ** 3 * 1 - k * (aa * Xs ** 3 + bb * Ys ** 3) ** 2
ok("   v^2 = u^3 + d^2/4 on the cubic", sp.expand(lhs) == 0)
ok("   T_a = (4(1-d), 4(a-b)(d+2)) lies on y^2 = x^3 - 432 d^2", sp.expand((4 * (aa - bb) * (d + 2)) ** 2 - (4 * (1 - d)) ** 3 + 432 * d ** 2) == 0)
ds = sp.symbols("ds")
ok("   (1-d)^3 = 27 d^2 is d^3 + 24 d^2 + 3 d - 1 = 0, values 27 and 19 at 1 and -1", sp.expand(27 * ds ** 2 - (1 - ds) ** 3 - (ds ** 3 + 24 * ds ** 2 + 3 * ds - 1)) == 0 and (1 + 24 + 3 - 1, -1 + 24 - 3 - 1) == (27, 19))
ok("25/81: j = 549871953124/200930625, 7^4-1 = 2400, (81/8)^4-1 = 5^3 344341/4096", jinv(Fr(25, 81)) == Fr(549871953124, 200930625) and Fr(81, 8) ** 4 - 1 == Fr(125 * 344341, 4096) and 344341 % 5 != 0 and val(2400, 5) == 2)
cnt = lambda p, A, B: 1 + sum(sum(1 for y0 in range(p) if (y0 * y0 - x0 ** 3 - A * x0 - B) % p == 0) for x0 in range(p))
ok("y^2 = x^3 - 48: 6 points modulo 5, 21 modulo 13; 2(4,-4) = (28, 148)", cnt(5, 0, -48) == 6 and cnt(13, 0, -48) == 21 and (3 * 16 / Fr(-8)) ** 2 - 8 == 28 and Fr(48, -8) * (4 - 28) + 4 == 148)
ok("E_4 and E_9 over F_17: 16 points each", count(4, 17) == 16 and count(9, 17) == 16 and jinv(4) == Fr(35152, 9) and jinv(9) == Fr(1556068, 81))
ok("E_5: c_4 = 336, Delta = 6400, j = 148176/25; -4 is not a fifth power modulo 25", 16 * (25 - 5 + 1) == 336 and 16 * 25 * 16 == 6400 and jinv(5) == Fr(148176, 25) and sorted({pow(u, 5, 25) for u in range(25) if u % 5}) == [1, 7, 18, 24])
NF, uF = nome(jinv(5), 5, 8)
ok("F(5) = 6 modulo 25 from the nome of E_5", NF == 2 and uF * 256 % 25 == 6)
ok("the kernel of the congruence character map: generators (24,0), (0,24), (8,-8)", all(((u % 8, v % 8, (u + v) % 3) == (0, 0, 0)) == any((u - 24 * i - 8 * j) % 72 == 0 and (v + 8 * j) % 24 == 0 for i in range(3) for j in range(9)) for u in range(0, 72) for v in range(0, 24)), )
print("all checks passed")

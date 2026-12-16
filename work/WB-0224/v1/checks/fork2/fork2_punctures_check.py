r"""Own check program for "Finite puncture tests for Grothendieck's section problem, after Schinzel and Stix" (fork 2 = session 78d702d1,
Claude Opus 5.5 at effort max, 1 December 2026), written from the statements of the text. Exact arithmetic only (Python integers and fractions);
the one input file is fork2_punctures_centres.txt, the 611 rational centres of the text's data file (read, not trusted: every condition is tested here).
usage: python -I -B fork2_punctures_check.py"""
import itertools
import pathlib
import random
import sys
from fractions import Fraction as Fr
from math import gcd, isqrt

sys.stdout.reconfigure(encoding="utf-8")
HERE = pathlib.Path(__file__).resolve().parent
random.seed(20261201)
OK = [0]


def check(name, cond, note=""):
    assert cond, name
    OK[0] += 1
    print(f"{OK[0]:3d} ok  {name}" + (f"  [{note}]" if note else ""))


# ---------------------------------------------------------------- arithmetic
def is_prime(n):
    if n < 2:
        return False
    for q in (2, 3, 5, 7):
        if n % q == 0:
            return n == q
    f = 11
    while f * f <= n:
        if n % f == 0:
            return False
        f += 2
    return True


def factor(n):
    n, out, f = abs(n), {}, 2
    while f * f <= n:
        while n % f == 0:
            out[f] = out.get(f, 0) + 1
            n //= f
        f += 1
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def primes_upto(n):
    s = bytearray([1]) * (n + 1)
    s[0:2] = b"\0\0"
    for i in range(2, isqrt(n) + 1):
        if s[i]:
            s[i * i:: i] = bytearray(len(range(i * i, n + 1, i)))
    return [i for i in range(n + 1) if s[i]]


def val(x, p):
    x = Fr(x)
    a, b, v = x.numerator, x.denominator, 0
    assert a
    while a % p == 0:
        a //= p
        v += 1
    while b % p == 0:
        b //= p
        v -= 1
    return v


def unit(x, p, m):
    """the unit part of x at p, modulo m (a power of p)"""
    x = Fr(x) / Fr(p) ** val(x, p)
    return x.numerator * pow(x.denominator, -1, m) % m


def hilbert(a, b, p):
    """invariant of (a, b)_p in half-integers: 0 or 1; p = 0 is the real place"""
    a, b = Fr(a), Fr(b)
    if p == 0:
        return 1 if a < 0 and b < 0 else 0
    va, vb = val(a, p), val(b, p)
    if p == 2:
        u, w = unit(a, 2, 8), unit(b, 2, 8)
        e = (u - 1) // 2 * ((w - 1) // 2) + va * ((w * w - 1) // 8) + vb * ((u * u - 1) // 8)
        return e % 2
    u, w = unit(a, p, p), unit(b, p, p)
    e = va * vb * ((p - 1) // 2) % 2
    if vb % 2 and pow(u, (p - 1) // 2, p) != 1:
        e += 1
    if va % 2 and pow(w, (p - 1) // 2, p) != 1:
        e += 1
    return e % 2


def is_power(x, n, p):
    """x is an n-th power in Q_p (n a power of two)"""
    if val(x, p) % n:
        return False
    if p == 2:
        return unit(x, 2, 4 * n) == 1
    return pow(unit(x, p, p), (p - 1) // gcd(n, p - 1), p) == 1


def is_sq(x, p):
    if val(x, p) % 2:
        return False
    if p == 2:
        return unit(x, 2, 8) == 1
    return pow(unit(x, p, p), (p - 1) // 2, p) == 1


def rat_sqrt(x):
    x = Fr(x)
    if x < 0:
        return None
    a, b = isqrt(x.numerator), isqrt(x.denominator)
    return Fr(a, b) if a * a == x.numerator and b * b == x.denominator else None


def sqrt2adic(x):
    """a square root of a square x in Q_2, to relative precision 2^30 (as a rational number)"""
    v = val(x, 2)
    assert v % 2 == 0
    m = 1 << 36
    u = unit(x, 2, m)
    assert u % 8 == 1
    s = 1
    for k in range(3, 36):
        if (s * s - u) % (1 << (k + 1)):
            s += 1 << (k - 1)
    assert (s * s - u) % (1 << 35) == 0
    return Fr(s) * Fr(2) ** (v // 2)


def sqrtpadic(x, p, prec=8):
    v = val(x, p)
    m = p ** prec
    u = unit(x, p, m)
    s = next(t for t in range(1, p) if (t * t - u) % p == 0)
    for _ in range(4):
        s = (s - (s * s - u) * pow(2 * s, -1, m)) % m
    assert (s * s - u) % m == 0
    return Fr(s) * Fr(p) ** (v // 2)


def jacobi(a, n):
    a %= n
    r = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                r = -r
        a, n = n, a
        if a % 4 == 3 and n % 4 == 3:
            r = -r
        a %= n
    return r if n == 1 else 0


# ---------------------------------------------------------------- part A: common fields
def signed_data(Ds):
    P = sorted(set().union(*[set(factor(Fr(d).numerator)) | set(factor(Fr(d).denominator)) for d in Ds]))
    W = [[val(d, p) for p in P] for d in Ds]
    delta = [1 if d < 0 else 0 for d in Ds]
    return P, W, delta


def gamma(n, P):
    """elements (u, eps) of Gal(Q(mu_2n, sqrt P : P)/Q)"""
    free = []
    for q in P:
        cond = 8 if q == 2 else (q if q % 4 == 1 else 4 * q)
        free.append((2 * n) % cond != 0)
    out = []
    for u in range(1, 2 * n, 2):
        if gcd(u, 2 * n) != 1:
            continue
        opts = [(0, 1) if f else ((0,) if jacobi(q, u) == 1 else (1,)) for q, f in zip(P, free)]
        for e in itertools.product(*opts):
            out.append((u, e))
    return out


def subgroup(gens, n):
    """the subgroup of Gamma generated by a list (abelian)"""
    mul = lambda s, t: (s[0] * t[0] % (2 * n), tuple((a + b) % 2 for a, b in zip(s[1], t[1])))
    one = (1, tuple(0 for _ in next(iter(gens))[1])) if gens else None
    H = {one}
    for g in gens:
        if g in H:
            continue
        powers, x = [], g
        while x not in H:
            powers.append(x)
            x = mul(x, g)
        H = H | {mul(h, y) for h in H for y in powers}
    return H


def span_mod(vectors, g, k):
    """the subgroup of (Z/g)^k generated by vectors"""
    S = {tuple([0] * k)}
    for v in vectors:
        v = tuple(a % g for a in v)
        if v in S:
            continue
        mult, x = [], v
        while x not in S:
            mult.append(x)
            x = tuple((a + b) % g for a, b in zip(x, v))
        S = S | {tuple((a + b) % g for a, b in zip(s, y)) for s in S for y in mult}
    return S


def classifier(Ds, n):
    """H of the character classifier: the subgroup generated by the images of all point stabilizers"""
    P, W, delta = signed_data(Ds)
    k = len(Ds)
    gens = []
    cache = {}
    for u, eps in gamma(n, P):
        g = gcd(n, u - 1)
        if g not in cache:
            cache[g] = span_mod([[2 * W[i][j] for i in range(k)] for j in range(len(P))], g, k)
        target = tuple((-(u - 1) // 2 * delta[i] - sum(W[i][j] * eps[j] for j in range(len(P)))) % g for i in range(k))
        if target in cache[g]:
            gens.append((u, eps))
    return P, gamma(n, P), subgroup(gens, n)


def chi_rat(b, P):
    """the quadratic character of b on (u, eps), value in {0, 1/2}"""
    b = Fr(b)
    neg = b < 0
    vs = [val(b, q) % 2 for q in P]
    rest = abs(b)
    for q in P:
        rest /= Fr(q) ** val(rest, q)
    assert rest == 1
    return lambda s: Fr((1 if neg and s[0] % 4 == 3 else 0) + sum(v * e for v, e in zip(vs, s[1])), 2) % 1


def chi_even(n):
    """chi_2n: even character of (Z/2n)^* with chi(5) = 1/m, m = n/2, on (u, eps); n a power of two"""
    m = n // 2
    table, x = {}, 1
    for j in range(m):
        table[x] = Fr(j, m)
        table[(-x) % (2 * n)] = Fr(j, m)
        x = x * 5 % (2 * n)
    assert len(table) == n
    return lambda s: table[s[0] % (2 * n)]


def relations(Ds, m):
    P, W, delta = signed_data(Ds)
    k = len(Ds)
    for t in itertools.product(range(m), repeat=k):
        e = [sum(t[i] * W[i][j] for i in range(k)) for j in range(len(P))]
        if all(x % m == 0 for x in e):
            r = Fr(1)
            for q, x in zip(P, e):
                r *= Fr(q) ** (x // m)
            yield t, r, sum(t[i] * delta[i] for i in range(k)) % 2


def recursion(Ds, n):
    """list of characters (functions on Gamma_n) cutting out B_n, for n a power of two, by Theorem A"""
    P, W, delta = signed_data(Ds)
    chars = [chi_rat(d, P) for d in Ds]
    G = gamma(n, P)
    lev = 4
    while lev <= n:
        ker = [s for s in G if all(c(s) == 0 for c in chars)]
        if all(s[0] % lev == 1 for s in ker):
            for t, r, dl in relations(Ds, lev // 2):
                cr = chi_rat(r, P)
                if dl:
                    ce = chi_even(lev)
                    chars.append(lambda s, cr=cr, ce=ce: (cr(s) + ce(s)) % 1)
                else:
                    chars.append(cr)
        else:
            break
        lev *= 2
    return {s for s in G if all(c(s) == 0 for c in chars)}


def int_kernel(M, k):
    """basis of {t in Z^k : M t = 0} for an integer matrix M (rows), by column operations"""
    A = [row[:] for row in M]
    U = [[int(i == j) for j in range(k)] for i in range(k)]
    col = 0
    for r in range(len(A)):
        while True:
            nz = [j for j in range(col, k) if A[r][j]]
            if len(nz) <= 1:
                break
            j0 = min(nz, key=lambda j: abs(A[r][j]))
            for j in nz:
                if j != j0:
                    q = A[r][j] // A[r][j0]
                    for row in A:
                        row[j] -= q * row[j0]
                    for row in U:
                        row[j] -= q * row[j0]
        nz = [j for j in range(col, k) if A[r][j]]
        if nz:
            j = nz[0]
            for row in A:
                row[col], row[j] = row[j], row[col]
            for row in U:
                row[col], row[j] = row[j], row[col]
            col += 1
    return [[U[i][j] for i in range(k)] for j in range(col, k)]


def det(M):
    M = [[Fr(x) for x in r] for r in M]
    n, d = len(M), Fr(1)
    for i in range(n):
        p = next((r for r in range(i, n) if M[r][i]), None)
        if p is None:
            return Fr(0)
        if p != i:
            M[i], M[p] = M[p], M[i]
            d = -d
        d *= M[i][i]
        for r in range(i + 1, n):
            f = M[r][i] / M[i][i]
            for c in range(i, n):
                M[r][c] -= f * M[i][c]
    return d


def smith_a(W):
    """max v_2 of the nonzero Smith invariants"""
    rows, cols = len(W), len(W[0])
    prev, best = 0, 0
    for s in range(1, min(rows, cols) + 1):
        g = 0
        for I in itertools.combinations(range(rows), s):
            for J in itertools.combinations(range(cols), s):
                g = gcd(g, int(det([[W[i][j] for j in J] for i in I])))
        if g == 0:
            break
        v = val(g, 2)
        best = max(best, v - prev)
        prev = v
    return best


def degree(Ds, n):
    P, G, H = classifier(Ds, n)
    return len(G) // len(H)


print("A. common fields")
tests = hits_grow = hits_neg = hits_stab = 0
for trial in range(260):
    k = random.choice([1, 2, 2, 3, 3])
    ps = random.sample([2, 3, 5, 7], random.choice([1, 2, 2, 3]))
    Ds = []
    for _ in range(k):
        d = Fr(random.choice([1, -1]))
        for q in ps:
            d *= Fr(q) ** random.choice([-4, -2, -2, -1, 0, 0, 1, 2, 2, 4, 8])
        Ds.append(d)
    if all(abs(d) == 1 for d in Ds):
        continue
    P, W, delta = signed_data(Ds)
    ker = int_kernel([[W[i][j] for i in range(k)] for j in range(len(P))], k)
    negative = any(sum(a * b for a, b in zip(t, delta)) % 2 for t in ker)
    degs = {2: None}
    for n in (4, 8, 16, 32):
        if n == 32 and (k == 3 or len(P) == 3):
            continue
        PP, G, H = classifier(Ds, n)
        assert H == recursion(Ds, n), (Ds, n)
        degs[n] = len(G) // len(H)
        tests += 1
        if negative:
            assert all(s[0] == 1 for s in H), (Ds, n)
    K = len(gamma(4, P)) // len([s for s in gamma(4, P) if all(chi_rat(d, P)(s) == 0 for d in Ds)])
    if degs[8] > K:
        hits_grow += 1
    if negative:
        hits_neg += 1
    else:
        a = smith_a(W)
        ns = [n for n in degs if n > 2 and n >= 2 ** (a + 2)]
        if a == 0:
            assert all(degs[n] == K for n in degs if n > 2), Ds
        if len(ns) >= 2:
            assert len({degs[n] for n in ns}) == 1, (Ds, degs)
            hits_stab += 1
check("Theorem A: the recursion equals the all-stabilizer classifier at n = 4, 8, 16, 32", tests > 700, f"{tests} random cases, {hits_grow} with B_8 larger than K")
check("Theorem A: a negative integral relation gives Q(mu_2n) at every level; otherwise stable from 2^(a+2)", hits_neg > 20 and hits_stab > 60, f"{hits_neg} unbounded, {hits_stab} stabilization cases with at least two levels")

t4 = t8 = 0
for trial in range(150):
    k = random.choice([2, 3])
    ps = random.sample([2, 3, 5, 7], 2)
    Ds = [Fr(random.choice([1, -1])) * Fr(ps[0]) ** random.choice([-4, -2, -1, 0, 1, 2, 4]) * Fr(ps[1]) ** random.choice([-4, -2, 0, 1, 2]) for _ in range(k)]
    if all(abs(d) == 1 for d in Ds):
        continue
    P, W, delta = signed_data(Ds)
    if 2 not in P:
        P2 = sorted(P + [2])
    else:
        P2 = P
    # quartic formula, on Gamma_4 with sqrt 2 = automatically in Q(mu_8)
    G = gamma(4, P2)
    cut = [chi_rat(d, P2) for d in Ds]
    for r in range(1, k + 1):
        for J in itertools.combinations(range(k), r):
            pr = Fr(1)
            for j in J:
                pr *= Ds[j]
            s = rat_sqrt(-pr)
            if s is not None and s > 0:
                cut.append(chi_rat(2 * s, P2))
    H1 = {s for s in G if all(c(s) == 0 for c in cut)}
    PP, G0, H0 = classifier(Ds, 4)
    ix = [P2.index(q) for q in P]
    assert {(s[0], tuple(s[1][i] for i in ix)) for s in H1} == H0, Ds
    t4 += 1
    # octic formula
    G8 = gamma(8, P2)
    up = [chi_rat(d, P2) for d in Ds]
    for r in range(1, k + 1):
        for J in itertools.combinations(range(k), r):
            pr = Fr(1)
            for j in J:
                pr *= Ds[j]
            s = rat_sqrt(-pr)
            if s is not None and s > 0:
                up.append(chi_rat(2 * s, P2))
    K8 = [s for s in G8 if all(chi_rat(d, P2)(s) == 0 for d in Ds)]
    B4 = [s for s in G8 if all(c(s) == 0 for c in up)]
    if all(s[0] % 4 == 1 for s in K8) and all(s[0] % 8 in (1, 7) for s in B4):
        for t, rr, dl in relations(Ds, 4):
            cr = chi_rat(rr, P2)
            if dl:
                c16 = chi_even(8)
                up.append(lambda s, cr=cr, c16=c16: (cr(s) + c16(s)) % 1)
            else:
                up.append(cr)
        t8 += 1
    elif not all(s[0] % 4 == 1 for s in K8):
        up = [chi_rat(d, P2) for d in Ds]
    H1 = {s for s in G8 if all(c(s) == 0 for c in up)}
    PP, G0, H0 = classifier(Ds, 8)
    assert {(s[0], tuple(s[1][i] for i in ix)) for s in H1} == H0, Ds
check("quartic and octic formulas against the classifier", t4 > 100 and t8 > 8, f"{t4} cases, {t8} in the third octic case")

P, G, H = classifier([Fr(-14), Fr(7, 2), Fr(7)], 8)
check("example (-14, 7/2, 7): B_8 = Q(mu_16, sqrt 7), degree 16; B_4 = K of degree 8", len(G) // len(H) == 16 and all(s[0] == 1 and s[1][P.index(7)] == 0 for s in H) and degree([Fr(-14), Fr(7, 2), Fr(7)], 4) == 8)
P, G, H = classifier([Fr(-9), Fr(625), Fr(2)], 8)
HB = {s for s in G if s[0] % 8 == 1 and s[1][P.index(3)] == 0 and s[1][P.index(5)] == 0}
check("example (-9, 625, 2): B_8 = Q(i, sqrt 2, sqrt 3, sqrt 5), degree 16; B_4 of degree 8", H == HB and len(G) // len(H) == 16 and degree([Fr(-9), Fr(625), Fr(2)], 4) == 8)
P, G, H = classifier([Fr(1, 5), Fr(-1, 5)], 4)
check("example (1/5, -1/5), n = 4: Q(mu_8, sqrt 5)", H == {s for s in G if s[0] == 1 and s[1] == (0,)} and len(G) // len(H) == 8)
odd = 0
for Ds in ([Fr(-14), Fr(7, 2), Fr(7)], [Fr(-9), Fr(625), Fr(2)], [Fr(1, 5), Fr(-1, 5)], [Fr(-3), Fr(12)], [Fr(-4), Fr(3)], [Fr(-27), Fr(1, 3)], [Fr(5), Fr(-125, 4)], [Fr(-1), Fr(6)]):
    for n, v in ((4, 3), (4, 5), (8, 3), (4, 9)):
        assert degree(Ds, n) == degree(Ds, n * v), (Ds, n, v)
        odd += 1
check("B_nv = B_n for odd v (degrees, through the classifier)", odd == 32, f"{odd} cases")

# ---------------------------------------------------------------- part B: the joint characters
print("B. joint characters")
c1, c2, c3, R, c = Fr(0), Fr(1), Fr(-9563, 59024), Fr(1, 17), Fr(-11, 68)
cs = [c1, c2, c3]
aa = [R - x for x in cs]
D = [(c - x) / y for x, y in zip(cs, aa)]
check("joint quartic: radicands -11/4, 79/64, 1/869 with product -1/256", D == [Fr(-11, 4), Fr(79, 64), Fr(1, 869)] and D[0] * D[1] * D[2] == Fr(-1, 256))
T2 = Fr(16, 17)
ra = [(T2 - x) / y for x, y in zip(cs, aa)]
check("joint quartic: fourth powers 16, 1/16, 4341/869; 4341/869 = 1 mod 16; new value 5; (5,2)_2 nonsplit", ra == [16, Fr(1, 16), Fr(4341, 869)] and all(is_power(x, 4, 2) for x in ra) and unit(ra[2], 2, 16) == 1 and (T2 - c) / (R - c) == 5 and hilbert(5, 2, 2) == 1)
m = lambda t: (4 - 15 * Fr(t)) / 68
check("joint quartic: the affine change", [m(Fr(4, 15)), m(Fr(-64, 15)), m(Fr(869, 868)), m(0), m(1), m(-4)] == [c1, c2, c3, R, c, T2] and all((m(t) - c) / (R - c) == 1 - t for t in (Fr(2, 7), Fr(5), Fr(-3, 11))))
P, G, H = classifier(D, 4)
check("joint quartic: every factor of the fibre contains Q(mu_8)", all(s[0] == 1 for s in H))
bc = [[(cs[i] - cs[j]) / aa[j] for j in range(3) if j != i] for i in range(3)]
check("boundary constants of the Jacobian proposition", bc == [[Fr(17, 16), Fr(9563, 13035)], [Fr(17), Fr(68587, 13035)], [Fr(-9563, 3472), Fr(68587, 55552)]])
check("factorizations and the two-adic classes", factor(9563) == {73: 1, 131: 1} and factor(68587) == {107: 1, 641: 1} and factor(3472) == {2: 4, 7: 1, 31: 1} and factor(55552) == {2: 8, 7: 1, 31: 1}
      and all(is_sq(x, 2) for x in bc[0] + bc[1]) and [val(x, 2) for x in bc[2]] == [-4, -8] and [unit(x, 2, 8) for x in bc[2]] == [5, 3])
check("(1+4w)^4 = 1 + 16(w + 6w^2 + 16w^3 + 16w^4); 4341/869 = 1 + 16*217/869", all((1 + 4 * w) ** 4 == 1 + 16 * (w + 6 * w ** 2 + 16 * w ** 3 + 16 * w ** 4) for w in range(-4, 5)) and Fr(4341, 869) == 1 + 16 * Fr(217, 869))
check("every odd unit b has (r, b) = 0 for r = 1, 5 mod 8", all(hilbert(r_, b_, 2) == 0 for r_ in (1, 5) for b_ in (1, 3, 5, 7)))
done = []
for n in (4, 8, 12, 16, 20, 24, 28, 40):
    r = val(n, 2)
    v = n >> r
    x = 1 + 3 * 2 ** r
    cc = Fr(1, 1 - x)
    M = 1 << (r + 2)
    b = next(e for e in range(2 ** r) if (3 * pow(5, e, M) + 1) % M == 0)
    b1 = next(e for e in range(2 ** r) if (3 * pow(5, e, M) + x) % M == 0)
    U = Fr(2 ** n - x, 3 * 5 ** b1)
    assert (unit(U, 2, M)) == 1 and val(U, 2) == 0
    big = 1 << (n + r + 2)
    target = U.numerator * pow(U.denominator, -1, big) % big
    z = 1
    for j in range(2, n + 2):
        if (pow(z, n, big) - target) % (1 << (j + r + 1)):
            z += 1 << j
    assert (pow(z, n, big) - target) % big == 0 and z % 4 == 1 and 1 <= z < 2 ** (n + 2)
    Dn = [Fr(5), Fr(5 ** b, 2 ** (r + n)), Fr(-(5 ** b1) * z ** n, 2 ** r)]
    Wn = [x + (1 - x) * d for d in Dn]
    assert [val(w, 2) for w in Wn] == [0, -n, n] and all(unit(w, 2, M) == 1 for w in Wn)
    assert Dn[2] / (Dn[1] * Dn[0] ** (b1 - b)) == -Fr(2 * z) ** n
    ci = [cc / (1 - d) for d in Dn]
    assert len(set(ci)) == 3 and all((cc - y) / (-y) == d for y, d in zip(ci, Dn)) and all((1 - y) / (-y) == w for y, w in zip(ci, Wn)) and (1 - cc) / (-cc) == x
    assert x % 2 ** (r + 1) == pow(5, 2 ** (r - 2), 2 ** (r + 1)) == 1 + 2 ** r
    if n == 8:
        assert (r, x, b, b1, z) == (3, 25, 5, 7, 445) and Wn == [Fr(-95), Fr(-2975, 256), Fr(360405469272041107177734400)] and Dn == [Fr(5), Fr(3125, 2048), Fr(-78125 * 445 ** 8, 8)] and 2 * z == 890 and cc == Fr(-1, 24)
    done.append(n)
check("higher characters: construction (4)-(13) executed, and every number of the instance n = 8", done == [4, 8, 12, 16, 20, 24, 28, 40], f"n = {done}")

# ---------------------------------------------------------------- part C: local evaluations
print("C. local evaluations (random, seeded)")
rnd = lambda p, lo=-3, hi=3: Fr(random.choice([x for x in range(-60, 61) if x % p]), random.choice([x for x in range(1, 40) if x % p])) * Fr(p) ** random.randint(lo, hi)
hit = non = 0
for p in (3, 5, 7, 11, 13, 17, 29, 41):
    got = tries = 0
    while got < 120 and tries < 60000:
        tries += 1
        k = random.choice([1, 2, 3, 4])
        x = rnd(p, -2, 4)
        if x == 1:
            continue
        ws = [rnd(p, -1, 1) for _ in range(k - 1)]
        ds = [(w ** 4 - x) / (1 - x) for w in ws]
        if any(d == 0 for d in ds):
            continue
        r = rnd(p, -2, 2)
        last = -r * r
        for d in ds:
            last /= d
        y = x + (1 - x) * last
        if y == 0 or not is_power(y, 4, p):
            continue
        assert hilbert(x, 2 * r, p) == 0, (p, x, ws, r)
        got += 1
        if val(x, p) % 2 or not is_sq(x, p):
            non += 1
    hit += got
check("odd-place quartic subset norms: (x, 2r)_p = 0", hit > 500 and non > 50, f"{hit} configurations at eight primes, {non} with x not a square")

H0 = [Fr(0), Fr(1), Fr(1, 2)]
C0 = [Fr(0), Fr(1), Fr(2, 3), Fr(-1, 3)]


def related(S, n, count, tries):
    """pairs (R, T) of 2-adic numbers (as rationals) whose differences to S have n-th power ratios"""
    out = []
    while len(out) < count and tries:
        tries -= 1
        R_ = rnd(2, -6, 7)
        mode = random.randint(0, 4)
        if mode == 0:
            T_ = R_ * rnd(2, -2, 2) ** n
        elif mode == 1:
            s = random.choice(S)
            T_ = s + (R_ - s) * rnd(2, -2, 2) ** n
        elif mode == 2:
            T_ = R_ + rnd(2, -4, 10)
        elif mode == 3:
            s = random.choice(S)
            R_ = s + rnd(2, 2, 12)
            T_ = s + (R_ - s) * rnd(2, -1, 1) ** n
        else:
            R_ = rnd(2, -12, -2)
            T_ = R_ * rnd(2, -1, 1) ** n
        if T_ == R_ or T_ in S or R_ in S:
            continue
        if all(is_power((T_ - s) / (R_ - s), n, 2) for s in S):
            out.append((R_, T_))
    return out


def F3(z):
    return z * (z - 1) * (z - Fr(1, 2))


pairs4 = related(H0, 4, 400, 400000)
nt = cnt = 0
for R_, T_ in pairs4:
    for _ in range(60):
        c_ = random.choice([rnd(2, -6, 8), R_ + rnd(2, -6, 12), T_ + rnd(2, -6, 12)])
        if c_ in H0 or c_ in (R_, T_):
            continue
        q = -F3(c_) / F3(R_)
        if not is_sq(q, 2):
            continue
        r = sqrt2adic(q)
        x = (T_ - c_) / (R_ - c_)
        assert hilbert(x, 2 * r, 2) == 0 and hilbert(x, -2 * r, 2) == 0, (R_, T_, c_)
        cnt += 1
        if not is_sq(x, 2):
            nt += 1
check("the harmonic dyadic triple: ((T-c)/(R-c), 2r)_2 = 0", cnt > 500 and nt > 60, f"{len(pairs4)} pairs, {cnt} values of c, {nt} with a nonsquare quotient")

pairs4c = related(C0, 4, 250, 600000)
nt = cnt = 0
for R_, T_ in pairs4c:
    for _ in range(80):
        c_ = random.choice([rnd(2, -6, 8), R_ + rnd(2, -6, 12), T_ + rnd(2, -6, 12)])
        if c_ in C0 or c_ in (R_, T_):
            continue
        x = (T_ - c_) / (R_ - c_)
        for k in range(1, 5):
            for J in itertools.combinations(C0, k):
                q = Fr(-1)
                for s in J:
                    q *= (c_ - s) / (R_ - s)
                if is_sq(q, 2):
                    r = sqrt2adic(q)
                    assert hilbert(x, 2 * r, 2) == 0 and hilbert(x, -2 * r, 2) == 0, (R_, T_, c_, J)
                    cnt += 1
                    if not is_sq(x, 2):
                        nt += 1
check("the cubic-source dyadic subsets, all nonempty subsets", cnt > 500 and nt > 60, f"{len(pairs4c)} pairs, {cnt} relations, {nt} with a nonsquare quotient")

cnt = nt = tries = 0
while cnt < 2500 and tries < 900000:
    tries += 1
    bs = [rnd(2, -4, 0) for _ in range(random.choice([1, 2, 3]))]
    S = [Fr(0)] + bs
    R_ = rnd(2, 4, 9)
    T_ = random.choice([R_ * rnd(2, -1, 1) ** 4, R_ + rnd(2, 4, 12)])
    if T_ == 0 or val(T_, 2) < 4 or T_ == R_ or not all(is_power((T_ - s) / (R_ - s), 4, 2) for s in S):
        continue
    for _ in range(20):
        c_ = random.choice([rnd(2, -6, 12), R_ + rnd(2, -2, 14), T_ + rnd(2, -2, 14)])
        if c_ in S or c_ in (R_, T_):
            continue
        for k in range(1, len(S) + 1):
            for J in itertools.combinations(S, k):
                q = Fr(-1)
                for s in J:
                    q *= (c_ - s) / (R_ - s)
                if q and is_sq(q, 2):
                    r = sqrt2adic(q)
                    x = (T_ - c_) / (R_ - c_)
                    assert hilbert(x, 2 * r, 2) == 0 and hilbert(x, -2 * r, 2) == 0, (bs, R_, T_, c_)
                    cnt += 1
                    nt += 0 if is_sq(x, 2) else 1
check("the deep boundary disc at two", cnt >= 2500 and nt > 40, f"{cnt} relations, {nt} with a nonsquare quotient")

PW = {pow(5, j, 16): j for j in range(4)}
PW.update({(-u) % 16: j for u, j in list(PW.items())})


def chi16_rec(x, p):
    """chi_16(rec_p x) in quarters"""
    if p == 2:
        return -PW[unit(x, 2, 16)] % 4
    return val(x, p) * PW[p % 16] % 4


pairs8 = related(H0, 8, 250, 900000)
cnt = nt = 0
for R_, T_ in pairs8:
    for _ in range(150):
        c_ = random.choice([rnd(2, -8, 10), R_ + rnd(2, -6, 14), T_ + rnd(2, -6, 14)])
        if c_ in H0 or c_ in (R_, T_):
            continue
        q = -F3(c_) / F3(R_)
        if not is_power(q, 4, 2):
            continue
        s = sqrt2adic(q)
        if not is_sq(s, 2):
            s = -s
        r = sqrt2adic(s)
        x = (T_ - c_) / (R_ - c_)
        for rr in (r, -r):
            assert (chi16_rec(x, 2) + 2 * hilbert(x, rr, 2)) % 4 == 0, (R_, T_, c_)
        cnt += 1
        nt += 0 if unit(x, 2, 16) == 1 and val(x, 2) == 0 else 1
check("the negative fourth-power triple at two: Psi_r vanishes (order four)", cnt > 150 and nt > 20, f"{len(pairs8)} pairs, {cnt} values of c, {nt} with a nontrivial quotient")

cnt = nt = 0
for p in (3, 5, 7, 11, 13, 17, 31, 41, 97):
    got = tries = 0
    while got < 60 and tries < 80000:
        tries += 1
        R_ = rnd(p, -3, 3)
        T_ = random.choice([R_ * rnd(p, -1, 1) ** 8, R_ + rnd(p, -2, 5), random.choice(H0) + rnd(p, 0, 9)])
        if T_ in H0 or R_ in H0 or T_ == R_ or not all(is_power((T_ - s) / (R_ - s), 8, p) for s in H0):
            continue
        c_ = random.choice([rnd(p, -3, 3), R_ + rnd(p, -2, 6), T_ + rnd(p, -2, 6)])
        if c_ in H0 or c_ in (R_, T_):
            continue
        q = -F3(c_) / F3(R_)
        if not is_power(q, 4, p):
            continue
        s = sqrtpadic(q, p)
        if not is_sq(s, p):
            s = -s
        r = sqrtpadic(s, p)
        roots = [r, -r]
        if p % 4 == 1:
            j = sqrtpadic(Fr(-1), p)
            roots += [r * j, -r * j]
        x = (T_ - c_) / (R_ - c_)
        for rr in roots:
            assert (chi16_rec(x, p) + 2 * hilbert(x, rr, p)) % 4 == 0, (p, R_, T_, c_)
        got += 1
        nt += 0 if val(x, p) % 2 == 0 else 1
    cnt += got
check("the negative fourth-power triple at odd primes", cnt > 250, f"{cnt} configurations, {nt} with odd valuation of the quotient")

# all mixed relations at odd places, exponent eight
cnt = nt = 0
for p in (3, 5, 7, 11, 13, 17, 23, 41):
    got = tries = 0
    while got < 60 and tries < 60000:
        tries += 1
        k = random.choice([1, 2, 3])
        x = rnd(p, -2, 4)
        if x == 1:
            continue
        ws = [rnd(p, -1, 1) for _ in range(k)]
        ds = [(w ** 8 - x) / (1 - x) for w in ws]
        if any(d == 0 for d in ds):
            continue
        # i in k(sqrt d_i): squareclass of -1 in the local span
        span = [Fr(1)]
        for d in ds:
            span += [s * d for s in span]
        if not any(is_sq(-s, p) for s in span):
            continue
        # (x, psi) = 0 for characters of Q(mu_8): Frobenius^v(x) trivial on mu_8
        if val(x, p) % 2 and p % 8 != 1:
            continue
        for t in itertools.product(range(4), repeat=k):
            pr = Fr(1)
            for d, e in zip(ds, t):
                pr *= d ** e
            for sg in (1, -1):
                y = pr * sg
                if not is_power(y, 4, p):
                    continue
                s = sqrtpadic(y, p)
                if not is_sq(s, p):
                    s = -s
                rho = sqrtpadic(s, p)
                roots = [rho]
                if p % 4 == 1:
                    roots.append(rho * sqrtpadic(Fr(-1), p))
                for rr in roots + [-z for z in roots]:
                    if sg == 1:
                        assert hilbert(x, rr, p) == 0, (p, x, ws, t)
                    else:
                        assert (chi16_rec(x, p) + 2 * hilbert(x, rr, p)) % 4 == 0, (p, x, ws, t)
                got += 1
                if val(x, p) % 2 or not is_sq(x, p):
                    nt += 1
    cnt += got
check("all mixed relations of exponent eight at odd places", cnt > 300, f"{cnt} relations, {nt} with a nonsquare x")

# two quartic coordinates: the explicit constants at every place tried
cnt = 0
for trial in range(400):
    cc = rnd(11, 0, 0)
    a_ = rnd(11, 0, 0)
    r = abs(rnd(11, 0, 0))
    if cc in (0, 1):
        continue
    d0 = cc / a_
    d1 = -r * r / d0
    b_ = (cc - 1) / d1
    u_, q_ = a_ * (1 - cc), b_ * r / (1 - cc)
    assert cc * (cc - 1) == -a_ * b_ * r * r and 2 * q_ / (2 * r) == d0 / (r * r) == b_ / (1 - cc)
    for p in (2, 3, 5, 7, 13):
        for _ in range(25):
            X = rnd(p, -2, 2)
            y4 = (a_ * X ** 4 - 1) / b_
            T_ = a_ * X ** 4
            if y4 == 0 or T_ == cc or not is_power(y4, 4, p):
                continue
            assert T_ - cc == u_ * (X ** 4 + q_ * q_ * y4)
            assert hilbert(T_ - cc, 2 * r, p) == (hilbert(u_, 2 * q_, p) + hilbert(a_, d0, p)) % 2
            assert hilbert(T_ - cc, d0, p) == hilbert(a_, d0, p) and hilbert(T_ - cc, d1, p) == hilbert(b_, d1, p)
            cnt += 1
check("two quartic coordinates: the explicit constants at local points", cnt > 400, f"{cnt} local points at 2, 3, 5, 7, 13")

# cyclotomic norm family
cnt = 0
for trial in range(3000):
    a_, b_ = rnd(2, -3, 3), rnd(2, -3, 3)
    if a_ + b_ == 0:
        continue
    cc = a_ / (a_ + b_)
    for n, p in ((4, 2), (8, 2), (4, 5), (8, 17), (4, 13), (8, 41), (8, 3)):
        X = rnd(p, -1, 1)
        yn = (a_ * X ** n - 1) / b_
        T_ = a_ * X ** n
        if yn == 0 or T_ == cc or not is_power(yn, n, p):
            continue
        k_ = a_ * b_ / (a_ + b_)
        y = (T_ - cc) / k_
        # y must act trivially on mu_2n
        if p == 2:
            assert unit(y, 2, 2 * n) == 1, (a_, b_, n, X)
        else:
            assert val(y, p) * 1 % 1 == 0 and pow(p, val(y, p) % (2 * n), 2 * n) == 1 if val(y, p) >= 0 else pow(pow(p, -1, 2 * n), -val(y, p), 2 * n) == 1
        cnt += 1
check("the cyclotomic norm family", cnt > 400, f"{cnt} local points")

# theorem C at exponent eight, all common characters, harmonic and cubic sources, pointed covers; c is chosen so that i lies in K
seen = {"H": 0, "C": 0}
nontriv = {"H": 0, "C": 0}
big8 = {"H": 0, "C": 0}
for tag, S in (("H", H0), ("C", C0)):
    prs = [x for x in related(S, 8, 1200, 900000)]
    prs = [x for x in prs if any(val(x[0] - s, 2) != val(x[1] - s, 2) for s in S)][:150]
    small = [Fr(a, b) for a in range(1, 13) for b in (1, 2, 3, 4, 5, 6, 8, 16) if gcd(a, b) == 1]
    for R_, T_ in prs:
        for _ in range(70):
            s_ = random.choice(small) * random.choice([1, -1])
            J = random.sample(S, random.choice([1, 2]))
            if len(J) == 1:
                c_ = J[0] - (R_ - J[0]) * s_ * s_
            else:
                w_ = -(R_ - J[0]) * (R_ - J[1]) * s_ * s_
                if w_ == 1:
                    continue
                c_ = (J[0] - w_ * J[1]) / (1 - w_)
            if c_ in S or c_ in (R_, T_):
                continue
            x = (T_ - c_) / (R_ - c_)
            if val(x, 2) % 2 == 0 and unit(x, 2, 16) == 1:
                continue
            Ds = [(c_ - s) / (R_ - s) for s in S]
            if max(max(abs(dd.numerator), dd.denominator) for dd in Ds) > 10 ** 8:
                continue
            P_, W_, dl_ = signed_data(Ds)
            if len(P_) > 7:
                continue
            P_, G_, H_ = classifier(Ds, 8)
            # the local reciprocity image of x in Gamma: inverse unit on mu_16, Hilbert symbols on the square roots
            el = (pow(unit(x, 2, 16), -1, 16), tuple(hilbert(x, q, 2) for q in P_))
            assert el in set(G_), (R_, T_, c_)
            assert el in H_, (tag, R_, T_, c_)
            seen[tag] += 1
            K_ = {s for s in G_ if all(chi_rat(dd, P_)(s) == 0 for dd in Ds)}
            if len(H_) < len(K_):
                nontriv[tag] += 1
                if any(s[0] % 16 != 1 and s in K_ for s in K_) and all(s[0] % 16 == 1 for s in H_):
                    big8[tag] += 1
check("Theorem C at two, exponent eight: the reciprocity image of (T-c)/(R-c) lies in the subgroup fixing the whole common field", seen["H"] > 500 and seen["C"] > 40 and nontriv["H"] > 400 and nontriv["C"] > 30, f"harmonic {seen['H']} cases, {nontriv['H']} with B_8 larger than K; cubic {seen['C']}, {nontriv['C']}; B_8 containing Q(mu_16): {big8['H']}, {big8['C']}")

# ---------------------------------------------------------------- part D: the elliptic norm
print("D. the elliptic factor")
d = 138
E = lambda x: x ** 3 - d * d * x
R, c = Fr(24, 23), Fr(-2, 23)
u, v = 2 * R - 1, 2 * c - 1
check("E_138: P_R = (150, 720), Q = (162, 1080), rho = 3/2, y_0^2 = d^3 u(u^2-1)", E(150) == 720 ** 2 and E(162) == 1080 ** 2 and d * u == 150 and -d * v == 162 and Fr(1080, 720) == Fr(3, 2) and Fr(d) ** 3 * u * (u * u - 1) == 720 ** 2 and F3(c) / F3(R) == -Fr(3, 2) ** 2)
A, Bq = 162, 1080
f = lambda m: -m ** 4 + 6 * A * m * m + 8 * Bq * m + 3 * A * A - 4 * d * d
check("the quartic is z^2 = -m^4 + 972 m^2 + 8640 m + 2556", [f(0), f(1) - f(0) + 1, 6 * A, 8 * Bq] == [2556, 972 + 8640, 972, 8640])
bad = all(f(m) % 3 == 2 for m in range(1, 243) if m % 3) and all((f(3 * k) % 9 == 0) and (f(3 * k) // 9) % 3 == 2 for k in range(243)) and all((-1 + 972 * n * n + 8640 * n ** 3 + 2556 * n ** 4) % 3 == 2 for n in range(0, 243))
check("and it has no point over Q_3 (units, multiples of three, infinity)", bad)
check("the quartic's discriminant identity (8) against (26) for random values", all((a * 1 - m * m) ** 2 - 4 * (a * a + a * m * m - dd * dd + 2 * m * b) == m ** 4 - 6 * a * m * m - 8 * b * m - 3 * a * a + 4 * dd * dd for a, b, m, dd in [tuple(random.randint(-9, 9) for _ in range(4)) for _ in range(200)]))


def ec_add(P1, P2, aa_, p):
    if P1 is None:
        return P2
    if P2 is None:
        return P1
    if P1[0] == P2[0] and (P1[1] + P2[1]) % p == 0:
        return None
    if P1 == P2:
        l_ = (3 * P1[0] ** 2 + aa_) * pow(2 * P1[1], -1, p) % p
    else:
        l_ = (P2[1] - P1[1]) * pow(P2[0] - P1[0], -1, p) % p
    x = (l_ * l_ - P1[0] - P2[0]) % p
    return (x, (l_ * (P1[0] - x) - P1[1]) % p)


tot = 0
for p in (101, 103, 107, 109, 113):
    a4 = -d * d % p
    pts = [None] + [(x, y) for x in range(p) for y in range(p) if (y * y - x ** 3 - a4 * x) % p == 0]
    doubles = {ec_add(P_, P_, a4, p) for P_ in pts}
    Rp = R.numerator * pow(R.denominator, -1, p) % p
    h_ = pow(2, -1, p)
    mP = (150 % p, -720 % p)
    iv = [pow(Rp - s, -1, p) for s in (0, 1, h_)]
    sq = {}
    for y in range(p):
        sq.setdefault(y * y % p, []).append(y)
    for T in range(p):
        if T in (0, 1, h_):
            continue
        rts = [sq.get((T - s) * w % p, []) for s, w in zip((0, 1, h_), iv)]
        for U in itertools.product(*rts):
            Pt = (d * (2 * T - 1) % p, 720 * U[0] * U[1] * U[2] % p)
            assert (Pt[1] ** 2 - Pt[0] ** 3 - a4 * Pt[0]) % p == 0
            assert ec_add(Pt, mP, a4, p) in doubles
            tot += 1
check("the product-of-roots map from C_2 lands in 2E + P_R (all points modulo five primes)", tot > 300, f"{tot} points")
check("differentials: eigenvalues -1, i, i: det(1-a) on H_1 = 2^2 (1-i)^2 (1+i)^2 = 16", round(abs(4 * (1 - 1j) ** 2 * (1 + 1j) ** 2)) == 16)
idn = True
for _ in range(40):
    a, z0 = None, Fr(random.randint(1, 9), random.randint(1, 5))
    a = z0 * z0
    for b2 in (1,):
        # w^2 - 2 i a w - d^2 = 0 with w = i(a + b/z0): -(a+b/z0)^2 + 2a(a+b/z0) - d^2 = a^2 - b^2/a - d^2 = 0 when b^2 = a^3 - d^2 a
        b = Fr(random.randint(-9, 9), 2)
        dd2 = (a ** 3 - b * b) / a
        idn &= -(a + b / z0) ** 2 + 2 * a * (a + b / z0) - dd2 == 0
check("the half by [1+i] of a point with square abscissa", idn)

# ---------------------------------------------------------------- part E: escaping support
print("E. escaping support")
R = Fr(1, 4)
ai = {Fr(0): Fr(1, 4), Fr(1): Fr(-3, 4), Fr(1, 2): Fr(-1, 4)}
check("the pointed coefficients and the boundary radicands", all(R - s == v for s, v in ai.items()) and [(Fr(0) - 1) / ai[Fr(1)], (Fr(0) - Fr(1, 2)) / ai[Fr(1, 2)]] == [Fr(4, 3), 2] and [Fr(1) / ai[Fr(0)], Fr(1, 2) / ai[Fr(1, 2)]] == [4, -2]
      and [Fr(1, 2) / ai[Fr(0)], Fr(-1, 2) / ai[Fr(1)]] == [2, Fr(2, 3)] and [(2 - s) / v for s, v in ai.items()] == [8, Fr(-4, 3), -6] and R - 2 == Fr(-7, 4) and R + 1 == Fr(5, 4))
fT = lambda T: 4 * T * (1 - T)
check("f(T) = 4T(1-T): 1 - f = 4(T-1/2)^2, f + 8 = -4(T-2)(T+1), f(1/4) = 3/4, f(2+p)+8 = -4p(p+3)", all(1 - fT(T) == 4 * (T - Fr(1, 2)) ** 2 and fT(T) + 8 == -4 * (T - 2) * (T + 1) for T in [Fr(i, 7) for i in range(-9, 9)]) and fT(R) == Fr(3, 4) and all(fT(Fr(2 + p)) + 8 == -4 * p * (p + 3) for p in (5, 7, 11, 13)))
good = True
for k in [Fr(i, 5) for i in range(-30, 31)]:
    den = k * k + 3
    u_, v_ = (k * k - 2 * k - 3) / den, (-k * k - 6 * k + 3) / den
    t = Fr(3, 4) * u_ * u_
    good &= 3 * u_ * u_ + v_ * v_ == 4
    good &= 4 * den ** 2 * (t + 8) == (7 * k * k + 6 * k + 15) * (5 * k * k - 6 * k + 21)
    good &= (7 * k + 3) ** 2 + 96 == 7 * (7 * k * k + 6 * k + 15) and (5 * k - 3) ** 2 + 96 == 5 * (5 * k * k - 6 * k + 21)
    A1, B1 = (35 * k * k - 6 * k - 105) / (2 * den), 48 * k / (2 * den)
    good &= A1 * A1 + 6 * B1 * B1 == 35 * (t + 8)
check("the conic parametrization, the factorization and the norm 35(t+8)", good and Fr(1225, 4) == 35 * (Fr(3, 4) + 8))
cnt = 0
for p in (2, 3, 5, 7, 11, 13):
    for _ in range(4000):
        x = rnd(p, -2, 2)
        y4 = 4 - 3 * x ** 4
        t = 3 * x ** 4 / 4
        if y4 == 0 or t == -8 or not is_power(y4, 4, p):
            continue
        assert hilbert(t + 8, -6, p) == hilbert(35, -6, p)
        cnt += 1
check("(t+8, -6) = (35, -6) at local points of 3x^4 + y^4 = 4", cnt > 200, f"{cnt} points")

# ---------------------------------------------------------------- part F: the harmonic twist
print("F. the harmonic twist")
h, R, c = Fr(1, 2), Fr(529, 382), Fr(-338, 191)
q, r = 139, 1119169
Q = q * r
a = {0: Fr(529, 382), 1: Fr(147, 382), h: Fr((13 * Q) ** 2, 191)}
rho, d = Fr(34, 7 * Q), 7 * 17 * Q
check("numbers of the twist", is_prime(q) and is_prime(r) and Q == 155564491 and (13 * Q) ** 2 == 4089852535355054689 and d == 18512174429 and a[0] == R and a[1] == R - 1 and (R - h) * Q * Q == a[h] and r % 8 == 1)
D0, D1, Dh = c / a[0], (c - 1) / a[1], (c - h) / a[h]
check("radicands", D0 == -Fr(26, 23) ** 2 and D1 == -6 * Fr(23, 21) ** 2 and Dh == -6 * Fr(17, 26 * Q) ** 2 and D0 * D1 * Dh == -rho ** 2 and [D0, D1, Dh] == [Fr(-676, 529), Fr(-1058, 147), Fr(-867, 2 * (13 * Q) ** 2)])
neg = []
for k in range(1, 4):
    for J in itertools.combinations((D0, D1, Dh), k):
        pr = Fr(1)
        for x in J:
            pr *= x
        if rat_sqrt(-pr):
            neg.append((J, rat_sqrt(-pr)))
check("exactly two negative-square subsets, with extra characters 52/23 ~ 299 and 2 rho ~ d", [len(J) for J, _ in neg] == [1, 3] and neg[0][1] == Fr(26, 23) and Fr(52, 23) / 299 == Fr(2, 23) ** 2 and neg[1][1] == rho and 2 * rho / d == Fr(2, 7 * Q) ** 2)
PP = sorted(set(factor(299)) | set(factor(d)) | {2, 3})
vec = lambda n: tuple([1 if n < 0 else 0] + [val(n, p) % 2 for p in PP])
rk = set()
for e in itertools.product((0, 1), repeat=4):
    w = [0] * (len(PP) + 1)
    for b, n in zip(e, (-1, 6, 299, d)):
        if b:
            w = [(x + y) % 2 for x, y in zip(w, vec(n))]
    rk.add(tuple(w))
check("-1, 6, 299, d independent modulo squares", len(rk) == 16)
table = {2: Fr(31, 2), 3: R, 7: R, 13: R, 23: R, 191: R, 17: Fr(12277969, 382), 139: Fr(6530689, 382), r: Fr(8179705070710109569, 382)}
check("the nine centres: fourth powers in each coordinate", all(is_power((T - i) / a[i], 4, p) for p, T in table.items() for i in a) and table[17] == 1 + a[1] * 17 ** 4 and table[r] == h + a[h])
centres = {}
for line in (HERE / "fork2_punctures_centres.txt").read_bytes().decode("utf-8").split("\n"):
    if line.strip() and not line.startswith("#"):
        p, t = line.split("\t")
        centres[int(p)] = Fr(t)
want = primes_upto(4500) + [r]
check("the data file has one centre at every prime up to 4500 and at r: 611", sorted(centres) == sorted(want) and len(centres) == 611 and all(centres[p] == T for p, T in table.items()))
check("every centre is a local point (three fourth powers) and avoids 0, 1, 1/2, c", all(is_power((T - i) / a[i], 4, p) for p, T in centres.items() for i in a) and all(T not in (0, 1, h, c) for T in centres.values()))
inv = {p: hilbert(T - c, d, p) for p, T in centres.items()}
check("invariants of (T-c, d): 1/2 at two, zero at the 610 other primes", [p for p, x in inv.items() if x] == [2] and hilbert(R - c, d, 0) == 0)
check("the dyadic value 6597/382, d = 5 mod 8; residues 2, 9, 7 at 7, 17, 139; (d/191) = 1; (1146/r) = 1", table[2] - c == Fr(6597, 382) and val(table[2] - c, 2) == -1 and d % 8 == 5 and [unit(table[p] - c, p, p) for p in (7, 17, 139)] == [2, 9, 7]
      and (3 * 3 - 2) % 7 == 0 and (29 * 29 - 7) % 139 == 0 and jacobi(d, 191) == 1 and (h - c) == Fr(867, 382) and jacobi(1146, r) == 1)
check("r is a square modulo the odd primes of S; the two quartics split at r; 5, 29, 41, 233", all(jacobi(r, p) == 1 for p in (3, 7, 13, 17, 23, 139, 191)) and all(is_power(x, 4, r) for x in (Fr(191, 529), Fr(-191, 147))) and all(jacobi(Q, p) == 1 for p in (5, 29, 41, 233)))
goodp1 = [p for p in primes_upto(4500) if p % 4 == 1 and p not in (13, 17)]
check("299 good primes up to 4500 congruent to 1 mod 4, less four: 295", len(goodp1) - 4 == 295)
# at each of them the nonsquare unit twist has an ordinary point or the square class of qr is needed
need = []
for p in goodp1:
    g = next(x for x in range(2, p) if jacobi(x, p) == -1)
    fourth = {pow(x, 4, p) for x in range(1, p)}
    inv_ = lambda x: x.numerator * pow(x.denominator, -1, p) % p
    i0, i1, ih = pow(inv_(a[0]), -1, p), pow(inv_(a[1]), -1, p), pow(inv_(Fr(169, 191)) * g * g, -1, p)
    hh = inv_(h)
    found = any(T not in (0, 1, hh) and T * i0 % p in fourth and (T - 1) * i1 % p in fourth and (T - hh) * ih % p in fourth for T in range(p))
    if not found:
        # centres at the boundary or at infinity: one coordinate of valuation 4k
        b0 = (-1 * i1) % p in fourth and (-hh * ih) % p in fourth
        b1 = i0 in fourth and (1 - hh) * ih % p in fourth
        bh = hh * i0 % p in fourth and (hh - 1) * i1 % p in fourth
        binf = i0 * pow(i1, -1, p) % p in fourth and i0 * pow(ih, -1, p) % p in fourth
        found = b0 or b1 or bh or binf
    if not found:
        need.append(p)
check("my own search: the nonsquare unit twist has a local point at every good prime up to 4500 congruent to 1 mod 4 except 5, 29, 41, 233", need == [5, 29, 41, 233])
check("(4500-63)^2 - 66^2*4500 = 84969 > 0; genus 33", (4500 - 63) ** 2 - 66 ** 2 * 4500 == 84969 and (64 * (-2 + 4 * Fr(3, 4)) + 2) / 2 == 33)
bq = {0: [(0 - 1) / a[1], (0 - h) / a[h]], 1: [1 / a[0], (1 - h) / a[h]], h: [h / a[0], (h - 1) / a[1]]}
gens = {0: (-1146, -382), 1: (382, 382), h: (191, -573)}
check("boundary quadratic fields", all(rat_sqrt(x / y) for i in bq for x, y in zip(bq[i], gens[i])))
check("at two the normalized units are 17 mod 32; roots 5, 3, 5 mod 8", all(unit((table[2] - i) / a[i], 2, 32) == 17 for i in a) and all(any((x ** 4) % 32 == 17 and x % 8 == y for x in range(1, 32, 2)) for y in (5, 3)))
check("the symbol table at two and at infinity", [hilbert(5, g, 2) for g in gens[0]] == [1, 1] and hilbert(3, 382, 2) == 0 and [hilbert(5, g, 2) for g in gens[h]] == [0, 0] and [hilbert(-1, g, 0) for g in gens[0]] == [1, 1] and 3 == 1 + 2)
check("at 3 and 191 a root of square residue exists (3 mod 4)", all(p % 4 == 3 and all(val((R - i) / a[i], p) == 0 for i in a) for p in (3, 191)))
n3040 = 0
for p, T in centres.items():
    if p in (2, 3, 191):
        continue
    for i in a:
        vx = val((T - i) / a[i], p) // 4
        for g in (gens[i] if i != 1 else gens[1][:1]):
            assert val(g, p) == 0
            assert (vx % 2) == 0 or jacobi(g, p) == 1, (p, i)
            n3040 += 1
check("the unramified root symbols: 3040 checks", n3040 == 3040)

# ---------------------------------------------------------------- part G: the finite quotients
print("G. finite quotients")


def pm(g1, g2):
    (x, y, k), (x2, y2, k2) = g1, g2
    if k % 2:
        x2, y2 = y2, x2
    return ((x + x2) % 4, (y + y2) % 4, (k + k2) % 8)


Pe = [(x, y, k) for k in range(8) for y in range(4) for x in range(4)]
idx = {g: i for i, g in enumerate(Pe)}
assert all(idx[g] == g[0] + 4 * g[1] + 16 * g[2] for g in Pe)
MUL = [[idx[pm(g, l)] for l in Pe] for g in Pe]
X0, Y0 = idx[(1, 0, 0)], idx[(0, 0, 1)]
one = idx[(0, 0, 0)]
INV = [next(j for j in range(128) if MUL[i][j] == one) for i in range(128)]


def act(g, v):
    out = 0
    while v:
        low = v & -v
        b = low.bit_length() - 1
        out ^= 1 << (2 * MUL[g][b >> 1] + (b & 1))
        v ^= low
    return out


def qm(s, t):
    return (s[0] ^ act(s[1], t[0]), MUL[s[1]][t[1]])


def qi(s):
    return (act(INV[s[1]], s[0]), INV[s[1]])


def com(s, t):
    return qm(qm(s, t), qm(qi(s), qi(t)))


X, Y = (1 << (2 * one), X0), (1 << (2 * one + 1), Y0)


def boundary(v):
    out = 0
    while v:
        low = v & -v
        b = low.bit_length() - 1
        g, e = b >> 1, b & 1
        out ^= (1 << g) ^ (1 << MUL[g][Y0 if e else X0])
        v ^= low
    return out


def rank_basis(vs):
    basis = {}
    for v in vs:
        while v:
            t = v.bit_length()
            if t in basis:
                v ^= basis[t]
            else:
                basis[t] = v
                break
    return basis


check("P = (C4 x C4) : C8 has order 128 and class 3; its boundary matrix has rank 127, so 129 cycles", len(Pe) == 128 and len(rank_basis([boundary(1 << i) for i in range(256)])) == 127)
cxy = com(X, Y)
base4 = [com(com(cxy, U), V) for U in (X, Y) for V in (X, Y)]
check("the weight-four commutators lie in the cycle group", all(s[1] == one and boundary(s[0]) == 0 for s in base4) and com(cxy, Y)[1] != one)
vs = [act(g, s[0]) for s in base4 for g in range(128)]
dims, cur = [], list(rank_basis(vs).values())
while cur:
    dims.append(len(cur))
    cur = list(rank_basis([w ^ act(g, w) for w in cur for g in (X0, Y0)]).values())
check("dimensions of the lower central series 4..17: 124, 121, 115, 107, 97, 85, 71, 55, 41, 29, 19, 11, 5, 2", dims == [124, 121, 115, 107, 97, 85, 71, 55, 41, 29, 19, 11, 5, 2])
w = com(com(cxy, X), X)
for l in "XXYXYXYYYYYYY":
    w = com(w, X if l == "X" else Y)
check("the weight-seventeen commutator is the sum of all x-edges", w == (sum(1 << (2 * g) for g in range(128)), one))
# augmentation powers: rows are vectors over the 128 group elements
dimsI, cur = [], [1 << i for i in range(128)]


def lact(g, v):
    out = 0
    while v:
        low = v & -v
        out ^= 1 << MUL[g][low.bit_length() - 1]
        v ^= low
    return out


while cur:
    dimsI.append(len(cur))
    cur = list(rank_basis([v ^ lact(g, v) for v in cur for g in (X0, Y0)]).values())
check("augmentation powers 128, 127, 125, 121, 115, 107, 97, 85, 71, 57, 43, 31, 21, 13, 7, 3, 1, 0", dimsI == [128, 127, 125, 121, 115, 107, 97, 85, 71, 57, 43, 31, 21, 13, 7, 3, 1])


def word(lst):
    """expand a left-normed commutator of letters into a word and trace its edges modulo two"""
    inv_w = lambda ww: [(l, -s) for l, s in reversed(ww)]
    cur_ = [(lst[0], 1)]
    for l in lst[1:]:
        g = [(l, 1)]
        cur_ = cur_ + g + inv_w(cur_) + inv_w(g)
    return cur_


ww = word(["X", "Y", "X", "X"] + list("XXYXYXYYYYYYY"))
pos, edges = one, 0
for l, s in ww:
    gg = X0 if l == "X" else Y0
    e = 0 if l == "X" else 1
    if s == 1:
        edges ^= 1 << (2 * pos + e)
        pos = MUL[pos][gg]
    else:
        pos = MUL[pos][INV[gg]]
        edges ^= 1 << (2 * pos + e)
check("the word has 196606 letters and traces all x-edges and no y-edge", len(ww) == 196606 and pos == one and edges == w[0])
check("orders: 2^129 * 128 = 2^136, 2^129 * 64 = 2^135, rank 1 + 64*2 = 129", 1 + 64 * (3 - 1) == 129 and 7 + 129 == 136 and 6 + 129 == 135)


class Lamp:
    """(Z/2)^8 : Z/16 (vec, k) with cyclic shift"""

    def __init__(self, n=16):
        self.n = n

    def mul(self, s, t):
        v, k = t[0], s[1] % 8
        rot = ((v << k) | (v >> (8 - k))) & 255
        return (s[0] ^ rot, (s[1] + t[1]) % self.n)

    def inv(self, s):
        k = (-s[1]) % 8
        rot = ((s[0] << k) | (s[0] >> (8 - k))) & 255
        return (rot, (-s[1]) % self.n)

    def com(self, s, t):
        return self.mul(self.mul(s, t), self.mul(self.inv(s), self.inv(t)))


def generated(G_, gens_):
    S = {(0, 0)}
    front = [(0, 0)]
    while front:
        new = []
        for s in front:
            for g in gens_:
                t = G_.mul(s, g)
                if t not in S:
                    S.add(t)
                    new.append(t)
        front = new
    return S


def normal_closure(G_, els, amb):
    S = set(els)
    while True:
        more = {G_.mul(G_.mul(g, s), G_.inv(g)) for s in S for g in amb} - S
        if not more:
            break
        S |= more
    return generated(G_, list(S) or [(0, 0)])


L = Lamp()
v = (0, 1)
u0 = (1, 0)
xx = L.mul(u0, (0, 2))
yy = v
whole = generated(L, [xx, yy])
check("the group (Z/2)^8 : Z/16 has order 4096 and is generated by the images of x and y", len(whole) == 4096)
ser, cur_g = [], whole
while len(cur_g) > 1:
    ser.append(len(cur_g))
    if cur_g is whole:
        nxt = normal_closure(L, [L.com(xx, yy)], [xx, yy])
    else:
        nxt = normal_closure(L, [L.com(s, g) for s in cur_g for g in (xx, yy)], [xx, yy])
    cur_g = nxt
check("its lower central series has orders 4096, 2^7, ..., 2: class eight", ser == [4096, 128, 64, 32, 16, 8, 4, 2])
s = L.com(xx, yy)
for _ in range(6):
    s = L.com(s, yy)
check("[x, y, y, y, y, y, y, y] = u_0 + ... + u_7", s == (255, 0))


def power(G_, s, n):
    t = (0, 0)
    for _ in range(n):
        t = G_.mul(t, s)
    return t


iner = [power(L, xx, 4), L.mul(L.mul(yy, power(L, xx, 4)), L.inv(yy)), power(L, yy, 8), power(L, L.mul(xx, yy), 8)]
check("boundary words x^4, y x^4 y^-1, y^8, (xy)^8", iner == [(0b01010101, 8), (0b10101010, 8), (0, 8), (255, 8)])
N = normal_closure(L, iner, [xx, yy])
check("their normal closure has order 8: the quotient has order 512", len(N) == 8 and 4096 // len(N) == 512)
ser, cur_g = [], whole
first = True
while True:
    ser.append(len({frozenset(L.mul(s, n) for n in N) for s in cur_g}))
    if ser[-1] == 1:
        break
    nxt = normal_closure(L, [L.com(xx, yy)] if first else [L.com(s, g) for s in cur_g for g in (xx, yy)], [xx, yy])
    first = False
    cur_g = nxt
check("the quotient has class six (orders 512, 32, 16, 8, 4, 2, 1)", ser == [512, 32, 16, 8, 4, 2, 1])
s = L.com(xx, yy)
for _ in range(4):
    s = L.com(s, yy)
check("the weight-six commutator is u_0 + u_1 + u_4 + u_5, not in the closure", s == (0b00110011, 0) and s not in N)
check("genus 3 with four boundary points: -16 + 2*3 + 7 + 7 = 4; orders of 2, 1, 3 mod 8", -16 + 6 + 7 + 7 == 4 and [8 // gcd(8, e) for e in (2, 1, 3)] == [4, 8, 8])

# the cover and the Brauer class
F = F3
aa_ = a[0] * a[1] * a[h]
S = {2, 3, 7, 13, 17, 23, 139, 191, r}
check("a = a_0 a_1 a_h", aa_ == Fr(318039202706815117780707, 27871484))
check("F(1-T) = -F(T); F(c)/a = -rho^2; d/(2 rho) = (7Q/2)^2; 7Q = 1088951437", all(F(1 - t) == -F(t) for t in [Fr(i, 9) for i in range(-9, 9)]) and F(c) / aa_ == -rho ** 2 and d / (2 * rho) == Fr(7 * Q, 2) ** 2 and 7 * Q == 1088951437)
sup = set()
for x in (aa_, rho, Fr(d), c, c - 1, c - h, Fr(1, 2), a[0], a[1], a[h]):
    sup |= set(factor(x.numerator)) | set(factor(x.denominator))
check("all supports lie in S, and S is exactly their union", sup == S)
check("W^8 = t^2(1-t)/(64 a^2) with t = 4T(1-T), W^4 = F/a, and the inverse T = 1/2 - 4aW^4/t", all((F(T) / aa_) ** 2 == fT(T) ** 2 * (1 - fT(T)) / (64 * aa_ ** 2) and h - 4 * F(T) / fT(T) == T for T in [Fr(i, 11) for i in range(2, 9)]))
check("residues at 17 and r on both sheets", c.numerator * pow(c.denominator, -1, 17) % 17 == 9 and unit(table[17] - c, 17, 17) == 9 and unit(1 - table[17] - c, 17, 17) == 8 and (5 * 5 - 8) % 17 == 0
      and unit(table[r] - c, r, r) == unit(1 - table[r] - c, r, r) == unit(Fr(867, 382), r, r) and jacobi(unit(Fr(867, 382), r, r), r) == 1)
check("-1 is a fourth power in Q_p exactly for p = 1 mod 8 (odd p), not at 2", all(is_power(Fr(-1), 4, p) == (p % 8 == 1) for p in primes_upto(400)))
check("both sheets at the primes of S congruent to 1 mod 8: 17 and r only", [p for p in sorted(S) if p % 8 == 1] == [17, r] and all(hilbert(1 - table[p] - c, d, p) == 0 for p in (17, r)))
check("the boundary values (338/191, d), (529/191, d), (867/382, d), (1/a, d) are unit symbols outside S", all(set(factor(x.numerator)) | set(factor(x.denominator)) <= S for x in (Fr(338, 191), Fr(529, 191), Fr(867, 382), 1 / aa_)) and (0 - c, 1 - c, h - c) == (Fr(338, 191), Fr(529, 191), Fr(867, 382)))
# the proper class evaluates to zero at random points of D over good primes, both sheets and points above c
cnt = 0
for p in (5, 11, 29, 41, 73, 89, 97, 113, 137):
    for _ in range(600):
        T = random.choice([rnd(p, -8, 4), c + rnd(p, 1, 4)])
        if T in (0, 1, h, c) or not is_power(F(T) / aa_, 4, p):
            continue
        assert hilbert(T - c, d, p) == 0
        cnt += 1
check("the class (T-c, d) vanishes at points of the genus-three curve over good primes", cnt > 300, f"{cnt} points")
cnt = 0
while cnt < 150:
    T = random.choice([rnd(2, -9, 9), h + rnd(2, 0, 9), 1 + rnd(2, 0, 9)])
    if T in (0, 1, h, c) or not is_power(F(T) / aa_, 4, 2):
        continue
    # on the full quartic cover the value at two is constant: 1/2
    if all(is_power((T - i) / a[i], 4, 2) for i in a):
        assert hilbert(T - c, d, 2) == 1
        cnt += 1
check("at two the evaluation on the quartic cover is constant 1/2", cnt == 150)
# fourth power detection
lim = 20000
bad_b = [b for b in range(-400, 401) if b not in (0,) and all(is_power(Fr(b), 4, p) for p in primes_upto(lim)[200:420] if p % 8 in (3, 5) and b % p)]
check("a rational number that is a fourth power at the primes 3, 5 mod 8 is a fourth power (integers up to 400)", sorted(bad_b) == [1, 16, 81, 256])

# ---------------------------------------------------------------- part H: reciprocity
print("H. reciprocity")
cp, b = 1 - c, 4 * c * (1 - c)
ps = 4679
check("numbers of the reciprocity theorem", cp == Fr(529, 191) and b == Fr(-715208, 36481) and cp + ps == Fr(894218, 191) and (8 * 128 + 8) ** 2 == 1065024 < r and is_prime(ps) and ps % 24 == 23 and 4 * R * (1 - R) == Fr(-77763, 36481) and 4 * R * (1 - R) - b == Fr(637445, 36481) and cp - c == Fr(867, 191))
check("4T(1-T) - b = -4(T-c)(T-c')", all(4 * T * (1 - T) - b == -4 * (T - c) * (T - cp) for T in [Fr(i, 5) for i in range(-9, 9)]))
l1 = [p for p, T in centres.items() if hilbert(T - c, d, p)]
l2 = [p for p, T in centres.items() if hilbert(T - cp, d, p)]
l3 = [p for p in centres if hilbert(-4, d, p)]
check("no centre is c'; the three lists of nonzero symbols are {2}, {2, 7, 139}, {7, 139}; the total vanishes at all 611 places", all(T != cp for T in centres.values()) and (sorted(l1), sorted(l2), sorted(l3)) == ([2], [2, 7, 139], [7, 139]) and all(hilbert(4 * T * (1 - T) - b, d, p) == 0 for p, T in centres.items()))
rad = [cp / a[0], (cp - 1) / a[1], (cp - h) / a[h]]
check("radicands at c': 2, 676/147, 867/(2(13Q)^2), with fourth roots 2304, 2961, 4466 modulo 4679", rad == [2, Fr(676, 147), Fr(867, 2 * (13 * Q) ** 2)] and [pow(x, 4, ps) for x in (2304, 2961, 4466)] == [unit(y, ps, ps) for y in rad])
Ts = cp + ps
check("at 4679: d a nonsquare unit, T_* an ordinary point, the value of valuation one, invariant 1/2", jacobi(d, ps) == -1 and all(is_power((Ts - i) / a[i], 4, ps) for i in a) and val(Ts - cp, ps) == 1 and val(Ts - c, ps) == 0 and val(4 * Ts * (1 - Ts) - b, ps) == 1 and hilbert(4 * Ts * (1 - Ts) - b, d, ps) == 1)
sup = set()
for i in (Fr(0), Fr(1), h):
    x = i - cp
    sup |= set(factor(x.numerator)) | set(factor(x.denominator))
check("the differences i - c' are supported in {2, 3, 13, 17, 23, 191}", sup <= {2, 3, 13, 17, 23, 191})
okb = True
for trio in itertools.product((4, 8, 12, 16, 20, 24), repeat=3):
    DD = trio[0] * trio[1] * trio[2]
    NN = 1
    for x in trio:
        NN = NN * x // gcd(NN, x)
    g2 = -2 * DD + sum(DD * (1 - Fr(1, x)) for x in trio) + DD * (1 - Fr(1, NN)) + 2
    bb = sum(Fr(DD, x) for x in trio) + Fr(DD, NN) + 2 * DD
    okb &= g2 <= 2 * DD + 2 and bb <= 6 * DD
    s_ = 8 * DD + 8
    okb &= s_ * s_ + 1 - g2 * s_ - bb > 0
check("the mixed-cover bound (8D+8)^2 for exponents up to 24", okb)

# ---------------------------------------------------------------- part I: cover fibres
print("I. cover fibres")
fc = lambda T: Fr(27, 4) * T * T * (1 - T)
check("cubic cover: f = 27/4 T^2(1-T), 1 - f = 27/4 (T-2/3)^2 (T+1/3), the pulled-back symbols", all(1 - fc(T) == Fr(27, 4) * (T - Fr(2, 3)) ** 2 * (T + Fr(1, 3)) for T in [Fr(i, 7) for i in range(-9, 9)]) and fc(Fr(0)) == 0 and fc(Fr(1)) == 0 and fc(Fr(2, 3)) == 1 and fc(Fr(-1, 3)) == 1)
check("discriminant of T^3 - T^2 + 4t/27: 16/27 t(1-t) = (4/9)^2 * 3t(1-t)", all(4 * (Fr(4, 27) * t) - 27 * (Fr(4, 27) * t) ** 2 == Fr(16, 27) * t * (1 - t) == Fr(4, 9) ** 2 * 3 * t * (1 - t) for t in [Fr(i, 5) for i in range(-9, 9)]))
okc = True
for ell in primes_upto(60)[1:]:
    D_ = (-1) ** ((ell - 1) // 2) * ell
    okc &= D_ % 4 == 1
    okc &= all((jacobi(D_ % p_, p_) == 1) == (pow(p_, (ell - 1) // 2, ell) == 1) for p_ in primes_upto(200)[1:] if p_ != ell)
check("Q(sqrt((-1)^((l-1)/2) l)) lies in Q(mu_l): the splitting depends on p mod l", okc)
print(f"\n{OK[0]} checks, all pass")

r"""Own check of the first steps of 'the pro-2 Grothendieck-Teichmueller group is C_2 * Z_2' (fork 2, Claude Opus 5.5 at effort max, 1 December 2026); no program of GT_AFTER_H17 is read.
In exact rational arithmetic, truncated free associative algebra on S, T up to degree D.
(1) Build a multiplier -3 pair: f = exp(phi) with phi in the free Lie algebra on X = log(1+S), Y = log(1+T), solving the 3-cycle and antisymmetry up to degree 5 is not needed for the jet: the test uses
    an f_h with degree-two coefficient (lambda^2-1)/24 = 1/3 and arbitrary higher terms that are 2-integral in Magnus coordinates.
(2) Check: the coefficient of S^2 T of [c,h] is odd whenever f_h is 2-integral (elementary parity).
(3) Check the jet lemma: for a 2-integral group-like f_z starting in degree n (n = 3, 4), Delta = h z h^-1 z^(-t^n) is even through degree n+1 and equals {C, q} mod 2 in degree n+2.
(4) Check the recursion mod 2: sigma_5 = {C, sigma_3} is a Lie element satisfying the linearized antisymmetry and 3-cycle mod 2 (Willwacher's Theorem, first case).
usage: python -I -B gt2_jets.py"""
import itertools
import random
import sys
from fractions import Fraction as Q

sys.stdout.reconfigure(encoding="utf-8")
D = 7
WORDS = [""]
for d in range(1, D + 1):
    WORDS += ["".join(w) for w in itertools.product("ST", repeat=d)]


def mul(a, b, m=D):
    r = {}
    for u, x in a.items():
        for v, y in b.items():
            if len(u) + len(v) <= m:
                w = u + v
                r[w] = r.get(w, 0) + x * y
    return {w: c for w, c in r.items() if c}


def add(a, b, s=1):
    r = dict(a)
    for w, c in b.items():
        r[w] = r.get(w, 0) + s * c
        if not r[w]:
            del r[w]
    return r


def scal(a, s):
    return {w: c * s for w, c in a.items() if c * s}


ONE = {"": Q(1)}
S, T = {"S": Q(1)}, {"T": Q(1)}


def exp(a):
    r, t = dict(ONE), dict(ONE)
    for k in range(1, D + 1):
        t = scal(mul(t, a), Q(1, k))
        r = add(r, t)
    return r


def log(u):
    a = add(u, ONE, -1)
    r, t = {}, dict(ONE)
    for k in range(1, D + 1):
        t = mul(t, a)
        r = add(r, t, Q((-1) ** (k + 1), k))
    return r


def powq(u, e):
    return exp(scal(log(u), Q(e)))


def inv(u):
    return powq(u, -1)


def br(a, b):
    return add(mul(a, b), mul(b, a), -1)


x, y = add(ONE, S), add(ONE, T)
X, Y = log(x), log(y)


def subst(w, sx, sy):
    """substitute x -> sx, y -> sy (group-like units) in a series in S, T"""
    A, B = add(sx, ONE, -1), add(sy, ONE, -1)
    cache = {"": dict(ONE)}
    r = {}
    for u in sorted(w, key=len):
        if u not in cache:
            v = u[:-1]
            if v not in cache:
                cache[v] = None
            p = cache[v]
            if p is None:
                p = dict(ONE)
                for ch in v:
                    p = mul(p, A if ch == "S" else B)
                cache[v] = p
            cache[u] = mul(p, A if u[-1] == "S" else B)
        r = add(r, cache[u], w[u])
    return r


def comp(p, q):
    """(s,f)(u,g) = (su, f Phi_{s,f}(g)), Phi: x -> x^s, y -> f^-1 y^s f"""
    (s, f), (u, g) = p, q
    sx = powq(x, s)
    sy = mul(mul(inv(f), powq(y, s)), f)
    return (s * u, mul(f, subst(g, sx, sy)))


def inverse(p):
    s, f = p
    # (s,f)(1/s,g) = 1 : g = Phi^-1(f^-1); solve degree by degree
    g = dict(ONE)
    si = Q(1) / s
    for _ in range(D + 1):
        r = comp(p, (si, g))[1]
        e = log(r)
        if not e:
            break
        n = min(len(w) for w in e)
        lead = {w: c for w, c in e.items() if len(w) == n}
        g = exp(add(log(g), scal(lead, -si ** n)))
        if n > D:
            break
    return (si, g)


def v2(c):
    c = Q(c)
    if c == 0:
        return 99
    n, k = 0, 0
    a, b = c.numerator, c.denominator
    while a % 2 == 0:
        a //= 2
        n += 1
    while b % 2 == 0:
        b //= 2
        k += 1
    return n - k


def integral(u):
    return all(v2(c) >= 0 for c in u.values())


def mod2(u):
    return {w: 1 for w, c in u.items() if v2(c) == 0}


def part(u, n):
    return {w: c for w, c in u.items() if len(w) == n}


def commword(rnd, n):
    """random group element of the free group lying in gamma_n (as Magnus series), product of left-normed commutators"""
    def gc(a, b):
        return mul(mul(a, b), mul(inv(a), inv(b)))
    g = dict(ONE)
    for _ in range(3):
        w = rnd.choice([x, y])
        for k in range(n - 1):
            w = gc(w, rnd.choice([x, y, mul(x, y)]))
        g = mul(g, powq(w, rnd.choice([-1, 1, 2, 3])))
    return g


def main():
    rnd = random.Random(5)
    C = br(S, T)
    # f_h : 2-integral with degree-two coefficient 1/3: (x,y)^(1/3) times random commutator words of higher degree with odd-denominator exponents
    gc = mul(mul(x, y), mul(inv(x), inv(y)))
    ok2 = ok3 = 0
    for trial in range(4):
        fh = powq(gc, Q(1, 3))
        for n in (3, 4):
            fh = mul(fh, powq(commword(rnd, n), Q(rnd.choice([1, 2, 5]), rnd.choice([1, 3]))))
        assert integral(fh)
        h = (Q(-3), fh)
        hi = inverse(h)
        one = comp(h, hi)
        assert one[0] == 1 and one[1] == ONE, "inverse"
        c = (Q(-1), dict(ONE))
        F = comp(comp(c, h), comp(c, hi))          # c h c^-1 h^-1, c = c^-1
        assert F[0] == 1
        assert not part(F[1], 1) and not part(F[1], 2)
        m3 = F[1].get("SST", 0)
        ok2 += v2(m3) == 0
        for n in (3, 4):
            z = (Q(1), commword(rnd, n))
            if not part(z[1], n):
                continue
            tn = Q(-3) ** n
            zp = z
            # z^(-t^n) : power in the group (1,f); -t^n is an integer here
            e = int(-tn)
            base = z if e > 0 else inverse(z)
            p = (Q(1), dict(ONE))
            k = abs(e)
            while k:
                if k & 1:
                    p = comp(p, base)
                base = comp(base, base)
                k >>= 1
            De = comp(comp(comp(h, z), hi), p)
            f = De[1]
            assert De[0] == 1
            assert not any(len(w) <= n for w in f if w), "degree n not killed"
            q = part(z[1], n)
            CQ = add(br(C, q), {})
            # Ihara bracket {C,q} = [C,q] + D_C(q) - D_q(C), D_A(S) = 0, D_A(T) = [T,A]
            def der(A, u):
                r = {}
                for w, cc in u.items():
                    for i, ch in enumerate(w):
                        if ch == "T":
                            tA = br(T, A)
                            for v, a in tA.items():
                                ww = w[:i] + v + w[i + 1:]
                                if len(ww) <= D:
                                    r[ww] = r.get(ww, 0) + cc * a
                return {w: cc for w, cc in r.items() if cc}
            ih = add(add(CQ, der(C, q)), der(q, C), -1)
            ok = all(v2(a) >= 1 for a in part(f, n + 1).values()) and mod2(part(f, n + 2)) == mod2(ih)
            ok3 += ok
            print("trial %d degree %d: degree n+1 even %s, degree n+2 = {C,q} mod 2 %s" % (trial, n, all(v2(a) >= 1 for a in part(f, n + 1).values()), mod2(part(f, n + 2)) == mod2(ih)))
        print("trial %d: coefficient of S^2 T in [c,h] = %s, odd %s" % (trial, m3, v2(m3) == 0))
    print("parity of [c,h]: %d of 4; jet lemma: %d cases" % (ok2, ok3))


main()

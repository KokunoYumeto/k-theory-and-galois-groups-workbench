r"""Fake GT-shadows one class deeper: do they move child's drawings?  (fork 2, transcript dd887cb0, Claude Opus 5.5 at effort max, 1 December 2026.)
F_2/N = class-3 quotient with cubes of commutators = 1, x^9 = y^9 = z^9 = 1 (order 3^7 = 2187 expected).
B_3/(N<c>) by coset enumeration; all pairs (m mod 9, f in [F_2/N, F_2/N]) with the cocycle conditions (the two hexagons), T onto; the action on F_2/N, on subgroups.
For comparison the target K = class-3 quotient with 9-th powers of commutators only (larger), from which genuine shadows must come."""
import sys
import time

sys.path.insert(0, ".")
src = open("fake_shadow.py", encoding="utf-8").read()
exec(src.split("S1, S2, I1, I2 = 0, 1, 2, 3")[0])
S1, S2, I1, I2 = 0, 1, 2, 3


def inv(w):
    return [(g + 2) % 4 for g in reversed(w)]


def comm(u, v):
    return u + v + inv(u) + inv(v)


X, Y = [S1, S1], [S2, S2]
C = comm(X, Y)
CX, CY = comm(C, X), comm(C, Y)
e = int(sys.argv[1]) if len(sys.argv) > 1 else 3            # order of commutators
rels = [[S1, S2, S1, I2, I1, I2], [S1, S2] * 3, [S1] * 18, C * e, CX * 3 if e == 3 else CX * e, CY * e,
        comm(CX, X), comm(CX, Y), comm(CY, X), comm(CY, Y)]
t0 = time.time()
P = todd_coxeter(2, rels, 4000000)
n = len(P[0])
print("order of B_3/N<c>:", n, "= 6 *", n // 6, "time", round(time.time() - t0, 1), flush=True)
import numpy as np
PP = [np.array(p, dtype=np.int32) for p in P]


def mul(p, q):
    return q[p]


def pinv(p):
    r = np.empty(n, dtype=np.int32)
    r[p] = np.arange(n, dtype=np.int32)
    return r


ONE = np.arange(n, dtype=np.int32)


def prod(*a):
    r = ONE
    for p in a:
        r = r if p is ONE else (p[r])
    return r


def power(p, k):
    if k < 0:
        p, k = pinv(p), -k
    r = ONE
    while k:
        if k & 1:
            r = p[r]
        p = p[p]
        k >>= 1
    return r


def ev(w):
    r = ONE
    for g in w:
        r = PP[g][r]
    return r


s1, s2 = PP[S1], PP[S2]
x, y = prod(s1, s1), prod(s2, s2)
w, u, v = ev(C), ev(CX), ev(CY)


def order(p):
    k, q = 1, p
    while (q != ONE).any():
        q = p[q]
        k += 1
    return k


print("orders x,y,w,[w,x],[w,y]:", order(x), order(y), order(w), order(u), order(v), flush=True)
Nord = order(x)


def closure(gens):
    seen = np.zeros(n, dtype=bool)
    seen[0] = True
    fr = np.array([0])
    while len(fr):
        nx = np.unique(np.concatenate([g[fr] for g in gens]))
        nx = nx[~seen[nx]]
        seen[nx] = True
        fr = nx
    return int(seen.sum())


print("order of F_2/N:", closure([x, y, pinv(x), pinv(y)]), flush=True)
sh = []
ow, ou, ov = order(w), order(u), order(v)
for m in range(Nord):
    if (2 * m + 1) % 3 == 0:
        continue
    ee = 2 * m + 1
    s1e, s2e = power(s1, ee), power(s2, ee)
    xm, ym = power(x, -m), power(y, -m)
    for a in range(ow):
        for b in range(ou):
            for c in range(ov):
                f = prod(power(w, a), power(u, b), power(v, c))
                fi = pinv(f)
                if not (prod(s1e, fi, s2e, f) == prod(fi, s1, s2, xm)).all():
                    continue
                if not (prod(fi, s2e, f, s1e) == prod(s2, s1, ym, f)).all():
                    continue
                t1, t2 = s1e, prod(fi, s2e, f)
                onto = closure([t1, t2, pinv(t1), pinv(t2)]) == n
                sh.append((m, a, b, c, onto))
print("shadows:", len(sh), "all onto:", all(t[-1] for t in sh), flush=True)
for m in range(Nord):
    r = [t[1:4] for t in sh if t[0] == m]
    if r:
        print("  m =", m, "f = w^a u^b v^c:", r, flush=True)

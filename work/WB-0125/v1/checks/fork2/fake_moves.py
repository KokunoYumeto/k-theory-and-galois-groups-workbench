r"""Fake GT-shadows that move child's drawings.  (fork 2, transcript dd887cb0, Claude Opus 5.5 at effort max, 1 December 2026)
G = F_2/N, order 729: third commutators [w,x] = [w,y] =: v central of order 3, w = [x,y] of order 3, x^9 = y^9 = 1; B_3/(N<c>) of order 6*729 by coset enumeration.
1. All GT-shadows with target N (gentle version): pairs (m mod 9, f in [G,G]), both hexagons in B_3/N, T onto.
2. Lochak-Schneps conditions; the genuine ones must have the class-two part of f equal to w^(m(m+1)/6).
3. All subgroups of small index of G (as transitive permutation pairs), their conjugacy classes; the orbits of the group of all shadows and of the subset with the right class-two part."""
import itertools
import sys
import time

import numpy as np

src = open("fake_shadow.py", encoding="utf-8").read()
exec(src.split("S1, S2, I1, I2 = 0, 1, 2, 3")[0])
S1, S2 = 0, 1


def winv(w):
    return [(g + 2) % 4 for g in reversed(w)]


def comm(u, v):
    return u + v + winv(u) + winv(v)


X, Y = [S1, S1], [S2, S2]
C = comm(X, Y)
CX, CY = comm(C, X), comm(C, Y)
rels = [[S1, S2, S1, 3, 2, 3], [S1, S2] * 3, [S1] * 18, C * 3, CX + winv(CY), CX * 3, comm(CX, X), comm(CX, Y)]
P = todd_coxeter(2, rels, 2000000)
n = len(P[0])
print("order of B_3/N<c>:", n, "= 6 *", n // 6)
PP = [np.array(p, dtype=np.int32) for p in P]
ONE = np.arange(n, dtype=np.int32)


def pinv(p):
    r = np.empty(n, dtype=np.int32)
    r[p] = np.arange(n, dtype=np.int32)
    return r


def prod(*a):
    r = ONE
    for p in a:
        r = p[r]
    return r


def power(p, k):
    if k < 0:
        p, k = pinv(p), -k
    r = ONE
    for _ in range(k):
        r = p[r]
    return r


def ev(w):
    r = ONE
    for g in w:
        r = PP[g][r]
    return r


s1, s2 = PP[S1], PP[S2]
x, y = prod(s1, s1), prod(s2, s2)
w, v = ev(C), ev(CX)


def order(p):
    k, q = 1, p
    while (q != ONE).any():
        q = p[q]
        k += 1
    return k


print("orders x, y, w, v:", order(x), order(y), order(w), order(v), " u = v:", (ev(CX) == ev(CY)).all())
# elements of G = F_2/N are determined by the image of coset 0 in the regular representation of B_3/N<c>
elts = {0: ONE}
queue = [0]
gens = [x, y, pinv(x), pinv(y)]
while queue:
    i = queue.pop()
    for g in gens:
        q = g[elts[i]]
        k = int(q[0])
        if k not in elts:
            elts[k] = q
            queue.append(k)
print("order of G:", len(elts))
ids = sorted(elts)
num = {k: i for i, k in enumerate(ids)}
N = len(ids)
E = np.array([elts[k] for k in ids])                 # E[i] is the permutation of element i
# multiplication table: i*j = first i then j -> image of 0: E[j][E[i][0]]
MT = np.empty((N, N), dtype=np.int32)
start = E[:, 0]
look = np.full(n, -1, dtype=np.int32)
for i, k in enumerate(ids):
    look[k] = i
for j in range(N):
    MT[:, j] = look[E[j][start]]
INV = np.empty(N, dtype=np.int32)
ident = num[0]
for i in range(N):
    INV[i] = int(np.where(MT[i] == ident)[0][0])
ix, iy, iw, iv = [num[int(g[0])] for g in (x, y, w, v)]


def gmul(*a):
    r = ident
    for b in a:
        r = int(MT[r, b])
    return r


def gpow(a, k):
    if k < 0:
        a, k = int(INV[a]), -k
    r = ident
    for _ in range(k):
        r = int(MT[r, a])
    return r


# 1. shadows
sh = []
for m in range(9):
    if (2 * m + 1) % 3 == 0:
        continue
    e = 2 * m + 1
    s1e, s2e = power(s1, e), power(s2, e)
    xm, ym = power(x, -m), power(y, -m)
    for a in range(3):
        for b in range(3):
            f = prod(power(w, a), power(v, b))
            fi = pinv(f)
            if (prod(s1e, fi, s2e, f) == prod(fi, s1, s2, xm)).all() and (prod(fi, s2e, f, s1e) == prod(s2, s1, ym, f)).all():
                sh.append((m, a, b))
print("shadows:", len(sh))
for m in range(9):
    r = [(a, b) for (mm, a, b) in sh if mm == m]
    if r:
        print("  m =", m, " f = w^a v^b:", r)


# 3. automorphism of G attached to a shadow: x -> x^e, y -> f^-1 y^e f, as a permutation of the element numbers
def autom(m, a, b):
    e = 2 * m + 1
    f = gmul(gpow(iw, a), gpow(iv, b))
    nx = gpow(ix, e)
    ny = gmul(int(INV[f]), gpow(iy, e), f)
    img = {ident: ident}
    st = [ident]
    while st:
        g = st.pop()
        for s, t in ((ix, nx), (iy, ny)):
            h = int(MT[g, s])
            if h not in img:
                img[h] = int(MT[img[g], t])
                st.append(h)
    A = np.array([img[i] for i in range(N)])
    assert len(set(A.tolist())) == N
    return A


AUT = {t: autom(*t) for t in sh}
print("shadows acting as the identity on G:", [t for t in sh if (AUT[t] == np.arange(N)).all()])


def subgroup(gs):
    S = {ident}
    st = [ident]
    while st:
        g = st.pop()
        for s in gs:
            h = int(MT[g, s])
            if h not in S:
                S.add(h)
                st.append(h)
    return frozenset(S)


# all subgroups by generating upwards (cyclic extension), only those of order >= 27 are kept for output
t0 = time.time()
layers = {frozenset([ident])}
allsub = set(layers)
cyc = [subgroup([g]) for g in range(N)]
frontier = set(layers)
while frontier:
    new = set()
    for H in frontier:
        for g in range(N):
            if g in H:
                continue
            # minimal overgroups: g^3 in H and g normalizes H
            if gpow(g, 3) not in H:
                continue
            gi = int(INV[g])
            if any(int(MT[int(MT[gi, h]), g]) not in H for h in list(H)[:40]):
                continue
            K = set(H)
            g2 = int(MT[g, g])
            for h in H:
                K.add(int(MT[h, g]))
                K.add(int(MT[h, g2]))
            K = frozenset(K)
            if len(K) == 3 * len(H) and K not in allsub:
                allsub.add(K)
                new.add(K)
    frontier = new
    print("  subgroups so far:", len(allsub), "time", round(time.time() - t0, 1), flush=True)
    if time.time() - t0 > 900:
        break
by = {}
for H in allsub:
    by.setdefault(N // len(H), []).append(H)
print("number of subgroups by index:", {k: len(by[k]) for k in sorted(by)})


def conj_class(H):
    out = set()
    st = [H]
    out.add(H)
    while st:
        K = st.pop()
        for s in (ix, iy):
            si = int(INV[s])
            KK = frozenset(int(MT[int(MT[si, h]), s]) for h in K)
            if KK not in out:
                out.add(KK)
                st.append(KK)
    return frozenset(out)


right = [t for t in sh if t[1] == ((t[0] * (t[0] + 1)) // 6) % 3]
print("shadows with the class-two part of a genuine one:", right)
SIZES = {}
for ind in sorted(by):
    classes = {}
    seen = {}
    for H in by[ind]:
        if H not in seen:
            c = conj_class(H)
            for K in c:
                seen[K] = c
    cl = list(set(seen.values()))
    moved = []
    for c in cl:
        H = next(iter(c))
        orb_all = {seen[frozenset(int(AUT[t][h]) for h in H)] for t in sh}
        orb_right = {seen[frozenset(int(AUT[t][h]) for h in H)] for t in right}
        stab_fake = [t for t in sh if t[0] == 0 and seen[frozenset(int(AUT[t][h]) for h in H)] != c]
        SIZES.setdefault(ind, []).append((len(orb_right), len(orb_all), len(stab_fake)))
        if len(orb_all) != len(orb_right):
            moved.append((len(orb_right), len(orb_all), H))
    print("index", ind, ": classes (child's drawings)", len(cl), "; with a larger orbit under all shadows:", [(a, b) for a, b, _ in moved][:20], flush=True)
    from collections import Counter
    print("     (orbit under right shadows, under all, number of shadows with m = 0 that move it): count", dict(Counter(SIZES.get(ind, []))), flush=True)
    for a, b, H in moved[:2]:
        # permutation pair on the cosets
        reps = {}
        cos = []
        for g in range(N):
            key = min(int(MT[h, g]) for h in H)
            if key not in reps:
                reps[key] = len(cos)
                cos.append(g)

        def act(s):
            return [reps[min(int(MT[h, int(MT[g, s])]) for h in H)] for g in cos]

        def cyc_(p):
            seen_, out = set(), []
            for i in range(len(p)):
                if i not in seen_:
                    c_, j = [], i
                    while j not in seen_:
                        seen_.add(j)
                        c_.append(j + 1)
                        j = p[j]
                    out.append(tuple(c_))
            return out
        px, py = act(ix), act(iy)
        pz = act(int(INV[gmul(ix, iy)]))
        print("   example: degree", len(cos), "x =", cyc_(px), "y =", cyc_(py), "cycle types", sorted(map(len, cyc_(px))), sorted(map(len, cyc_(py))), sorted(map(len, cyc_(pz))), flush=True)

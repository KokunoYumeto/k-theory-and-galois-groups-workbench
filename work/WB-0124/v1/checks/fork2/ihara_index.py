r"""Index of the lattice spanned by Ihara brackets of the primitive generators sigma_3, sigma_5, sigma_7, sigma_9 in the saturated lattice grt_1(Q)_n cap Lie_Z(x,y)_n, n = 8, 10, 11, 12.
In even weights <= 12 the space is spanned by brackets, so the index is the gcd of the maximal minors of the coefficient matrix in a Z-basis of the Lie ring (associative words of Lyndon form).
Prediction (Theorems A and C of E_IA_00_GT2): odd. What about 3, 5, 7? (fork 2, Claude Opus 5.5 at effort max, 1 December 2026)"""
import itertools
import math
import sys

sys.path.insert(0, ".")
sys.argv = ["grt_weights.py", "0"]
from grt_weights import lyndon, tree, L, ev, pbr, tbr, tadd, padd, pmul, T12, T13, T23, T24, T34
import flint


def deriv_y(A, B):
    """D_A(B): x -> 0, y -> [y, A] on an associative polynomial B"""
    yA = pbr(L("y"), A)
    r = {}
    for w, c in B.items():
        for i, ch in enumerate(w):
            if ch == "y":
                for k, v in yA.items():
                    z = w[:i] + k + w[i + 1:]
                    t = r.get(z, 0) + c * v
                    if t:
                        r[z] = t
                    elif z in r:
                        del r[z]
    return r


def ihara(A, B):
    return padd(padd(pbr(A, B), deriv_y(A, B)), deriv_y(B, A), -1)


def generator(n):
    W = lyndon(n)
    x, y = L("x"), L("y")
    mxy = {"x": -1, "y": -1}
    cols = []
    for w in W:
        t = tree(w)
        eq = {}

        def put(tag, p, s):
            for k, v in p.items():
                eq[(tag, k)] = eq.get((tag, k), 0) + s * v
        e = lambda X, Y: ev(t, X, Y, pbr, {})
        put("anti", e(x, y), 1)
        put("anti", e(y, x), 1)
        put("cyc", e(x, y), 1)
        put("cyc", e(y, mxy), 1)
        put("cyc", e(mxy, x), 1)
        f = lambda X, Y: ev(t, X, Y, tbr, {})
        for s, z in ((1, f(T12, tadd(T23, T24))), (1, f(tadd(T13, T23), T34)), (-1, f(T23, T34)), (-1, f(tadd(T12, T13), tadd(T24, T34))), (-1, f(T12, T23))):
            put("pb", z[1], s)
            put("pc", z[2], s)
        cols.append({k: v for k, v in eq.items() if v})
    # exact kernel: reduce the number of rows by random integer combinations is not needed for n <= 9; use a hashed selection modulo a large prime to find pivots, then solve over Q
    keys = sorted(set().union(*[set(c) for c in cols]))
    m = len(W)
    p = 2 ** 61 - 1
    idx = {k: i for i, k in enumerate(keys)}
    flat = [0] * (len(keys) * m)
    for j, c in enumerate(cols):
        for k, v in c.items():
            flat[idx[k] * m + j] = v % p
    M = flint.nmod_mat(len(keys), m, flat, p)
    R, rank = M.transpose().rref()
    piv = []
    for i in range(rank):
        for j in range(len(keys)):
            if int(R[i, j]) != 0:
                piv.append(j)
                break
    sel = flint.fmpz_mat(len(piv), m, [cols[j].get(keys[i], 0) for i in piv for j in range(m)])
    N, nul = sel.nullspace()
    out = []
    for k in range(nul):
        v = [int(N[i, k]) for i in range(m)]
        g = 0
        for a in v:
            g = math.gcd(g, a)
        out.append([a // g for a in v])
    P = []
    for v in out:
        r = {}
        for w, a in zip(W, v):
            if a:
                r = padd(r, ev(tree(w), x, y, pbr, {}), a)
        P.append(r)
    return P


def coords(P, n):
    W = lyndon(n)
    return [P.get(w, 0) for w in W]


def lattice_index(vecs):
    """gcd of the maximal minors (through the Smith form of the integer matrix)"""
    A = flint.fmpz_mat(len(vecs), len(vecs[0]), [a for v in vecs for a in v])
    S = A.snf()
    return [int(S[i, i]) for i in range(len(vecs))]


def lie_coords(P, n):
    """coordinates with respect to the Lyndon basis: Lie elements are determined by the coefficients of Lyndon words, unitriangular over Z"""
    return coords(P, n)


s = {}
for n in (3, 5, 7, 9):
    g = generator(n)
    print("weight", n, "dim", len(g), flush=True)
    s[n] = g[0]
for (a, b) in ((3, 5), (3, 7)):
    B = ihara(s[a], s[b])
    print("weight", a + b, "[s%d,s%d]: elementary divisors" % (a, b), lattice_index([lie_coords(B, a + b)]), flush=True)
B8 = ihara(s[3], s[5])
g8 = math.gcd(*[abs(v) for v in lie_coords(B8, 8)])
print("weight 8 content", g8)
B11 = ihara(s[3], B8)
print("weight 11 [s3,[s3,s5]]: content", math.gcd(*[abs(v) for v in lie_coords(B11, 11)]), flush=True)
v1, v2 = lie_coords(ihara(s[3], s[9]), 12), lie_coords(ihara(s[5], s[7]), 12)
print("weight 12 [s3,s9],[s5,s7]: elementary divisors", lattice_index([v1, v2]), "contents", math.gcd(*[abs(v) for v in v1]), math.gcd(*[abs(v) for v in v2]), flush=True)

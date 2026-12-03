# Shadows with target N_{M,n} (Theorem D, 'Fake and arithmetical GT-shadows'): brute force from the definitions.
# E_x = F_2/[R,R]R^n, R = ker(x->1,y->0 in Z/M); normal form (vector of y_j-coordinates mod n, exponent of x mod M*n).
# fork 2, dd887cb0, Claude Opus 5.5 at effort max, 1 Dec 2026.   usage: cyclic_shadows.py M n
import sys, itertools
from math import gcd
M, n = int(sys.argv[1]), int(sys.argv[2])
T = M * n
# E: elements (v, k): v in (Z/n)^M, k in Z/(Mn): v . x^k ; x acts by shifting: x y_j x^-1 = y_{j+1}; x^M is central-like in R^ab: commutes with y_j (shift by M = identity) ok
def mul(a, b):
    v, k = a; w, l = b
    s = k % M
    return (tuple((v[j] + w[(j - s) % M]) % n for j in range(M)), (k + l) % T)
def inv(a):
    v, k = a; s = (-k) % M
    return (tuple((-v[(j - s) % M]) % n for j in range(M)), (-k) % T)
zero = (0,) * M
e = (zero, 0)
gx = (zero, 1 % T); gy = (tuple(1 if j == 0 else 0 for j in range(M)), 0)
def tm(A, B): return tuple(mul(a, b) for a, b in zip(A, B))
def ti(A): return tuple(inv(a) for a in A)
def prod(*A):
    r = A[0]
    for a in A[1:]: r = tm(r, a)
    return r
def pw(A, k):
    r = (e, e, e); b = A if k >= 0 else ti(A)
    for _ in range(abs(k)): r = tm(r, b)
    return r
gz = inv(mul(gx, gy))
# three types: hom F_2 -> E with (x,y,z) -> (gx,gy,gz) [type x: y unramified]; compose with theta, tau
# phi1: x->gx, y->gy. phi2 = phi1 o tau : x -> y image, y -> z image: (gy, gz); phi3 = phi1 o tau^2: x -> gz, y -> gx
X = (gx, gy, gz); Y = (gy, gz, gx); Z = ti(tm(X, Y))
one = (e, e, e)
# theta, tau as substitutions need words; use instead f as words is heavy. We parametrize f in the image of [F2,F2] and
# compute f(y,x), f(z,x), f(y,z) through the module action: f = prod of conjugates g [x,y]^{k} g^-1, g in F_2/N abelianized on the module:
# the image of [F2,F2] in F_2/N is abelian (each R^ab/n is), generated as Z[Z^2]-module by [x,y]; so f = sum c_{ab} x^a y^b [x,y] y^-b x^-a, and
# f(u,v) = same with u, v.
def comm(a, b): return prod(a, b, ti(a), ti(b))
def conj(g, h): return prod(g, h, ti(g))
def conjs(u, v):
    c = comm(u, v); out = []
    for a in range(M):
        for b in range(M):
            g = tm(pw(u, a), pw(v, b)); out.append(conj(g, c))
    return out
def vec(A):  # A in the abelian part: exponent k must be 0
    assert all(a[1] == 0 for a in A), A
    return [c for a in A for c in a[0]]
Cxy, Cyx, Czx, Cyz = [list(map(vec, conjs(*p))) for p in ((X, Y), (Y, X), (Z, X), (Y, Z))]
# unknown coefficients c in (Z/n)^{M^2}; f determined by vec(f) = sum c * Cxy
# list all f: image of the linear map; enumerate the module generated (n prime assumed for linear algebra; here n any small: enumerate by closure)
import numpy as np
def run(p):
    # linear algebra over F_p (n = p prime)
    A = np.array(Cxy, dtype=np.int64) % p            # rows: generators, columns coordinates
    H1 = (np.array(Cxy) + np.array(Cyx)) % p
    res = {}
    k = M * M
    def z_m(m):
        # z^m y^m x^m in F_2/N as vector when m*... it lies in abelian part
        w = prod(pw(Z, m), pw(Y, m), pw(X, m))
        return vec(w)
    sols_by_m = {}
    # 3-cycle: f(z,x) z^m f(y,z) y^m f(x,y) x^m = 1
    for m in range(T):
        if gcd(2 * m + 1, T) != 1: continue
        zm = pw(Z, m); ym = pw(Y, m)
        # f(z,x) * (z^m f(y,z) z^-m) * (z^m y^m f(x,y) y^-m z^-m) * z^m y^m x^m
        h = tm(zm, ym)
        def act(g, r):  # conjugate a vector by g
            els = tuple((tuple(r[3 * 0 + M * i + j] for j in range(M)), 0) for i in range(3))
            return vec(conj(g, els))
        B = (np.array(Czx) + np.array([act(zm, r) for r in Cyz]) + np.array([act(h, r) for r in Cxy])) % p
        rhs = (-np.array(z_m(m))) % p
        L = np.concatenate([H1, B], axis=1) % p       # k x (cols)
        R = np.concatenate([np.zeros(H1.shape[1], dtype=np.int64), rhs])
        # solve c L = R ; number of f = p^(rank of A on the affine solution set)
        # solutions c: use elimination on L^T
        mat = np.concatenate([L.T, R[:, None]], axis=1) % p
        mat = mat.copy(); rows, cols = mat.shape; piv = []; r0 = 0
        for c in range(k):
            pr = None
            for i in range(r0, rows):
                if mat[i, c] % p: pr = i; break
            if pr is None: continue
            mat[[r0, pr]] = mat[[pr, r0]]
            mat[r0] = mat[r0] * pow(int(mat[r0, c]), -1, p) % p
            for i in range(rows):
                if i != r0 and mat[i, c]: mat[i] = (mat[i] - mat[i, c] * mat[r0]) % p
            piv.append(c); r0 += 1
        if any(mat[i, k] % p for i in range(r0, rows)): sols_by_m[m] = 0; continue
        free = [c for c in range(k) if c not in piv]
        null = []
        for fr in free:
            v = np.zeros(k, dtype=np.int64); v[fr] = 1
            for i, c in enumerate(piv): v[c] = (-mat[i, fr]) % p
            null.append(v)
        null = np.array(null) % p
        img = null.dot(A) % p
        # rank of img
        mm = img.copy(); rk = 0
        for c in range(mm.shape[1]):
            pr = None
            for i in range(rk, mm.shape[0]):
                if mm[i, c] % p: pr = i; break
            if pr is None: continue
            mm[[rk, pr]] = mm[[pr, rk]]
            mm[rk] = mm[rk] * pow(int(mm[rk, c]), -1, p) % p
            for i in range(mm.shape[0]):
                if i != rk and mm[i, c]: mm[i] = (mm[i] - mm[i, c] * mm[rk]) % p
            rk += 1
        sols_by_m[m] = p ** rk
        if m == 0:
            # alpha coordinates (first component): check symmetric, others
            a0 = img[:, :M]
            print('m=0: alpha symmetric a_j = a_-j:', all(int(r[j]) == int(r[-j % M]) for r in a0 for j in range(M)), ' sum zero:', all(sum(map(int, r)) % p == 0 for r in a0))
            basis = mm[:rk]
            print('basis (3 blocks of M):'); 
            for b in basis: print('  ', [list(map(int, b[M * i:M * i + M])) for i in range(3)])
    return sols_by_m
s = run(n)
print('M', M, 'n', n, 'N_ord', T, 'shadows per m:', sorted(set(s.values())), 'number of m:', len(s), 'expected over m=0:', n ** (M // 2))

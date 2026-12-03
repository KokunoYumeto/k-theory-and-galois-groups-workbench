r"""Test of the predicted 2-adic divisibility in grt_1 against the definition (fork 2, Claude Opus 5.5 at effort max, 1 December 2026; no program of a run is read).
grt(K)_n: psi in Lie_K(x,y)_n with antisymmetry psi(x,y)+psi(y,x)=0, three-cycle psi(x,y)+psi(y,-x-y)+psi(-x-y,x)=0 and the pentagon in t_4
  psi(t12,t23+t24)+psi(t13+t23,t34) = psi(t23,t34)+psi(t12+t13,t24+t34)+psi(t12,t23).
Z-basis of Lie_Z(x,y)_n: Lyndon basis. Computes the solution space over Q in weights n = 3,...; for dimension one the primitive integral generator, and its coefficient of x^(n-1) y.
Prediction: for n = 2r+1 the gcd of that coefficient over the lattice has 2-adic valuation 2r-2-v2(r). Also dim grt(F_2)_n. usage: python -I -B grt_weights.py NMAX"""
import sys
from fractions import Fraction

import flint

sys.stdout.reconfigure(encoding="utf-8")


def lyndon(n):
    """Lyndon words of length n over x<y"""
    out = []
    w = [-1]
    while w:
        w[-1] += 1
        if len(w) == n:
            out.append("".join("xy"[i] for i in w))
        m = len(w)
        while len(w) < n:
            w.append(w[-m])
        while w and w[-1] == 1:
            w.pop()
    return out


def is_lyndon(w):
    return all(w < w[i:] for i in range(1, len(w)))


def tree(w):
    if len(w) == 1:
        return w
    for i in range(1, len(w)):
        if is_lyndon(w[i:]):
            return (tree(w[:i]), tree(w[i:]))


# ---- free associative algebra over Z, words as strings
def pmul(a, b):
    r = {}
    for u, x in a.items():
        for v, y in b.items():
            k = u + v
            c = r.get(k, 0) + x * y
            if c:
                r[k] = c
            elif k in r:
                del r[k]
    return r


def padd(a, b, s=1):
    r = dict(a)
    for k, v in b.items():
        c = r.get(k, 0) + s * v
        if c:
            r[k] = c
        elif k in r:
            del r[k]
    return r


def pbr(a, b):
    return padd(pmul(a, b), pmul(b, a), -1)


# ---- t_4 modulo nothing: Lie(t12) x| ... as triples (a, b, c): a multiple of t12 (letter p), b in Lie(q=t13, r=t23), c in Lie(u=t14, v=t24, w=t34)
def deriv(table, poly):
    """derivation of a free associative algebra given on letters"""
    r = {}
    for wd, co in poly.items():
        for i, ch in enumerate(wd):
            d = table.get(ch)
            if d:
                for k, y in d.items():
                    z = wd[:i] + k + wd[i + 1:]
                    c = r.get(z, 0) + co * y
                    if c:
                        r[z] = c
                    elif z in r:
                        del r[z]
    return r


def L(s):
    return {s: 1}


# [t12, t13] = [t13, t23], [t12, t23] = [t23, t13]
D12b = {"q": pbr(L("q"), L("r")), "r": pbr(L("r"), L("q"))}
# on Lie(u,v,w): [t_ij, t_k4]: [t12,t14] = [t14,t24], [t12,t24] = [t24,t14], [t12,t34] = 0 etc. (from [t_ij, t_i4 + t_j4] = 0 and [t_i4, t_ij + t_j4] = 0)
D12c = {"u": pbr(L("u"), L("v")), "v": pbr(L("v"), L("u"))}
D13c = {"u": pbr(L("u"), L("w")), "w": pbr(L("w"), L("u"))}
D23c = {"v": pbr(L("v"), L("w")), "w": pbr(L("w"), L("v"))}
DC = {"q": D13c, "r": D23c}


def act_bpoly(b, c):
    """adjoint action of an element b of Lie(q,r) (as an associative polynomial) on c in Lie(u,v,w): words act by composition of derivations, leftmost letter last"""
    r = {}
    cache = {}
    for wd, co in b.items():
        x = c
        # ad(wd) = ad(first) o ... o ad(last)
        for i in range(len(wd) - 1, -1, -1):
            key = wd[i:]
            if key in cache:
                x = cache[key]
            else:
                x = deriv(DC[wd[i]], x)
                cache[key] = x
        r = padd(r, x, co)
    return r


def tbr(X, Y):
    (a, b, c), (a2, b2, c2) = X, Y
    # [a t12 + b + c, a2 t12 + b2 + c2]
    B = pbr(b, b2) if b and b2 else {}
    if a:
        B = padd(B, deriv(D12b, b2), a)
    if a2:
        B = padd(B, deriv(D12b, b), -a2)
    C = pbr(c, c2) if c and c2 else {}
    if a:
        C = padd(C, deriv(D12c, c2), a)
    if a2:
        C = padd(C, deriv(D12c, c), -a2)
    if b and c2:
        C = padd(C, act_bpoly(b, c2))
    if b2 and c:
        C = padd(C, act_bpoly(b2, c), -1)
    return (0, B, C)


def tadd(X, Y):
    return (X[0] + Y[0], padd(X[1], Y[1]), padd(X[2], Y[2]))


T12, T13, T23 = (1, {}, {}), (0, L("q"), {}), (0, L("r"), {})
T14, T24, T34 = (0, {}, L("u")), (0, {}, L("v")), (0, {}, L("w"))


def ev(t, X, Y, br, cache):
    if t == "x":
        return X
    if t == "y":
        return Y
    if t in cache:
        return cache[t]
    r = br(ev(t[0], X, Y, br, cache), ev(t[1], X, Y, br, cache))
    cache[t] = r
    return r


def check_jacobi():
    import itertools
    for A, B, C in itertools.combinations([T12, T13, T23, T14, T24, T34], 3):
        z = tadd(tadd(tbr(A, tbr(B, C)), tbr(B, tbr(C, A))), tbr(C, tbr(A, B)))
        assert z == (0, {}, {}), "Jacobi"
    neg = lambda X: (-X[0], {k: -v for k, v in X[1].items()}, {k: -v for k, v in X[2].items()})
    for A, B, C in ((T12, T13, T23), (T12, T14, T24), (T13, T14, T34), (T23, T24, T34)):
        assert tbr(A, tadd(B, C)) == (0, {}, {}) and tbr(B, tadd(A, C)) == (0, {}, {}) and tbr(C, tadd(A, B)) == (0, {}, {})
    assert tbr(T12, T34) == tbr(T13, T24) == tbr(T14, T23) == (0, {}, {})


def v2(n):
    if n == 0:
        return None
    k = 0
    while n % 2 == 0:
        n //= 2
        k += 1
    return k


def main():
    nmax = int(sys.argv[1]) if len(sys.argv) > 1 else 7
    check_jacobi()
    print("t_4: Jacobi and the defining relations hold in the semidirect-product model")
    for n in range(2, nmax + 1):
        W = lyndon(n)
        rows = {}
        x, y = L("x"), L("y")
        mxy = {"x": -1, "y": -1}
        cols = []
        for w in W:
            t = tree(w)
            eq = {}

            def put(tag, p, s):
                for k, v in p.items():
                    kk = (tag, k)
                    eq[kk] = eq.get(kk, 0) + s * v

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
        keys = sorted(set().union(*[set(c) for c in cols]))
        idx = {k: i for i, k in enumerate(keys)}
        # reduce the rows: random integer combinations would lose exactness; use row reduction mod p to select independent rows, then exact nullspace
        m = len(W)
        p = 2 ** 61 - 1
        M = [[0] * m for _ in keys]
        for j, c in enumerate(cols):
            for k, v in c.items():
                M[idx[k]][j] = v
        piv, ech = [], []
        for r in M:
            s = [a % p for a in r]
            for q, (pc, er) in enumerate(ech):
                if s[pc]:
                    fct = s[pc]
                    s = [(a - fct * b) % p for a, b in zip(s, er)]
            nz = next((i for i, a in enumerate(s) if a), None)
            if nz is None:
                continue
            iv = pow(s[nz], -1, p)
            s = [a * iv % p for a in s]
            ech.append((nz, s))
            piv.append(r)
            if len(piv) == m:
                break
        dim = m - len(piv)
        # dimension over F_2 (with cabling the weight >= 3 statement of Willwacher; cabling is not imposed here)
        A2 = flint.nmod_mat(len(keys), m, [a % 2 for r in M for a in r], 2)
        dim2 = m - A2.rank()
        msg = "weight %2d: dim Lie %4d, dim grt over Q %d, solutions over F_2 (without cabling) %d" % (n, m, dim, dim2)
        if dim == 1:
            A = flint.fmpz_mat(len(piv), m, [a for r in piv for a in r])
            N, rk = A.nullspace()
            vec = [int(N[i, 0]) for i in range(m)]
            if not any(vec):
                vec = [int(N[i, j]) for j in range(1) for i in range(m)]
            g = 0
            import math
            for a in vec:
                g = math.gcd(g, a)
            vec = [a // g for a in vec]
            # check the kernel exactly on all equations
            assert all(sum(a * b for a, b in zip(r, vec)) == 0 for r in M)
            j = W.index("x" * (n - 1) + "y")
            r = (n - 1) // 2
            pred = 2 * r - 2 - v2(r) if n % 2 and n >= 3 else None
            msg += "; primitive generator: coefficient of x^%d y = %d, v2 = %s, predicted %s" % (n - 1, vec[j], v2(vec[j]), pred)
        print(msg, flush=True)


main()

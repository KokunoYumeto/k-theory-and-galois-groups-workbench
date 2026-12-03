# machine check of H_2(Q)_(n)=0: (Lambda^2 A)_{Q_0} = 0 for Q = Gamma/N_{M,p}, A = K_M/N (fork 2, 1 Dec 2026)
# A is realised inside three copies of R^ab/p; generators of Q_0: x, y (conjugation), theta, tau as automorphisms of F_2.
import sys, itertools
sys.path.insert(0, '.')
M, p = int(sys.argv[1]), int(sys.argv[2]); n = p
T = M * n
def mul(a, b):
    v, k = a; w, l = b; s = k % M
    return (tuple((v[j] + w[(j - s) % M]) % n for j in range(M)), (k + l) % T)
def inv(a):
    v, k = a; s = (-k) % M
    return (tuple((-v[(j - s) % M]) % n for j in range(M)), (-k) % T)
e = ((0,) * M, 0)
gx = ((0,) * M, 1 % T); gy = (tuple(1 if j == 0 else 0 for j in range(M)), 0); gz = inv(mul(gx, gy))
def tm(A, B): return tuple(mul(a, b) for a, b in zip(A, B))
def ti(A): return tuple(inv(a) for a in A)
def ev(word, X, Y):
    r = (e, e, e)
    d = {'x': X, 'y': Y, 'X': ti(X), 'Y': ti(Y)}
    for c in word: r = tm(r, d[c])
    return r
X = (gx, gy, gz); Y = (gy, gz, gx)
# K_M generators: x^i y^j [..]: take x^a y^b x y^-b x^-a * ... Schreier generators of ker(F_2 -> (Z/M)^2), transversal x^a y^b
gens = []
def W(a, b): return 'x' * a + 'y' * b
def Wi(a, b): return 'Y' * b + 'X' * a
for a in range(M):
    for b in range(M):
        # generator x: x^a y^b x = k * x^(a+1) y^b
        gens.append(W(a, b) + 'x' + Wi((a + 1) % M, b))
        gens.append(W(a, b) + 'y' + Wi(a, (b + 1) % M))
def red(w):
    o = []
    for c in w:
        if o and o[-1] == c.swapcase(): o.pop()
        else: o.append(c)
    return ''.join(o)
gens = sorted({red(g) for g in gens} - {''})
def vec(A):  # coordinates of an element of A in product of (R^ab/p): M coords + x^M coordinate each
    out = []
    for v, k in A:
        assert k % M == 0, A
        out += list(v) + [(k // M) % n]
    return out
def subst(word, sx, sy):
    d = {'x': sx, 'y': sy, 'X': sx[::-1].swapcase(), 'Y': sy[::-1].swapcase()}
    return red(''.join(d[c] for c in word))
def rank_basis(rows):
    rows = [r[:] for r in rows]; piv = []; basis = []
    for r in rows:
        r = r[:]
        for (c, b) in basis:
            if r[c]: f = r[c]; r = [(u - f * t) % p for u, t in zip(r, b)]
        c = next((i for i, u in enumerate(r) if u), None)
        if c is None: continue
        iv = pow(r[c], -1, p); r = [u * iv % p for u in r]
        basis = [(c2, [(u - b[c] * t) % p for u, t in zip(b, r)]) for c2, b in basis]
        basis.append((c, r))
    return basis
vg = [vec(ev(g, X, Y)) for g in gens]
basis = rank_basis(vg); cols = [c for c, _ in basis]; dim = len(basis)
def coords(v): return [v[c] for c in cols]   # reduced echelon basis: coordinates are entries at pivots
# matrices of the action: conj by x, conj by y, theta, tau on generators -> solve on basis. Each basis vector is a combination of vg; get via linear algebra on pairs
def action(images):
    # images[i] = vec of image of gens[i]; find matrix T with T(vg[i]) = images[i]
    rows = [coords(v) + coords(w) for v, w in zip(vg, images)]
    R = [r[:] for r in rows]; piv = 0; mat = [None] * dim
    for c in range(dim):
        pr = next((i for i in range(piv, len(R)) if R[i][c]), None)
        R[piv], R[pr] = R[pr], R[piv]
        iv = pow(R[piv][c], -1, p); R[piv] = [u * iv % p for u in R[piv]]
        for i in range(len(R)):
            if i != piv and R[i][c]: f = R[i][c]; R[i] = [(u - f * t) % p for u, t in zip(R[i], R[piv])]
        piv += 1
    for i in range(piv, len(R)): assert not any(R[i]), 'not well defined'
    return [R[c][dim:] for c in range(dim)]  # row c = image of basis vector c
acts = [action([vec(ev(red('x' + g + 'X'), X, Y)) for g in gens]), action([vec(ev(red('y' + g + 'Y'), X, Y)) for g in gens]),
        action([vec(ev(subst(g, 'y', 'x'), X, Y)) for g in gens]), action([vec(ev(subst(g, 'y', 'YX'), X, Y)) for g in gens])]
# coinvariants of Lambda^2: quotient by g(u^v)-u^v
pairs = list(itertools.combinations(range(dim), 2)); idx = {q: i for i, q in enumerate(pairs)}
rels = []
for Amat in acts:
    for (i, j) in pairs:
        r = [0] * len(pairs)
        for a in range(dim):
            if Amat[i][a]:
                for b in range(dim):
                    if Amat[j][b] and a != b:
                        c = Amat[i][a] * Amat[j][b] % p
                        if a < b: r[idx[(a, b)]] = (r[idx[(a, b)]] + c) % p
                        else: r[idx[(b, a)]] = (r[idx[(b, a)]] - c) % p
        r[idx[(i, j)]] = (r[idx[(i, j)]] - 1) % p
        if any(r): rels.append(r)
print('M', M, 'p', p, 'dim A', dim, '(expected', 2 + 3 * (M - 1), ') dim Lambda^2', len(pairs), 'coinvariants dim', len(pairs) - len(rank_basis(rels)))

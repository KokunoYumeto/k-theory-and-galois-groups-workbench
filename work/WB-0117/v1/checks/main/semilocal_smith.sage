# Smith forms of the odd-difference matrix D of the semilocal boundary map, from the definitions (own program; main, 1 Dec 2026)
import itertools, sys
def mult_level(P, lev):
    # lev: dict q -> exponent; K_f = prod (Z/q^lev)^*
    mods = {q: q**lev[q] for q in P}
    units = {q: [a for a in range(mods[q]) if gcd(a, q) == 1] for q in P}
    return mods, units
def data(P, lev):
    mods, units = mult_level(P, lev)
    K = list(itertools.product(*[units[q] for q in P]))
    neg = lambda c: tuple((-c[i]) % mods[P[i]] for i in range(len(P)))
    T = []; seen = set()
    for c in K:
        if c in seen: continue
        T.append(c); seen.add(c); seen.add(neg(c))
    assert len(T)*2 == len(K)
    cols = []; om = {}
    for ip, p in enumerate(P):
        Q = [i for i in range(len(P)) if i != ip]
        Y = list(itertools.product(*[units[P[i]] for i in Q]))
        lab = {}; n = 0
        for y in Y:
            if y in lab: continue
            z = y
            while z not in lab:
                lab[z] = n
                z = tuple((z[k]*p) % mods[P[Q[k]]] for k in range(len(Q)))
            n += 1
        om[p] = n
        for w in range(n):
            col = []
            for c in T:
                a = lab[tuple(c[i] for i in Q)]; d = neg(c); b = lab[tuple(d[i] for i in Q)]
                col.append((1 if a == w else 0) - (1 if b == w else 0))
            cols.append(col)
    M = matrix(ZZ, cols).transpose()
    return M, om, len(T)
def rep(P, lev):
    M, om, t = data(P, lev)
    S = M.smith_form(transformation=False)
    d = [S[i, i] for i in range(min(M.nrows(), M.ncols())) if S[i, i] != 0]
    print(P, {q: q**lev[q] for q in P}, "orbits", om, "matrix", M.nrows(), "x", M.ncols(), "rank", len(d), "factors", sorted(set(abs(x) for x in d)), [list(map(abs, d)).count(x) for x in sorted(set(abs(x) for x in d))], "dim ker", M.ncols()-len(d))
    sys.stdout.flush()
rep([2,3,5], {2:4, 3:1, 5:1})
rep([2,3,5], {2:5, 3:2, 5:2})
rep([3,5], {3:1, 5:1}); rep([3,5], {3:2, 5:2})
rep([2,3], {2:4, 3:2}); rep([2,5], {2:4,5:1}); rep([2,7], {2:4, 7:1})
rep([2,7,11], {2:4, 7:1, 11:1})
rep([2,3,7], {2:4, 3:1, 7:1})
rep([3,5,7], {3:1, 5:1, 7:1})
rep([2,3,5,7], {2:4,3:1,5:1,7:1})

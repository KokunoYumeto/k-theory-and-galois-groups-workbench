r"""The three drawings D_d of degree 9: points (i, j) in (Z/3)^2, x: (i,j) -> (i+1, j), y: (i,j) -> (i+1, j + d_i), d = (1,0,0), (2,2,0), (1,1,2).
Action of a pair (lambda, f): (x, y) -> (x^lambda, f^-1 y^lambda f) (products of permutations read from left to right, as in the other programs).
Checks: the fake shadow (0, [x,y]) permutes them cyclically; (lambda, [x,y]^(m(m+1)/6)), lambda = 2m+1 prime to 3, acts through lambda modulo 9 up to sign;
the join with the drawing of degree 19 x: t -> ct, y: t -> t+1 (c of order 9 modulo 19): orbit of size 6 under the genuine pairs, 18 with the fake ones.
(fork 2, transcript dd887cb0, Claude Opus 5.5 at effort max, 1 December 2026)"""
import itertools

PTS = [(i, j) for i in range(3) for j in range(3)]
IDX = {p: k for k, p in enumerate(PTS)}


def mul(p, q):
    return tuple(q[i] for i in p)


def inv(p):
    r = [0] * len(p)
    for i, j in enumerate(p):
        r[j] = i
    return tuple(r)


def pw(p, k):
    if k < 0:
        p, k = inv(p), -k
    r = tuple(range(len(p)))
    for _ in range(k):
        r = mul(r, p)
    return r


def drawing(d):
    x = tuple(IDX[((i + 1) % 3, j)] for (i, j) in PTS)
    y = tuple(IDX[((i + 1) % 3, (j + d[i]) % 3)] for (i, j) in PTS)
    return x, y


def iso(a, b):
    """is there a bijection carrying the pair a to the pair b? (both transitive)"""
    n = len(a[0])
    for t in range(n):
        m = {0: t}
        st = [0]
        ok = True
        while st and ok:
            p = st.pop()
            for u, v in zip(a, b):
                q, r = u[p], v[m[p]]
                if q in m:
                    if m[q] != r:
                        ok = False
                        break
                else:
                    m[q] = r
                    st.append(q)
        if ok and len(set(m.values())) == n:
            return True
    return False


def comm(x, y):
    return mul(mul(x, y), mul(inv(x), inv(y)))


def act(pair, lam, a, a2=0):
    x, y = pair
    f = pw(comm(x, y), a)
    X, Y = pw(x, lam), mul(mul(inv(f), pw(y, lam)), f)
    return X, Y


def types(pair):
    x, y = pair
    z = inv(mul(x, y))
    out = []
    for p in (x, y, z):
        seen, l = set(), []
        for i in range(len(p)):
            if i not in seen:
                k, j = 0, i
                while j not in seen:
                    seen.add(j)
                    j = p[j]
                    k += 1
                l.append(k)
        out.append(sorted(l))
    return out


DS = [(1, 0, 0), (2, 2, 0), (1, 1, 2)]
Ds = [drawing(d) for d in DS]
print("cycle types:", types(Ds[0]), "pairwise isomorphic:", [iso(Ds[a], Ds[b]) for a, b in itertools.combinations(range(3), 2)])


def which(pair):
    return [k for k in range(3) if iso(pair, Ds[k])]


print("fake shadow (0, [x,y]):", [which(act(D, 1, 1)) for D in Ds], "  (0, [x,y]^2):", [which(act(D, 1, 2)) for D in Ds])
for m in (0, 2, 3, 5, 6, 8):
    lam = 2 * m + 1
    a = (m * (m + 1) // 6) % 3
    print("m = %d, multiplier %2d (mod 9: %d), exponent %d:" % (m, lam, lam % 9, a), [which(act(D, lam, a)) for D in Ds], " fake ones with the same m:", [[which(act(D, lam, b)) for D in Ds] for b in range(3) if b != a])
# a second representative of the multiplier modulo 18 gives the same
print("m = 9 + 3:", [which(act(D, 2 * 12 + 1, (12 * 13 // 6) % 3)) for D in Ds])


# the join with the drawing of degree 19
def affine(c):
    return tuple(c * t % 19 for t in range(19)), tuple((t + 1) % 19 for t in range(19))


c0 = next(c for c in range(2, 19) if pow(c, 9, 19) == 1 and pow(c, 3, 19) != 1)
cs = [pow(c0, e, 19) for e in (1, 2, 4, 5, 7, 8)]
print("degree 19, c:", cs, "pairwise non isomorphic:", all(not iso(affine(a), affine(b)) for a, b in itertools.combinations(cs, 2)))


def join(p, q):
    n, m = len(p[0]), len(q[0])
    return tuple(tuple(p[k][i // m] * m + q[k][i % m] for i in range(n * m)) for k in range(2))


def transitive(p):
    seen, st = {0}, [0]
    while st:
        i = st.pop()
        for u in p:
            if u[i] not in seen:
                seen.add(u[i])
                st.append(u[i])
    return len(seen) == len(p[0])


J = join(Ds[0], affine(c0))
print("join of degree", len(J[0]), "transitive:", transitive(J))
genuine, allsh = set(), set()
for m in (0, 2, 3, 5, 6, 8):
    for a in range(3):
        lam = 2 * m + 1
        k = which(act(Ds[0], lam, a))[0]
        c = pow(c0, lam % 9, 19)
        if a == (m * (m + 1) // 6) % 3:
            genuine.add((k, c))
        allsh.add((k, c))
print("orbit of the join: genuine pairs", len(genuine), ", all shadows (fake ones chosen trivial on the second factor)", len(allsh))

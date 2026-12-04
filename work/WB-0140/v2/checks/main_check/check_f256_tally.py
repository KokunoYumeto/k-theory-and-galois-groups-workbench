"""Main session's own check of Example ex-theta-ordinary-prym-twists (05_theta): over k = F_2[z]/(z^8+z^4+z^3+z+1),
u = 188 (binary encoding), the curve Y^2 + X^2 Y = u X^5 + X^3 + u X; #C(k) = 256 with W at infinity;
#J(k) = 65520 = 13*5040; Delta = (X^2+80X+237, 106X+207) has order 13; for R in C(k), 5040[R-W] = a(R) Delta;
the tally of a(R) over the 13 classes is (44,19,18,18,16,19,16,16,19,16,18,18,19).
Cantor's algorithm (Koblitz's form for y^2 + h y = f), written here from the textbook description.
(main 84594201, Claude Opus 5.5 at effort max, 3 Dec 2026)  usage: python -I -B check_f256_tally.py"""
import json, sys

POLY, M = 0b100011011, 8
EXP, LOG = [0] * 512, [0] * 256
xv = 1
gen = None
for g in range(2, 256):  # find a generator
    xv, seen = 1, set()
    for i in range(255):
        seen.add(xv)
        # multiply by g
        r, a, bb = 0, xv, g
        while bb:
            if bb & 1:
                r ^= a
            bb >>= 1
            a <<= 1
            if a >> M:
                a ^= POLY
        xv = r
    if len(seen) == 255:
        gen = g
        break
xv = 1
for i in range(255):
    EXP[i] = xv
    LOG[xv] = i
    r, a, bb = 0, xv, gen
    while bb:
        if bb & 1:
            r ^= a
        bb >>= 1
        a <<= 1
        if a >> M:
            a ^= POLY
    xv = r
for i in range(255, 512):
    EXP[i] = EXP[i - 255]


def mul(a, b):
    return 0 if a == 0 or b == 0 else EXP[LOG[a] + LOG[b]]


def inv(a):
    return EXP[255 - LOG[a]]


def norm(f):
    while f and f[-1] == 0:
        f = f[:-1]
    return f


def add(f, g):
    n = max(len(f), len(g))
    return norm([(f[i] if i < len(f) else 0) ^ (g[i] if i < len(g) else 0) for i in range(n)])


def pmul(f, g):
    if not f or not g:
        return []
    r = [0] * (len(f) + len(g) - 1)
    for i, a in enumerate(f):
        if a:
            for j, b in enumerate(g):
                if b:
                    r[i + j] ^= mul(a, b)
    return norm(r)


def divmod_(f, g):
    f = norm(list(f))
    g = norm(g)
    q = [0] * max(1, len(f) - len(g) + 1)
    ig = inv(g[-1])
    while f and len(f) >= len(g):
        co = mul(f[-1], ig)
        sh = len(f) - len(g)
        q[sh] = co
        f = add(f, [0] * sh + [mul(co, c) for c in g])
    return norm(q), f


def monic(f):
    il = inv(f[-1])
    return [mul(il, c) for c in f]


def xgcd(f, g):
    """returns (d, s, t) with s f + t g = d, d monic (or [] if both zero)"""
    r0, r1, s0, s1, t0, t1 = norm(f), norm(g), [1], [], [], [1]
    while r1:
        q, r = divmod_(r0, r1)
        r0, r1 = r1, r
        s0, s1 = s1, add(s0, pmul(q, s1))
        t0, t1 = t1, add(t0, pmul(q, t1))
    if not r0:
        return [], [], []
    il = inv(r0[-1])
    return [mul(il, c) for c in r0], [mul(il, c) for c in s0], [mul(il, c) for c in t0]


u0 = 188
H = [0, 0, 1]                      # h(X) = X^2
F = [0, u0, 0, 1, 0, u0]           # f(X) = u X^5 + X^3 + u X
ZERO = ([1], [])


def is_divisor(D):
    U, V = D
    return not divmod_(add(add(pmul(V, V), pmul(H, V)), F), U)[1]


def compose(D1, D2):
    U1, V1 = D1
    U2, V2 = D2
    d1, e1, e2 = xgcd(U1, U2)
    d, c1, c2 = xgcd(d1, add(add(V1, V2), H))
    s1, s2, s3 = pmul(c1, e1), pmul(c1, e2), c2
    U = divmod_(pmul(U1, U2), pmul(d, d))[0]
    num = add(add(pmul(pmul(s1, U1), V2), pmul(pmul(s2, U2), V1)), pmul(s3, add(pmul(V1, V2), F)))
    V = divmod_(divmod_(num, d)[0], U)[1]
    while len(U) - 1 > 2:  # reduce
        U = monic(divmod_(add(add(F, pmul(H, V)), pmul(V, V)), U)[0])
        V = divmod_(add(H, V), U)[1]
    U = monic(U)
    V = divmod_(V, U)[1]
    return (U, V)


def times(n, D):
    R, Q = ZERO, D
    while n:
        if n & 1:
            R = compose(R, Q)
        Q = compose(Q, Q)
        n >>= 1
    return R


def key(D):
    return (tuple(D[0]), tuple(D[1]))


pts = []
for x in range(256):
    for y in range(256):
        lhs = mul(y, y) ^ mul(mul(x, x), y)
        x2 = mul(x, x)
        rhs = mul(u0, mul(x2, mul(x2, x))) ^ mul(x2, x) ^ mul(u0, x)
        if lhs == rhs:
            pts.append((x, y))
out = {"affine_points": len(pts), "C(k)_with_W": len(pts) + 1}
Delta = ([237, 80, 1], [207, 106])
out["Delta_is_divisor"] = is_divisor(Delta)
mults = [ZERO]
for i in range(1, 14):
    mults.append(compose(mults[-1], Delta))
out["13Delta_is_zero"] = key(mults[13]) == key(ZERO)
out["Delta_multiples_distinct"] = len({key(m) for m in mults[:13]}) == 13
index = {key(m): i for i, m in enumerate(mults[:13])}
tally = [0] * 13
tally[0] += 1  # W itself: class zero
order_ok = True
for (x, y) in pts:
    D = ([x, 1], [y])  # (X - x, y) in char 2: X + x
    assert is_divisor(D)
    if key(times(65520, D)) != key(ZERO):
        order_ok = False
    m5040 = times(5040, D)
    tally[index[key(m5040)]] += 1
out["65520_kills_every_point_class"] = order_ok
out["tally"] = tally
out["paper_tally"] = [44, 19, 18, 18, 16, 19, 16, 16, 19, 16, 18, 18, 19]
out["equal"] = tally == out["paper_tally"]
json.dump(out, sys.stdout, indent=1)

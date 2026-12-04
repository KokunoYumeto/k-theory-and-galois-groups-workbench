"""Main session's own check of Theorem thm-theta-quintic's finite claims (05_theta): none of the 27 triples
(a,b,c) in (F_4^x)^3 admits a quintic theta point over any extension; the F_8 triple (beta^2, beta, beta) does.
From the theorem's parametrization: d^2 = r := (a/b) t^5; c(d^2+1) = a(t+1)^5; a (t+d)^3 (t+d^2)^2 = d^3 (d+1)^3,
squared (squaring is injective over the algebraic closure in characteristic two):
    F(t) = c(r+1) + a(t+1)^5,   G(t) = a^2 (t^2+r)^3 (t^2+r^2)^2 + r^3 (r+1)^3,
excluded: d in {0,1} <=> r in {0,1}; t in {0,1}; t = d <=> t^2 = r; t = d^2 <=> t = r.
Saturated gcd(F,G) = 1 proves no solution over any extension. Plus a brute-force control over F_16 and F_64.
(main 84594201, Claude Opus 5.5 at effort max, 3 Dec 2026)  usage: python -I -B check_quintic_triples.py"""
import itertools, json, sys


class GF:
    def __init__(self, m, poly):
        self.m, self.poly, self.q = m, poly, 1 << m

    def mul(self, p, q):
        r = 0
        while q:
            if q & 1:
                r ^= p
            q >>= 1
            p <<= 1
            if p >> self.m:
                p ^= self.poly
        return r

    def pw(self, p, n):
        r = 1
        while n:
            if n & 1:
                r = self.mul(r, p)
            p = self.mul(p, p)
            n >>= 1
        return r

    def inv(self, p):
        return self.pw(p, self.q - 2)


def pnorm(f):
    while f and f[-1] == 0:
        f = f[:-1]
    return f


def padd(f, g):
    n = max(len(f), len(g))
    return pnorm([(f[i] if i < len(f) else 0) ^ (g[i] if i < len(g) else 0) for i in range(n)])


def pmul(K, f, g):
    if not f or not g:
        return []
    r = [0] * (len(f) + len(g) - 1)
    for i, x in enumerate(f):
        if x:
            for j, y in enumerate(g):
                if y:
                    r[i + j] ^= K.mul(x, y)
    return pnorm(r)


def ppow(K, f, n):
    r = [1]
    for _ in range(n):
        r = pmul(K, r, f)
    return r


def pdivmod(K, f, g):
    f, g = pnorm(f[:]), pnorm(g)
    qt = [0] * max(1, len(f) - len(g) + 1)
    ig = K.inv(g[-1])
    while len(f) >= len(g) and f:
        co = K.mul(f[-1], ig)
        sh = len(f) - len(g)
        qt[sh] = co
        f = padd(f, [0] * sh + [K.mul(co, x) for x in g])
    return pnorm(qt), f


def pgcd(K, f, g):
    f, g = pnorm(f), pnorm(g)
    while g:
        f, g = g, pdivmod(K, f, g)[1]
    if f:
        il = K.inv(f[-1])
        f = [K.mul(il, x) for x in f]
    return f


def saturated_gcd(K, a, b, c):
    tpol = [0, 1]
    r = pmul(K, [K.mul(a, K.inv(b))], ppow(K, tpol, 5))  # (a/b) t^5
    one = [1]
    t2 = ppow(K, tpol, 2)
    F = padd(pmul(K, [c], padd(r, one)), pmul(K, [a], ppow(K, padd(tpol, one), 5)))
    G = padd(pmul(K, [K.mul(a, a)], pmul(K, ppow(K, padd(t2, r), 3), ppow(K, padd(t2, pmul(K, r, r)), 2))),
             pmul(K, ppow(K, r, 3), ppow(K, padd(r, one), 3)))
    forb = pmul(K, pmul(K, pmul(K, tpol, padd(tpol, one)), pmul(K, r, padd(r, one))),
                pmul(K, padd(t2, r), padd(tpol, r)))
    g = pgcd(K, F, G)
    while True:
        h = pgcd(K, g, forb)
        if len(h) <= 1:
            break
        g = pdivmod(K, g, h)[0]
    return g, F, G


out = {}
F4 = GF(2, 0b111)
rows = []
for a, b, c in itertools.product((1, 2, 3), repeat=3):
    g, Fp, Gp = saturated_gcd(F4, a, b, c)
    rows.append({"abc": (a, b, c), "deg_saturated_gcd": len(g) - 1, "degF": len(Fp) - 1, "degG": len(Gp) - 1})
out["F4_all_saturated_gcd_constant"] = all(r["deg_saturated_gcd"] == 0 for r in rows)
out["F4_rows"] = rows
F8 = GF(3, 0b1011)
beta = 2
g8, _, _ = saturated_gcd(F8, F8.mul(beta, beta), beta, beta)
out["F8_control_saturated_gcd"] = g8
# does t = beta+1 satisfy it?
val = 0
for i, co in enumerate(g8):
    val ^= F8.mul(co, F8.pw(beta ^ 1, i))
out["F8_control_t=beta+1_is_root"] = (val == 0)


# brute force control over F_16 and F_64 (F_4 = {0,1,w,w^2} embedded): search d, t
def brute(K, emb):
    hits = []
    for a, b, c in itertools.product((1, 2, 3), repeat=3):
        A_, B_, C_ = emb[a], emb[b], emb[c]
        for dd in range(2, K.q):
            for tt in range(2, K.q):
                if tt in (dd, K.mul(dd, dd)):
                    continue
                num = K.mul(K.pw(dd, 3), K.pw(dd ^ 1, 3))
                den = K.mul(K.pw(tt ^ dd, 3), K.pw(tt ^ K.mul(dd, dd), 2))
                if den == 0:
                    continue
                av = K.mul(num, K.inv(den))
                if av != A_:
                    continue
                bv = K.mul(K.mul(av, K.pw(tt, 5)), K.inv(K.mul(dd, dd)))
                cv = K.mul(K.mul(av, K.pw(tt ^ 1, 5)), K.inv(K.pw(dd ^ 1, 2)))
                if bv == B_ and cv == C_:
                    hits.append(((a, b, c), dd, tt))
    return hits


for m, poly in ((4, 0b10011), (6, 0b1000011)):
    K = GF(m, poly)
    wgen = next(x for x in range(2, K.q) if K.pw(x, (K.q - 1) // 3) != 1 or True)
    # an element of order 3: g^((q-1)/3) for a generator g
    gen = next(x for x in range(2, K.q) if all(K.pw(x, (K.q - 1) // p) != 1 for p in (3, 5, 7, 13) if (K.q - 1) % p == 0))
    w3 = K.pw(gen, (K.q - 1) // 3)
    emb = {1: 1, 2: w3, 3: K.mul(w3, w3)}  # 2 = w, 3 = w+1 = w^2 in F_4 = F_2[w]/(w^2+w+1)
    assert K.mul(w3, w3) == w3 ^ 1
    out["brute_F%d_hits" % K.q] = brute(K, emb)
json.dump(out, sys.stdout, indent=1, default=str)

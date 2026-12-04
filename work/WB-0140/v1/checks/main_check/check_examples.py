"""Main session's own check of the explicit theta points in the theta paper (05_theta): orders 13, 15, 7 (norm
identities and the values at R and iota R), and the order-4159 arithmetic. (main 84594201, Claude Opus 5.5 at
effort max, 3 Dec 2026)  usage: python -I -B check_examples.py"""
import json, sys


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


def pnorm(f):
    while f and f[-1] == 0:
        f = f[:-1]
    return f


def padd(*fs):
    n = max(len(f) for f in fs)
    r = [0] * n
    for f in fs:
        for i, c in enumerate(f):
            r[i] ^= c
    return pnorm(r)


def pmul(K, f, g):
    if not f or not g:
        return []
    r = [0] * (len(f) + len(g) - 1)
    for i, x in enumerate(f):
        for j, y in enumerate(g):
            r[i + j] ^= K.mul(x, y)
    return pnorm(r)


def ppow(K, f, n):
    r = [1]
    for _ in range(n):
        r = pmul(K, r, f)
    return r


def ev(K, f, x):
    r = 0
    for c in reversed(f):
        r = K.mul(r, x) ^ c
    return r


out = {}
# --- order 13: k = F_2[u,v]/(u^2+u+1, v^2+u^2 v+1) inside F_16 = F_2[g]/(g^4+g+1)
K = GF(4, 0b10011)
us = [e for e in range(2, 16) if K.mul(e, e) ^ e ^ 1 == 0]
res13 = []
for uu in us:
    for vv in range(16):
        if K.mul(vv, vv) ^ K.mul(K.mul(uu, uu), vv) ^ 1 != 0:
            continue
        u2 = K.mul(uu, uu)
        A = pnorm([u2, uu, K.mul(uu, vv) ^ 1, K.mul(uu, vv ^ 1), uu, K.mul(u2, vv), K.mul(uu, vv ^ 1)])
        # A = u(v+1)(X^6+X^3) + u^2 v X^5 + u X^4 + (uv+1)X^2 + uX + u^2: coefficients X^0..X^6
        A = [u2, uu, K.mul(uu, vv) ^ 1, K.mul(uu, vv ^ 1), uu, K.mul(u2, vv), K.mul(uu, vv ^ 1)]
        B = [1, 1, 0, uu, 1]
        fX = [0, 1, 0, 0, 0, 1]  # X^5 + X
        lhs = padd(pmul(K, A, A), pmul(K, [0, 0, 1], pmul(K, A, B)), pmul(K, fX, pmul(K, B, B)))
        rhs = ppow(K, [uu, 1], 13)
        on_curve = (K.mul(vv, vv) ^ K.mul(K.mul(uu, uu), vv)) == ev(K, fX, uu)
        FR = ev(K, A, uu) ^ K.mul(ev(K, B, uu), vv)
        FiR = ev(K, A, uu) ^ K.mul(ev(K, B, uu), vv ^ u2)
        res13.append({"norm_identity": lhs == rhs, "R_on_curve": on_curve, "F(R)": FR, "F(iota R)=u": FiR == uu})
out["order13"] = res13
out["order13_powers_of_2_mod_13"] = [pow(2, i, 13) for i in range(12)]
# --- order 15: k = F_2[z]/(z^3+z+1)
K8 = GF(3, 0b1011)
z = 2
z2 = K8.mul(z, z)
A = [z, z ^ 1, z2 ^ z, z2 ^ z ^ 1, z2 ^ z, 0, z2 ^ 1, z2 ^ z ^ 1]
B = [1, z ^ 1, z2, z2 ^ z, z2 ^ z ^ 1, 1]
fX = [0, 1, 0, z ^ 1, 0, 1]
lhs = padd(pmul(K8, A, A), pmul(K8, [0, 0, 1], pmul(K8, A, B)), pmul(K8, fX, pmul(K8, B, B)))
rhs = ppow(K8, [z2, 1], 15)
Rx, Ry = z2, z
out["order15"] = {"norm_identity": lhs == rhs,
                  "R_on_curve": (K8.mul(Ry, Ry) ^ K8.mul(K8.mul(Rx, Rx), Ry)) == ev(K8, fX, Rx),
                  "F(R)": ev(K8, A, Rx) ^ K8.mul(ev(K8, B, Rx), Ry),
                  "F(iota R)=z": (ev(K8, A, Rx) ^ K8.mul(ev(K8, B, Rx), Ry ^ K8.mul(Rx, Rx))) == z,
                  "r^4": K8.pw(Rx, 4)}
# --- order 7 over F_4: X^2 + X^3 (X+u) + (X+u)^2 f(X) = (X+1)^7, f = X^5+X^4+uX^3+u^2X^2+uX+u
K4 = GF(2, 0b111)
u_ = 2
u2_ = K4.mul(u_, u_)
f7 = [u_, u_, u2_, u_, 1, 1]
lhs = padd([0, 0, 1], pmul(K4, [0, 0, 0, 1], [u_, 1]), pmul(K4, ppow(K4, [u_, 1], 2), f7))
out["order7"] = {"norm_identity": lhs == ppow(K4, [1, 1], 7),
                 "R_on_curve": (K4.mul(u_, u_) ^ K4.mul(1, u_)) == ev(K4, f7, 1)}
# --- order 4159
tt = [2, 1]
for m in range(2, 8):
    tt.append(tt[-1] - 4 * tt[-2])
out["order4159"] = {"t": tt, "#J(F128)": 1 - tt[7] + 4 ** 7, "4*4159": 4 * 4159,
                    "4159_prime": all(4159 % p for p in range(2, 65)),
                    "2^2079": pow(2, 2079, 4159), "2^693": pow(2, 693, 4159), "2^297": pow(2, 297, 4159),
                    "2^189": pow(2, 189, 4159), "2079_factor_ok": 2079 == 27 * 7 * 11,
                    "weil_lower_over_4": (129 - 10 * 128 ** 0.5) / 4}
json.dump(out, sys.stdout, indent=1)

"""Main session's own checks of the integer claims in the Sections stage-2 theta paper (05_theta), written from the
paper's definitions, not from the run's programs (main 84594201, Claude Opus 5.5 at effort max, 3 Dec 2026).
usage: python -I -B check_integer_claims.py"""
from math import gcd
import itertools, sys, json

out = {}


def factor(n):
    f, p = {}, 2
    while p * p <= n:
        while n % p == 0:
            f[p] = f.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        f[n] = f.get(n, 0) + 1
    return f


def phi(n):
    r = n
    for p in factor(n):
        r = r // p * (p - 1)
    return r


def order(a, n):
    """multiplicative order of a mod n (gcd(a,n)=1), from the definition via phi's divisors"""
    s = phi(n)
    for p in factor(s):
        while s % p == 0 and pow(a, s // p, n) == 1:
            s //= p
    return s


# A. Primitive-root example: primes l = 19m+1, m = 2,4,...,36, and ord_l(2)
A = {}
for m in range(2, 37, 2):
    l = 19 * m + 1
    if factor(l) == {l: 1}:
        A[l] = order(2, l)
out["A_primes_and_orders"] = A
out["A_paper"] = {191: 95, 229: 76, 419: 418, 457: 76, 571: 114, 647: 323}
g = pow(2, 19, 419)
out["A_g"] = g
out["A_pairs"] = {k: pow(g, k, 419) for k in (0, 11, 19, 20, 9, 8)}
# all ordered pairs in H u {0} (H = <2^19, -1> mod 419) with difference 2
H419 = sorted({pow(g, k, 419) for k in range(22)} | {419 - pow(g, k, 419) for k in range(22)})
pts = [0] + H419
out["A_H_size"] = len(H419)
out["A_pairs_with_difference_2"] = [(a, b) for a in pts for b in pts if (a - b) % 419 == 2]

# B. Supersingular pencil, e = 19: odd n < 10 e^3 with M(M+1) <= 2(n-1), M = phi(n)/gcd(ord_n 2, e)
e = 19
B1 = []
for n in range(3, 10 * e ** 3, 2):
    s = order(2, n)
    M = phi(n) // gcd(s, e)
    if M * (M + 1) <= 2 * (n - 1):
        B1.append(n)
out["B_candidates"] = B1


def subgroup(gens, n):
    S = {1}
    frontier = [1]
    while frontier:
        x = frontier.pop()
        for gg in gens:
            y = x * gg % n
            if y not in S:
                S.add(y)
                frontier.append(y)
    return S


def packet_test(n):
    """Theta contains 0 and, in each coset of U = <2,-1> in (Z/n)^x, a full coset of H = <2^e,-1>.
    Normalize so H itself (in U) is chosen. Reject when some nonzero difference has >= 3 ordered
    representations among the chosen points. Return a surviving choice or None, and the node count."""
    units = [x for x in range(1, n) if gcd(x, n) == 1]
    U = subgroup([2, n - 1], n)
    H = subgroup([pow(2, e, n), n - 1], n)
    # cosets of U
    seen, Ucosets = set(), []
    for x in units:
        if x not in seen:
            c = sorted(x * u % n for u in U)
            seen.update(c)
            Ucosets.append(c)
    # within each U-coset, its H-cosets
    def hcosets(c):
        s2, res = set(), []
        for x in c:
            if x not in s2:
                hc = sorted(x * h % n for h in H)
                s2.update(hc)
                res.append(hc)
        return res
    first = [c for c in Ucosets if 1 in c][0]
    rest = [c for c in Ucosets if 1 not in c]
    options = [hcosets(c) for c in rest]
    nodes = [0]

    def ok(points):
        cnt = {}
        for a in points:
            for b in points:
                if a != b:
                    d = (a - b) % n
                    cnt[d] = cnt.get(d, 0) + 1
                    if cnt[d] > 2:
                        return False
        return True

    def rec(i, chosen):
        nodes[0] += 1
        if not ok(chosen):
            return None
        if i == len(options):
            return chosen
        for hc in options[i]:
            r = rec(i + 1, chosen + hc)
            if r is not None:
                return r
        return None

    start = [0] + sorted(H)  # H is the H-coset of 1 inside the first U-coset
    assert set(H) <= set(first)
    res = rec(0, start)
    return res, nodes[0], len(H), len(U), len(Ucosets)


B2 = {}
for n in B1:
    res, nodes, h, u, nu = packet_test(n)
    B2[n] = {"survives": res is not None, "nodes": nodes, "|H|": h, "|U|": u, "U-cosets": nu,
             "M": phi(n) // gcd(order(2, n), e)}
out["B_packet"] = B2


def J4(n):
    r = n ** 4
    for p in factor(n):
        r = r * (p ** 4 - 1) // p ** 4
    return r


surv = [n for n in B1 if B2[n]["survives"]]
out["B_survivors"] = surv
out["B_J4_bound"] = sum(J4(n) // B2[n]["M"] for n in surv)
two = {}
for l in surv:
    N = l * l - 1
    hl = sum(1 for a in range(l) if (a * a + 1) % l == 0)
    special, ordinary = N * hl // 8, N * (N - 2 - hl) // 8
    M = B2[l]["M"]
    two[l] = {"h": hl, "special": special, "ordinary": ordinary,
              "bound": ordinary // -(-M // 2) + (special // -(-M // 4) if special else 0)}
out["B_two_class"] = two
out["B_final"] = 4 ** 19 - 4 - sum(v["bound"] for v in two.values())


# D. Three-primary example: P(T) = T^4+T^3+2T+4; Res(P, T^20-1); P | T^20-1 in F_3[T]
def polymulmod(a, b, mod, p=None):
    """a, b coefficient lists low->high; reduce modulo monic 'mod'; optionally coefficients mod p"""
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] += x * y
    dm = len(mod) - 1
    for k in range(len(r) - 1, dm - 1, -1):
        c = r[k]
        if c:
            for j in range(dm + 1):
                r[k - dm + j] -= c * mod[j]
    r = r[:dm] + [0] * max(0, dm - len(r))
    if p:
        r = [x % p for x in r]
    return r


P = [4, 2, 0, 1, 1]  # 4 + 2T + 0T^2 + T^3 + T^4
# companion-matrix approach: det(1 - F^20) = prod over roots a of P of (1 - a^20) = Res(P, 1 - T^20) up to sign
# compute via the characteristic polynomial: build companion matrix of P and its 20th power, then det(I - C^20)
from fractions import Fraction


def matmul(A_, B_):
    return [[sum(A_[i][k] * B_[k][j] for k in range(len(B_))) for j in range(len(B_[0]))] for i in range(len(A_))]


def det(Mx):
    Mx = [[Fraction(x) for x in row] for row in Mx]
    n_ = len(Mx)
    d = Fraction(1)
    for c in range(n_):
        piv = next((r for r in range(c, n_) if Mx[r][c] != 0), None)
        if piv is None:
            return 0
        if piv != c:
            Mx[c], Mx[piv] = Mx[piv], Mx[c]
            d = -d
        d *= Mx[c][c]
        for r in range(c + 1, n_):
            f = Mx[r][c] / Mx[c][c]
            for k in range(c, n_):
                Mx[r][k] -= f * Mx[c][k]
    return d


Cm = [[0, 0, 0, -4], [1, 0, 0, -2], [0, 1, 0, 0], [0, 0, 1, -1]]  # companion, last column (-4,-2,0,-1)
Pw = [[int(i == j) for j in range(4)] for i in range(4)]
for _ in range(20):
    Pw = matmul(Pw, Cm)
D = det([[int(i == j) - Pw[i][j] for j in range(4)] for i in range(4)])
out["D_det"] = int(D)
out["D_det_factor"] = factor(int(D))
r = [1]
for _ in range(20):
    r = polymulmod(r, [0, 1], P, 3)
out["D_T20_mod_P_F3"] = r  # should be [1,0,0,0] (T^20 = 1 mod P over F_3)

# E. Size obstructions table: t_m, w_m recurrences; N; bound row
tt, ww = [2, 1], [2, -2]
for m in range(2, 10):
    tt.append(tt[-1] - 4 * tt[-2])
    ww.append(-2 * ww[-1] - 4 * ww[-2])
E = {}
for m in range(1, 10):
    Q = 4 ** m
    ee, hh = Q + 1 - tt[m], Q + 1 - ww[m]
    Nm = Q + 1 - tt[m] - ww[m]
    best = 1
    for rr, v in factor(ee * hh).items():
        if rr > 2 and order(2, rr) == rr - 1:
            best = max(best, rr ** min(4, v))
    E[m] = {"N": Nm, "bound": best, "e": ee, "h": hh}
out["E_table"] = E
out["E_paper_N"] = [6, 28, 60, 256, 996, 3976, 16764, 66016, 260340]
out["E_paper_bound"] = [1, 9, 19, 13, 1, 81, 1, 13, 361]


# F. Rank-one count: #{a in F_q^x : Tr(a^{-3}) = 0} = (q + S_m)/2 - 1, S_m = 0 (m odd), -2(-2)^{m/2} (m even)
def gf_mul(a, b, m, poly):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if a >> m:
            a ^= poly
    return r


IRRED = {1: 0b11, 2: 0b111, 3: 0b1011, 4: 0b10011, 5: 0b100101, 6: 0b1000011, 7: 0b10000011, 8: 0b100011011}
F = {}
for m, poly in IRRED.items():
    q = 2 ** m

    def pw(a, k):
        r_ = 1
        while k:
            if k & 1:
                r_ = gf_mul(r_, a, m, poly)
            a = gf_mul(a, a, m, poly)
            k >>= 1
        return r_

    def tr(a):
        s_, x = 0, a
        for _ in range(m):
            s_ ^= x
            x = gf_mul(x, x, m, poly)
        return s_

    plus = sum(1 for a in range(1, q) if tr(pw(pw(a, q - 2), 3)) == 0)
    Sm = 0 if m % 2 else -2 * (-2) ** (m // 2)
    F[m] = {"plus": plus, "minus": q - 1 - plus, "formula_plus": (q + Sm) // 2 - 1, "formula_minus": (q - Sm) // 2}
out["F_rankone_counts"] = F

json.dump(out, sys.stdout, indent=1, default=str)

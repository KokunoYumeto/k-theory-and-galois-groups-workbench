r"""Independent checks of the finite claims of "Boundary K-theory of semilocal adele spaces, after Connes and Consani" (written from the statements by
Claude Opus 5.5 at effort max, fork 2, 1 December 2026; none of the run's programs was used). Exact integer arithmetic.
usage: python -I -B fork2_semilocal_check.py"""
import itertools
import random
import sys
from fractions import Fraction as Fr
from math import gcd, prod

sys.stdout.reconfigure(encoding="utf-8")
random.seed(20261201)
N = [0]


def ok(name, cond):
    N[0] += 1
    print(("PASS " if cond else "FAIL ") + name, flush=True)
    assert cond, name


def lcm(*xs):
    out = 1
    for x in xs:
        out = out * x // gcd(out, x)
    return out


def units(m):
    return [a for a in range(m) if gcd(a, m) == 1] if m > 1 else [0]


def order(a, m):
    if m == 1:
        return 1
    k, x = 1, a % m
    while x != 1:
        x = x * a % m
        k += 1
    return k


def v(q, n):
    k = 0
    while n % q == 0:
        n //= q
        k += 1
    return k


class Level:
    """finite congruence level of K_P: P a list of primes, e the exponents"""

    def __init__(self, P, e):
        self.P, self.mod = list(P), [q ** k for q, k in zip(P, e)]
        self.K = list(itertools.product(*[units(m) for m in self.mod]))
        self.neg = {c: tuple((-x) % m for x, m in zip(c, self.mod)) for c in self.K}
        # the sign transversal from one odd prime modulo that prime, or residues mod 4
        odd = [i for i, q in enumerate(self.P) if q != 2]
        if odd:
            i, q = odd[0], self.P[odd[0]]
            self.T = [c for c in self.K if c[i] % q <= (q - 1) // 2]
        else:
            self.T = [c for c in self.K if c[0] % 4 == 1]
        assert len(self.T) * 2 == len(self.K) and all(self.neg[c] not in set(self.T) for c in self.T)

    def drop(self, c, i):
        return c[:i] + c[i + 1:]

    def Y(self, i):
        return list(itertools.product(*[units(m) for j, m in enumerate(self.mod) if j != i]))

    def mulp(self, b, i, inverse=False):
        ms = [m for j, m in enumerate(self.mod) if j != i]
        p = self.P[i]
        return tuple(x * (pow(p, -1, m) if inverse else p) % m if m > 1 else 0 for x, m in zip(b, ms))

    def orbits(self, i):
        """classes of Y_p under multiplication by p: dict point -> orbit number, list of orbit lengths"""
        num, lens = {}, []
        for b in self.Y(i):
            if b in num:
                continue
            k, x = 0, b
            while x not in num:
                num[x] = len(lens)
                x = self.mulp(x, i)
                k += 1
            lens.append(k)
        return num, lens


def smith(M):
    """nonzero Smith factors of an integer matrix (list of rows), by elimination"""
    M = [list(r) for r in M if any(r)]
    out = []
    while M and M[0]:
        best = None
        for i, r in enumerate(M):
            for j, x in enumerate(r):
                if x and (best is None or abs(x) < best[0]):
                    best = (abs(x), i, j)
                    if best[0] == 1:
                        break
            if best and best[0] == 1:
                break
        if best is None:
            break
        _, i, j = best
        while True:
            piv = M[i][j]
            done = True
            for a in range(len(M)):
                if a != i and M[a][j]:
                    f = M[a][j] // piv
                    if f:
                        Mi = M[i]
                        M[a] = [x - f * y for x, y in zip(M[a], Mi)]
                    if M[a][j]:
                        done = False
                        i = a
                        break
            if not done:
                continue
            for b in range(len(M[i])):
                if b != j and M[i][b]:
                    f = M[i][b] // piv
                    if f:
                        for r in M:
                            if r[j]:
                                r[b] -= f * r[j]
                    if M[i][b]:
                        done = False
                        j = b
                        break
            if done:
                # divisibility
                bad = None
                for a in range(len(M)):
                    if a != i and any(x % piv for x in M[a]):
                        bad = a
                        break
                if bad is None:
                    break
                M[i] = [x + y for x, y in zip(M[i], M[bad])]
        out.append(abs(M[i][j]))
        M = [[x for b, x in enumerate(r) if b != j] for a, r in enumerate(M) if a != i]
        M = [r for r in M if any(r)]
    return sorted(out)


# 1. Theorem 5.2: index and denominators against finite levels
def formula(p, Q):
    d = {q: (order(p, 4) if q == 2 else order(p, q)) for q in Q}
    c = {q: v(q, p ** d[q] - 1) for q in Q}
    b = {q: v(q, d[q]) for q in Q}
    ds = lcm(*[d[q] for q in Q]) if Q else 1
    for q in Q:
        while ds % q == 0:
            ds //= q
    num = prod((q - 1) * Fr(q) ** (c[q] - b[q] - 1) for q in Q)
    return Fr(num, ds), ds, d, c, b


good = True
cnt = 0
for p in (2, 3, 5, 7, 11):
    for r in (0, 1, 2, 3):
        for Q in itertools.combinations([q for q in (2, 3, 5, 7) if q != p], r):
            idx, ds, d, c, b = formula(p, Q)
            # two large levels
            for extra in (1, 2):
                m = {q: c[q] + extra + max([0] + [v(q, d[r2]) for r2 in Q]) for q in Q}
                size = prod((q - 1) * q ** (m[q] - 1) for q in Q)
                L = lcm(*[order(p, q ** m[q]) for q in Q]) if Q else 1
                good &= Fr(size, L) == idx and idx.denominator == 1
                good &= L == ds * prod(q ** (m[q] - c[q] + b[q]) for q in Q)
                for q in Q:
                    for k in range(1 if q != 2 else 2, m[q] + 1):
                        good &= order(p, q ** k) == d[q] * q ** max(0, k - c[q])
            cnt += 1
ok("Theorem 5.2: index, order formula and denominators, %d pairs (p, Q)" % cnt, good)
ok("the orbit numbers 2, 8, 4 and the denominators of P = {2, 3, 5}", [formula(p, [q for q in (2, 3, 5) if q != p])[0] for p in (2, 3, 5)] == [2, 8, 4]
   and [formula(p, [q for q in (2, 3, 5) if q != p])[1] for p in (2, 3, 5)] == [4, 1, 1])


# 2. the matrix D at a finite level
def Dmatrix(lv):
    cols = []
    for i, p in enumerate(lv.P):
        num, lens = lv.orbits(i)
        for w in range(len(lens)):
            cols.append([(num[lv.drop(c, i)] == w) - (num[lv.drop(lv.neg[c], i)] == w) for c in lv.T])
    return [list(r) for r in zip(*cols)]


lv = Level([2, 3, 5], [4, 1, 1])
D = Dmatrix(lv)
S = smith(D)
ok("P = {2, 3, 5}: D is 32 x 14 with Smith factors 1, 1, 1, 1, 1, 2, 4", len(D) == 32 and len(D[0]) == 14 and S == [1, 1, 1, 1, 1, 2, 4])
lv2 = Level([2, 3, 5], [5, 2, 1])
D2 = Dmatrix(lv2)
ok("the same at the level 32, 9, 5: 96 rows, 14 columns, the same factors", len(D2[0]) == 14 and smith(D2) == S)

# the row lattice of the proof
rows = set()
for r in D:
    rows.add(tuple(r))
E = []
s_ = (1, -1, -1, 1)
for j in range(4):
    for sg in (1, -1):
        a = [1, 0, 0, 0, 0, 0, 0]
        a[1 + j] = sg
        E.append(a[:5] + [s_[j], 0])
        E.append(a[:5] + [0, -s_[j]])
ok("the sixteen rows of the proof generate a lattice with Smith factors 1^5, 2, 4", smith(E) == [1, 1, 1, 1, 1, 2, 4])


# 3. the presentation B_P at finite levels: kernel rank, torsion, and the six-term count
def Bmatrix(lv):
    """columns = point masses of the M_p; rows = C(T) and then the M_p"""
    T = {c: k for k, c in enumerate(lv.T)}
    Ys = [lv.Y(i) for i in range(len(lv.P))]
    off, o = [], len(T)
    for Y in Ys:
        off.append(o)
        o += len(Y)
    cols = []
    for i, Y in enumerate(Ys):
        pos = {b: k for k, b in enumerate(Y)}
        for b in Y:
            col = [0] * o
            for c, k in T.items():
                col[k] += (lv.drop(c, i) == b) - (lv.drop(lv.neg[c], i) == b)
            col[off[i] + pos[b]] += 1
            # (sigma f)(y) = f(p^{-1} y): the point mass at b goes to the point mass at p b
            col[off[i] + pos[lv.mulp(b, i)]] -= 1
            cols.append(col)
    return [list(r) for r in zip(*cols)]


res = []
for P, e in (([3], [1]), ([5], [1]), ([2], [2]), ([2, 3], [3, 1]), ([2, 5], [4, 1]), ([3, 5], [1, 1]), ([2, 7], [4, 1]), ([2, 3, 5], [4, 1, 1])):
    lv = Level(P, e)
    D = Dmatrix(lv)
    nD = len(D[0])
    sD = smith(D)
    B = Bmatrix(lv)
    sB = smith(B)
    kerD, kerB = nD - len(sD), len(B[0]) - len(sB)
    res.append((P, e, kerD, kerB, [x for x in sD if x > 1], [x for x in sB if x > 1]))
    print("   ", P, e, "ker D", kerD, "ker B", kerB, "torsion coker D", [x for x in sD if x > 1], "torsion coker B at this level", [x for x in sB if x > 1])
ok("ker B_P and ker D have the same rank at eight levels", all(a == b for _, _, a, b, _, _ in res))


# ---------------------------------------------------------------------------------------------------------------------------------
# The added section: the structure of K_1(N_P)
def sub(a, b):
    return {k: a.get(k, 0) - b.get(k, 0) for k in set(a) | set(b)}


def gfun(lv, i, y):
    """g_{y,U} at the level lv: the value l - 1 - k at p^k y; and the orbit length l"""
    pts, x = [], y
    while True:
        pts.append(x)
        x = lv.mulp(x, i)
        if x == y:
            break
    l = len(pts)
    return {b: l - 1 - k for k, b in enumerate(pts)}, l


def negb(lv, i, b):
    ms = [m for j, m in enumerate(lv.mod) if j != i]
    return tuple((-x) % m if m > 1 else 0 for x, m in zip(b, ms))


# 4. Lemma 7.1 (the norm relation) and the even part: (1 - sigma) g = l delta_y - 1_{yH}; g_{-y}(-b) = g_y(b)
good = True
for P, e in (([2, 3], [4, 2]), ([2, 5], [4, 1]), ([3, 5], [2, 1]), ([2, 3, 5], [4, 1, 1]), ([2, 7], [4, 1])):
    lv = Level(P, e)
    for i in range(len(P)):
        num, lens = lv.orbits(i)
        for y in random.sample(lv.Y(i), min(6, len(lv.Y(i)))):
            g, l = gfun(lv, i, y)
            # (1 - sigma) g at b: g(b) - g(p^{-1} b)
            for b in g:
                val = g[b] - g[lv.mulp(b, i, True)]
                want = (l if b == y else 0) - 1
                good &= val == want
            g2, l2 = gfun(lv, i, negb(lv, i, y))
            good &= l2 == l and all(g2[negb(lv, i, b)] == x for b, x in g.items())
            # odd difference: +-l/2 on an orbit with -1 in H, else g on the orbit
            if num[negb(lv, i, y)] == num[y]:
                good &= l % 2 == 0 and all(abs(g[b] - g[negb(lv, i, b)]) == l // 2 for b in g)
ok("the norm relation, the sign symmetry of g, and the value +-l/2 of the odd difference when -1 is in H_p", good)


# 5. -1 in H_p iff 2 is not in Q and the orders of p modulo the q in Q have the same positive 2-adic valuation
def minus_in_H(p, Q):
    """decided at a finite level: -1 in the group generated by p modulo prod q^k (k = 3, or 5 for 2)"""
    ms = [q ** (5 if q == 2 else 3) for q in Q]
    x = [1] * len(ms)
    n = lcm(*[order(p, m) for m in ms])
    tgt = [m - 1 for m in ms]
    for _ in range(n):
        if x == tgt:
            return True
        x = [a * p % m for a, m in zip(x, ms)]
    return False


good = True
tested = 0
for p in (2, 3, 5, 7, 11, 13):
    for r in (1, 2):
        for Q in itertools.combinations([q for q in (2, 3, 5, 7, 11) if q != p], r):
            crit = 2 not in Q and len({v(2, order(p, q)) for q in Q}) == 1 and v(2, order(p, Q[0])) > 0
            good &= minus_in_H(p, Q) == crit
            tested += 1
ok("the criterion for -1 in H_p, %d pairs" % tested, good)


# 6. the odd cokernel at finite levels
def odd_cokernel(lv):
    """Smith factors > 1 and free rank of coker(oplus M_p^odd -> L^odd + oplus M_p^odd) at a finite level"""
    T = {c: k for k, c in enumerate(lv.T)}
    pos, off, o = [], [], len(T)
    for i in range(len(lv.P)):
        reps = {}
        for b in lv.Y(i):
            nb = negb(lv, i, b)
            if nb not in reps and b not in reps:
                reps[b] = len(reps)
        pos.append(reps)
        off.append(o)
        o += len(reps)
    cols = []
    for i in range(len(lv.P)):
        reps = pos[i]

        def put(col, b, x):
            if b in reps:
                col[off[i] + reps[b]] += x
            else:
                col[off[i] + reps[negb(lv, i, b)]] -= x
        for y in reps:
            col = [0] * o
            for c, k in T.items():
                b = lv.drop(c, i)
                col[k] += (b == y) - (b == negb(lv, i, y))
            put(col, y, 1)
            put(col, lv.mulp(y, i), -1)
            cols.append(col)
    S = smith([list(r) for r in zip(*cols)])
    return [x for x in S if x > 1], o - len(S)


want = {(2, 3): [2], (3, 5): [2], (2, 7): [2], (2, 3, 5): [2, 4], (2, 5): [2]}
good = True
for P, levels in (((2, 3), [[3, 1], [4, 1], [4, 2]]), ((3, 5), [[1, 1], [2, 1]]), ((2, 7), [[4, 1], [5, 1]]), ((2, 3, 5), [[4, 1, 1]]), ((2, 5), [[3, 1], [4, 1]])):
    for e in levels:
        t, fr = odd_cokernel(Level(list(P), e))
        print("    odd cokernel", P, e, "torsion", t, "free rank", fr)
        good &= t == want[P]
ok("torsion of the odd cokernel: Z/2 for {2,3}, {3,5}, {2,5}, {2,7}; Z/2 + Z/4 for {2,3,5}", good)


# 7. the pairing formula (*): Phi(cw) - Phi(c) = - sum_p <phi_p(pr_p c), pr_p w> mod Z
def dlog(lv, i, h):
    x, k = lv.mulp(tuple(1 if m > 1 else 0 for j, m in enumerate(lv.mod) if j != i), i, True), -1
    one = tuple(1 if m > 1 else 0 for j, m in enumerate(lv.mod) if j != i)
    x, k = one, 0
    while x != h:
        x = lv.mulp(x, i)
        k += 1
        assert k < 10 ** 6
    return k


def Phi(lv, data):
    """data: list over p of dict orbit-representative y -> r; Phi = sum r j_p(g_y - g_{-y}) as a function on K"""
    tabs = []
    for i, d in enumerate(data):
        tab = {}
        for y, r in d.items():
            g, l = gfun(lv, i, y)
            g2, _ = gfun(lv, i, negb(lv, i, y))
            for b, x in g.items():
                tab[b] = tab.get(b, 0) + r * x
            for b, x in g2.items():
                tab[b] = tab.get(b, 0) - r * x
        tabs.append(tab)
    return {c: sum(tabs[i].get(lv.drop(c, i), 0) for i in range(len(lv.P))) for c in lv.K}


def phival(lv, data, i, c):
    """phi_p(pr_p c): r at the class of y, -r at the class of -y"""
    if not hasattr(lv, "nums"):
        lv.nums = [lv.orbits(k)[0] for k in range(len(lv.P))]
    num = lv.nums[i]
    b = lv.drop(c, i)
    tot = Fr(0)
    for y, r in data[i].items():
        if num[b] == num[y]:
            tot += r
        if num[b] == num[negb(lv, i, y)]:
            tot -= r
    return tot


def mulK(lv, c, w):
    return tuple(a * b % m for a, b, m in zip(c, w, lv.mod))


good = True
for P, e, e0 in (([2, 3, 5], [5, 2, 1], [4, 1, 1]), ([2, 3], [6, 2], [3, 1]), ([2, 7], [5, 1], [4, 1]), ([2, 7, 11], [3, 2, 1], [3, 1, 1])):
    lv = Level(P, e)
    W = [c for c in lv.K if all(a % q ** k == 1 % q ** k for a, q, k in zip(c, P, e0))]
    data = []
    for i, pp in enumerate(P):
        num, lens = lv.orbits(i)
        d, seen = {}, set()
        for b in lv.Y(i):
            if num[b] in seen or num[negb(lv, i, b)] in seen or num[b] == num[negb(lv, i, b)]:
                continue
            seen.add(num[b])
            d[b] = Fr(random.randint(1, 60), lens[num[b]])
        data.append(d)
    F = Phi(lv, data)
    for _ in range(150):
        c, w = random.choice(lv.K), random.choice(W)
        lhs = F[mulK(lv, c, w)] - F[c]
        rhs = -sum((phival(lv, data, i, c) * dlog(lv, i, lv.drop(w, i)) for i in range(len(P))), Fr(0))
        good &= (lhs - rhs).denominator == 1
ok("the pairing formula at 600 random points (four prime sets)", good)


# 8. q-adic logarithms: discrete logarithms in W against log_q(w_q)/log_q(p)
def qlog(q, a, prec):
    """Iwasawa logarithm of an integer unit a modulo q^prec (as a rational approximated integer)"""
    n = (q - 1) * (2 if q == 2 else 1)
    x = pow(a, n, q ** (2 * prec + 8)) - 1
    tot, k, term = Fr(0), 1, x
    mod = q ** (2 * prec + 8)
    while k < 4 * prec + 20:
        tot += Fr((-1) ** (k + 1) * term, k)
        term = term * x
        k += 1
        if v(q, term) > 3 * prec + 12 if term else True:
            break
    return tot / n


def vq(q, f):
    return 10 ** 9 if f == 0 else v(q, f.numerator) - v(q, f.denominator)


good = True
for p, q, k in ((2, 7, 4), (11, 7, 4), (3, 5, 4), (2, 5, 4), (5, 3, 5), (3, 2, 8), (5, 2, 8), (7, 2, 8), (2, 3, 5)):
    m = q ** k
    l = order(p, m)
    c = v(q, p ** (order(p, 4) if q == 2 else order(p, q)) - 1)
    lp = qlog(q, p, k)
    for w in (1 + (4 * q if q == 2 else q), 1 + 3 * (8 if q == 2 else q)):
        x, j = 1, 0
        while x != w % m and j < l:
            x = x * p % m
            j += 1
        if j == l:
            continue
        # l has q-part q^(k-c) times that of d: j is determined modulo it
        good &= vq(q, qlog(q, w, k) - j * lp) >= k
ok("log_q(w) = j log_q(p) modulo q^k when w = p^j modulo q^k", good)

# 9. independence of the odd functions and the criterion for three primes
def odd_columns(lv, skip=None):
    cols = []
    for i, pp in enumerate(lv.P):
        if pp == skip:
            continue
        num, lens = lv.orbits(i)
        seen = set()
        for b in lv.Y(i):
            a, n2 = num[b], num[negb(lv, i, b)]
            if a == n2 or a in seen or n2 in seen:
                continue
            seen.add(a)
            cols.append([(num[lv.drop(c, i)] == a) - (num[lv.drop(c, i)] == n2) for c in lv.T])
    return cols


def rank(M, pr=1000003):
    M = [[x % pr for x in r] for r in M]
    rk, rows = 0, M
    ncol = len(M[0]) if M else 0
    for j in range(ncol):
        piv = next((i for i in range(rk, len(rows)) if rows[i][j]), None)
        if piv is None:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        inv = pow(rows[rk][j], -1, pr)
        rows[rk] = [x * inv % pr for x in rows[rk]]
        for i in range(len(rows)):
            if i != rk and rows[i][j]:
                f = rows[i][j]
                rows[i] = [(x - f * y) % pr for x, y in zip(rows[i], rows[rk])]
        rk += 1
    return rk


def closure_has_minus_one(q, gens):
    m = q ** (4 if q == 2 else 2)
    S, todo = {1}, [1]
    while todo:
        x = todo.pop()
        for g in gens:
            y = x * g % m
            if y not in S:
                S.add(y)
                todo.append(y)
    return m - 1 in S


good = True
res = []
def good_level(P):
    """the smallest level (at most 6000 points) at which all orbit numbers are those of the index formula"""
    best = None
    for e in itertools.product(range(1, 7), range(1, 4), range(1, 3)):
        if P[0] == 2 and e[0] < 3:
            continue
        size = prod((q - 1) * q ** (k - 1) for q, k in zip(P, e))
        if size > 6000 or (best and size >= best[0]):
            continue
        lv = Level(list(P), e)
        if all(len(lv.orbits(i)[1]) == formula(P[i], [q for q in P if q != P[i]])[0] for i in range(3)):
            best = (size, e)
    return best[1] if best else None


for P in ((2, 3, 5), (2, 3, 7), (2, 5, 7), (3, 5, 7), (2, 7, 11), (2, 3, 11), (2, 3, 13), (3, 7, 11), (2, 7, 23), (3, 5, 11), (2, 5, 11)):
    e = good_level(P)
    if e is None:
        print("    no small level for", P)
        continue
    lv = Level(list(P), e)
    for q in P:
        cols = odd_columns(lv, skip=q)
        indep = (not cols) or rank(cols) == len(cols)
        crit = closure_has_minus_one(q, [x for x in P if x != q])
        res.append((P, q, indep))
        good &= indep == crit
print("    independent except:", [(P, q) for P, q, i in res if not i])
ok("three primes: the odd functions of the primes other than q are independent iff -1 is in the closure of <P - q> in Z_q^*, %d cases" % len(res), good and any(not i for _, _, i in res))
cols = odd_columns(Level([2, 3, 5], [4, 1, 1]))
ok("P = {2, 3, 5}: all seven odd functions are independent", len(cols) == 7 and rank(cols) == 7)

# 10. P = {2, 7, 11}, q = 7: elements divisible by 7 and by 49 modulo functions of a fixed level
lv = Level([2, 7, 11], [3, 3, 1])
leg = {x: (1 if pow(x, 3, 7) == 1 else -1) for x in range(1, 7)}
W = [(1, w, 1) for w in range(1, 343, 7)]
l2, l11 = qlog(7, 2, 4), qlog(7, 11, 4)


def leg_data(x, y):
    """phi_2 = x chi_7, phi_11 = y chi_7 as values at orbit representatives"""
    data = []
    for i, r in ((0, x), (1, None), (2, y)):
        d = {}
        if r is not None:
            num, lens = lv.orbits(i)
            seen = set()
            for b in lv.Y(i):
                if num[b] in seen or num[negb(lv, i, b)] in seen:
                    continue
                seen.add(num[b])
                c7 = b[0] if i == 0 else b[1]
                d[b] = r * leg[c7 % 7]
        data.append(d)
    return data


def in_level(x, y, trials=250):
    F = Phi(lv, leg_data(x, y))
    for _ in range(trials):
        c, w = random.choice(lv.K), random.choice(W)
        if (F[mulK(lv, c, w)] - F[c]).denominator != 1:
            return False
    return True


# 7-adic condition x/log 2 + y/log 11 in 7^{-1} Z_7, with v(log) = 1: x log 11 + y log 2 in 7^{1} Z_7
good = True
tab = []
for m in (1, 2):
    for n in range(0, 7 ** m):
        x, y = Fr(n, 7 ** m), Fr(1, 7 ** m)
        cond = vq(7, x * l11 + y * l2) >= 1
        tab.append((m, n, cond))
    sols = [n for mm, n, c in tab if mm == m and c]
    good &= len(sols) == 1
    print("    m =", m, "x =", sols, "/", 7 ** m)
    good &= in_level(Fr(sols[0], 7 ** m), Fr(1, 7 ** m))
    for n in random.sample([n for mm, n, c in tab if mm == m and not c], 3):
        good &= not in_level(Fr(n, 7 ** m), Fr(1, 7 ** m))
ok("P = {2, 7, 11}: exactly one residue n modulo 7^m makes (n chi_7, chi_7)/7^m a class over a fixed level (m = 1, 2), as x log 11 + y log 2 predicts", good)
print(N[0], "checks")

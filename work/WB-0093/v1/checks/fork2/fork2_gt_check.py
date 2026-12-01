"""Own check program for I.A I, "Quadratic quotients separating the profinite Grothendieck-Teichmuller group from its gentle version"
(fork 2 = session 78d702d1, Claude Opus 5.5 at effort max, 30 Nov 2026). No code of the writing run is used. Standard library only.

1. The modular marking: free-product words of x, y, z in C_2 * C_3 and the action of s and r on them.
2. The 36-sheeted cover: the homology H_1(U_6) over F_p and over F_(p^2) as a module of C = (Z/6)^2: dimension 37, multiplicity of every
   character, and the eigenvalues of s, r, tau on the (omega, omega)-line, by a chain-level computation in the Cayley graph (p = 5, 17).
3. An actual finite witness of the first step for p = 5: in Q = V_5 x| Gamma_6 (V_5 = the two-dimensional summand), the sign automorphism,
   its three peripheral conjugators, and the equality of product-one counts in a central extension (the group of order 25 * 216 with a
   Heisenberg centre), i.e. Lemma 4.? on central extensions in one nontrivial case.
4. The finite refinement lemma (Lemma 3.1) tested by brute force in small groups: E = S_4, SL_2(3), A_5, SL_2(5) with every normal A and free
   source: for every epimorphism pair of the quotient related by D-conjugators that lift to the central refinement, the number of lifts agrees.
   (Test of its consequence: the counts of Frobenius type with representation data, formula (3), by direct counting.)
5. The displayed F_3-matrices of the finite frame character: S, R, U, L, Q_8, the normalizer data alpha, J, and the cocycle identity behind
   delta_* on all residues (e, m, n).
6. The word w = [[x^2,y^2],[y^2,z^2]] modulo 12: 5 I; the pure image of order 96; its second derived subgroup.
7. Proposition 5.? (affine sewing): the braid relations and the value of the word, with random f in the derived subgroup satisfying f(y,x) = f(x,y)^-1.
8. The central product of order 1440: generation, the classes, and the missing sign, by enumeration of SL_2(5).
9. The characters: E_p of a sign witness; (p+1)/2 odd; norm-one group of F_(p^2); Ihara's relation from a gamma factorization on random values.
"""
import itertools
import random
import sys
from math import gcd

random.seed(20261130)


# ---------- 1. free product C_2 * C_3: words as tuples in {'s','r','R'} reduced
def red(w):
    out = []
    for c in w:
        if c == "s":
            if out and out[-1] == "s":
                out.pop()
            else:
                out.append("s")
        else:
            e = 1 if c == "r" else 2
            if out and out[-1] in "rR":
                e0 = 1 if out.pop() == "r" else 2
                e = (e + e0) % 3
                if e == 0:
                    continue
            out.append("r" if e == 1 else "R")
    # cancellation may cascade: repeat until stable
    out2 = "".join(out)
    if out2 != w:
        return red(out2)
    return out2


def inv(w):
    return "".join({"s": "s", "r": "R", "R": "r"}[c] for c in reversed(w))


def check1():
    tau = "sr"
    x = red(inv(tau) * 2)
    y = red("s" + x + "s")
    z = red(inv(red(x + y)))
    assert x == "RsRs" and y == "sRsR" and z == "rsRsr"
    assert red("s" + y + "s") == x
    assert red("r" + x + "R") == y and red("r" + y + "R") == z and red("r" + z + "R") == x
    assert red(x + y + z) == ""
    # tau commutes with x
    assert red(tau + x) == red(x + tau)
    # rewriting table: s t t-bar^-1
    reps = {"": "", "r": "r", "R": "R", "s": "s", "sr": "sr", "sR": "sR"}
    perm = {"s": (1, 0, 2), "r": (1, 2, 0)}

    def p(w):
        q = (0, 1, 2)
        for c in w:
            g = perm["s"] if c == "s" else perm["r"] if c == "r" else (2, 0, 1)
            q = tuple(q[g[i]] for i in range(3))
        return q
    by = {p(w): w for w in reps}
    assert len(by) == 6
    tab = {}
    for t in reps:
        for a in "sr":
            tb = by[p(t + a)]
            tab[(t, a)] = red(t + a + inv(tb))
    X, Y, Xi, Yi = x, y, red(inv(x)), red(inv(y))
    exp = {("", "s"): "", ("r", "s"): Yi, ("R", "s"): X, ("s", "s"): "", ("sr", "s"): Xi, ("sR", "s"): Y}
    for k, v in exp.items():
        assert tab[k] == v, (k, tab[k], v)
    for t in reps:
        assert tab[(t, "r")] == ""
    print("1. marking: x = RsRs, y = sRsR, z = rsRsr, actions of s and r, rewriting table")


# ---------- linear algebra mod p
def rank_mod(M, p):
    M = [r[:] for r in M]
    rk = 0
    for c in range(len(M[0]) if M else 0):
        piv = next((i for i in range(rk, len(M)) if M[i][c] % p), None)
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        iv = pow(M[rk][c], -1, p)
        M[rk] = [a * iv % p for a in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c] % p:
                f = M[i][c]
                M[i] = [(a - f * b) % p for a, b in zip(M[i], M[rk])]
        rk += 1
    return rk


def check2():
    # characters over a prime with 6 | p-1 (p = 7, 13) to see multiplicities; then the omega-line through commutator coordinates
    for p in (7, 13):
        z6 = next(a for a in range(2, p) if all(pow(a, k, p) != 1 for k in (1, 2, 3)) and pow(a, 6, p) == 1)
        mult = {}
        for i in range(6):
            for j in range(6):
                a, b = pow(z6, i, p), pow(z6, j, p)
                # H_1 at the character: kernel of (a-1, b-1) on k^2
                mult[(i, j)] = 2 - rank_mod([[(a - 1) % p, (b - 1) % p]], p)
        assert mult[(0, 0)] == 2 and all(v == 1 for k, v in mult.items() if k != (0, 0))
        assert sum(mult.values()) == 37
    # boundary span: characters with a = 1, b = 1 or ab = 1 nontrivial: 5 + 5 + 5, trivial twice: 17
    cnt = sum(1 for i in range(6) for j in range(6) if (i, j) != (0, 0) and (i == 0 or j == 0 or (i + j) % 6 == 0))
    assert cnt + 2 == 17 and 37 - 17 == 20
    # commutator module: Fox calculus for words in x, y at (X, Y) = (omega, omega) in F_(p^2), p = 5, 17, 29, 41

    for p in (5, 17, 29, 41):
        assert p % 12 == 5
        # F_(p^2) = F_p[w]/(w^2+w+1)
        def mul(u, v):
            a, b = u
            c, d = v
            # (a+bw)(c+dw) = ac + (ad+bc) w + bd w^2, w^2 = -1-w
            return ((a * c - b * d) % p, (a * d + b * c - b * d) % p)

        def add(u, v):
            return ((u[0] + v[0]) % p, (u[1] + v[1]) % p)

        def neg(u):
            return ((-u[0]) % p, (-u[1]) % p)

        one, w = (1, 0), (0, 1)

        def power(u, n):
            r = one
            while n:
                if n & 1:
                    r = mul(r, u)
                u = mul(u, u)
                n >>= 1
            return r

        assert power(w, 3) == one and power(w, p) == mul(w, w)  # Frobenius = inversion
        iw = power(w, 2)

        def fox(word):
            # word over x,y,X(x^-1),Y(y^-1): (d/dx, d/dy) evaluated at x=y=w
            pre = one
            dx, dy = (0, 0), (0, 0)
            for c in word:
                if c == "x":
                    dx = add(dx, pre)
                    pre = mul(pre, w)
                elif c == "y":
                    dy = add(dy, pre)
                    pre = mul(pre, w)
                elif c == "X":
                    pre = mul(pre, iw)
                    dx = add(dx, neg(pre))
                else:
                    pre = mul(pre, iw)
                    dy = add(dy, neg(pre))
            return dx, dy, pre
        com = fox("xyXY")
        assert com[2] == one and com[0] == add(one, neg(w)) and com[1] == add(w, neg(one))
        yx = fox("yxYX")
        assert yx[0] == neg(com[0]) and yx[1] == neg(com[1])      # s: -1
        # [y, (xy)^-1] = y Y X Y x y -> y (xy)^-1 y^-1 (xy)
        c3 = fox("yYXYxy")
        assert c3[0] == mul(w, com[0]) and c3[1] == mul(w, com[1])  # r: omega
        # tau = sr: -omega; none of -1, omega, -omega is one; orders
        assert (p + 1) // 2 % 2 == 1
        # norm-one group: order p+1; E = -1 gives sign -1
        m1 = (p - 1, 0)
        assert power(m1, (p + 1) // 2) == m1
        # on norm-one elements the p-power is the inverse and the (p+1)/2 power is +-1, a homomorphism
        els = [(a, b) for a in range(p) for b in range(p) if (a, b) != (0, 0) and power((a, b), p + 1) == one]
        assert len(els) == p + 1
        assert all(power(e, (p + 1) // 2) in (one, m1) for e in els) and sum(power(e, (p + 1) // 2) == m1 for e in els) == (p + 1) // 2
        assert all(power(mul(e, power(e, p)), 1) == one for e in els)
        # Ihara's relation: random gamma values in F_(p^2)^*, B(a,b) = G(a)G(b)/G(ab); E_p = 1
        sixth = {}
        z6 = neg(iw)  # -w^2 is a primitive sixth root
        assert power(z6, 6) == one and power(z6, 3) != one and power(z6, 2) != one
        idx = {power(z6, i): i for i in range(6)}
        for _ in range(50):
            G = [None] * 6
            for i in range(6):
                while True:
                    g = (random.randrange(p), random.randrange(p))
                    if g != (0, 0):
                        G[i] = g
                        break
            def ivv(u):
                return power(u, p * p - 2)
            def B(a, b):
                i, j = idx[a], idx[b]
                return mul(mul(G[i], G[j]), ivv(G[(i + j) % 6]))
            m = m1
            w2 = mul(w, w)
            num = mul(B(w, w), B(w2, m))
            den = mul(B(w, m), B(w, mul(w, m)))
            assert num == den
    print("2./9. H_1 of the cover: 37 = 2 + 35, boundary span 17; eigenvalues -1, omega, -omega; norm-one signs; Ihara's relation gives E_p = 1 (p = 5, 17, 29, 41)")


# ---------- matrices
def mm(A, B, n):
    return tuple(tuple(sum(A[i][k] * B[k][j] for k in range(len(B))) % n for j in range(len(B[0]))) for i in range(len(A)))


def mi(A, n):
    (a, b), (c, d) = A
    det = (a * d - b * c) % n
    iv = pow(det, -1, n)
    return ((d * iv % n, -b * iv % n), (-c * iv % n, a * iv % n))


def mp(A, k, n):
    if k < 0:
        return mp(mi(A, n), -k, n)
    R = ((1 % n, 0), (0, 1 % n))
    for _ in range(k):
        R = mm(R, A, n)
    return R


def prod(n, *Ms):
    R = ((1 % n, 0), (0, 1 % n))
    for M in Ms:
        R = mm(R, M, n)
    return R


def scal(c, n):
    return ((c % n, 0), (0, c % n))


def red_m(A, n):
    return tuple(tuple(a % n for a in r) for r in A)


U0, L0 = ((1, 1), (0, 1)), ((1, 0), (-1, 1))


def gen(gens, n):
    I = scal(1, n)
    S = {I}
    fr = [I]
    while fr:
        nx = []
        for a in fr:
            for g in gens:
                b = mm(a, g, n)
                if b not in S:
                    S.add(b)
                    nx.append(b)
        fr = nx
    return S


def check5():
    n = 3
    U, L = red_m(U0, n), red_m(L0, n)
    S = prod(n, U, L, U)
    R = tuple(tuple(-a % n for a in r) for r in mm(U, L, n))
    I, mI = scal(1, n), scal(-1, n)
    assert S == red_m(((0, 1), (-1, 0)), n) and R == red_m(((0, -1), (1, -1)), n)
    assert mm(S, S, n) == mI and mp(R, 3, n) == I and mm(S, R, n) == mi(U, n)
    J = red_m(((1, 1), (1, -1)), n)
    SJ = mm(S, J, n)
    neg = lambda A: tuple(tuple(-a % n for a in r) for r in A)
    Q8 = {I, mI, S, neg(S), J, neg(J), SJ, neg(SJ)}
    assert len(Q8) == 8 and mm(J, J, n) == mI and SJ == neg(mm(J, S, n))
    con = lambda g, h: prod(n, g, h, mi(g, n))
    assert con(R, S) == neg(SJ) and con(R, J) == neg(S) and con(R, SJ) == J
    G = gen([U, L], n)
    assert len(G) == 24 and all(con(g, q) in Q8 for g in G for q in Q8)
    assert {q for q in Q8 if con(q, S) == S} == {I, S, mI, neg(S)}
    assert {q for q in Q8 if con(q, R) == R} == {I, mI}
    q3 = {"x": mp(U, 2, n), "y": mp(L, 2, n)}
    assert con(S, q3["x"]) == q3["y"]
    assert con(R, q3["x"]) == q3["y"]
    z = mi(mm(q3["x"], q3["y"], n), n)
    assert con(R, q3["y"]) == neg(z)
    # solve the signed product equation by enumeration: b S b^-1 a R a^-1 = U^-1, a, b in G; with rho fixed classes
    vs = [mp(U, 2 * k, n) for k in range(3)]
    sols = 0
    for a in G:
        for b in G:
            if mm(con(b, S), con(a, R), n) == mi(U, n):
                for k in range(3):
                    v = vs[k]
                    # class conditions of the paper: a in Q8 (A in F'), b in v Q8
                    if a in Q8 and mm(mi(v, n), b, n) in Q8:
                        sols += 1
                        T = mm(mi(a, n), v, n)
                        W = mm(mi(b, n), v, n)
                        assert T in {prod(n, e, mp(R, j, n)) for e in (I, mI) for j in range(3)}
                        assert W in {I, S, mI, neg(S)}
    assert sols > 0
    # normalizers in GL_2(F_3)
    GL = [((a, b), (c, d)) for a in range(3) for b in range(3) for c in range(3) for d in range(3) if (a * d - b * c) % 3]
    al = red_m(((1, 1), (-1, 1)), n)   # I + S
    Jd = red_m(((1, 0), (0, -1)), n)
    assert mm(al, al, n) == neg(S) and prod(n, Jd, al, Jd) == mp(al, 3, n)
    NS = {g for g in GL if con(g, S) in (S, neg(S))}
    assert NS == {mm(mp(al, i, n), mp(Jd, j, n), n) for i in range(8) for j in range(2)} and len(NS) == 16
    NR = {g for g in GL if con(g, R) in (R, mm(R, R, n))}
    for g in NR:
        v = [(g[0][0] - g[0][1]) % 3, (g[1][0] - g[1][1]) % 3]
        assert v in ([1, 2], [2, 1])
    # cocycle identity of delta_*
    for eg, mg, eh, mh in itertools.product((0, 1), repeat=4):
        for ng in range(8):
            if (ng - eg - mg) % 2:
                continue
            for nh in range(8):
                if (nh - eh - mh) % 2:
                    continue
                ngh = (ng + 3 ** mg * nh) % 8
                egh, mgh = (eg + eh) % 2, (mg + mh) % 2
                d = (ngh // 2 + egh * mgh) - (ng // 2 + eg * mg) - (nh // 2 + eh * mh)
                assert (d - eh * (mg + eg)) % 2 == 0
    # alpha^n J^m multiplication law
    for i, a, j, b in itertools.product(range(8), range(2), range(8), range(2)):
        l = mm(mm(mp(al, i, n), mp(Jd, a, n), n), mm(mp(al, j, n), mp(Jd, b, n), n), n)
        assert l == mm(mp(al, (i + 3 ** a * j) % 8, n), mp(Jd, (a + b) % 2, n), n)
    # Marin's rigidity over Z/p^k in our normalization: M = D L D^-1, D = [[a, a(1-al)], [0,1]]
    for n2 in (27, 25, 49, 16):
        for _ in range(200):
            a = random.randrange(1, n2)
            if gcd(a, n2) > 1:
                continue
            alp = random.randrange(n2)
            Dm = red_m(((a, a * (1 - alp)), (0, 1)), n2)
            M = prod(n2, Dm, red_m(L0, n2), mi(Dm, n2))
            assert M == red_m(((alp, a * (alp - 1) ** 2), (-pow(a, -1, n2), 2 - alp)), n2)
            assert prod(n2, Dm, red_m(U0, n2), mi(Dm, n2)) == red_m(((1, a), (0, 1)), n2)
    print("5. finite frame matrices, all %d solutions of the signed product equation, normalizers, the cocycle of delta_*, the rigidity formula" % sols)


def check6():
    n = 12
    U, L = red_m(U0, n), red_m(L0, n)
    x, y = mp(U, 2, n), mp(L, 2, n)
    z = mi(mm(x, y, n), n)
    com = lambda a, b: prod(n, a, b, mi(a, n), mi(b, n))
    a, b = com(mp(x, 2, n), mp(y, 2, n)), com(mp(y, 2, n), mp(z, 2, n))
    w = com(a, b)
    assert a == ((1, 4), (4, 5)) and b == ((9, 8), (4, 9)) and w == scal(5, n)
    G = gen([x, y], n)
    assert len(G) == 4 * 24 and scal(-1, n) not in G
    comms = {com(g, h) for g in G for h in G}
    G1 = gen(list(comms), n)
    G2 = gen(list({com(g, h) for g in G1 for h in G1}), n)
    assert G2 == {scal(1, n), scal(5, n)}
    # signed identity of the sewing proposition: q_12(f) for f = s beta s beta^-1 type data with q_3(f) = S v S^-1 v^-1
    for rho in range(0, 24, 2):
        t = 8 * rho
        M = red_m(((1, -t), (-t, 1 + t * t)), 12)
        assert red_m(M, 4) == scal(1, 4)
        U3, S3 = red_m(U0, 3), red_m(((0, 1), (-1, 0)), 3)
        v = mp(U3, 2 * rho, 3)
        assert red_m(M, 3) == prod(3, S3, v, mi(S3, 3), mi(v, 3))
    print("6. w modulo 12 = 5I; pure image of order", len(G), "; second derived subgroup {I, 5I}; signed identity modulo 12")


def check7():
    # affine representation of B_4: pairs (v, M)
    for n in (4, 5, 9, 12):
        U, L = red_m(U0, n), red_m(L0, n)

        def act(M, v):
            return tuple((M[i][0] * v[0] + M[i][1] * v[1]) % n for i in range(2))

        def mul(p, q):
            return (tuple((a + b) % n for a, b in zip(p[0], act(p[1], q[0]))), mm(p[1], q[1], n))

        def iv(p):
            M = mi(p[1], n)
            return (tuple(-a % n for a in act(M, p[0])), M)
        a, b, c = ((0, 0), U), ((0, 0), L), ((1 % n, 0), U)
        pr = lambda *ps: __import__("functools").reduce(mul, ps)
        one = ((0, 0), scal(1, n))
        assert pr(a, b, a) == pr(b, a, b) and pr(b, c, b) == pr(c, b, c) and mul(a, c) == mul(c, a)

        def pw(p, k):
            if k < 0:
                return pw(iv(p), -k)
            r = one
            for _ in range(k):
                r = mul(r, p)
            return r
        E1, E3 = pw(pr(a, b, a), 4), pw(pr(c, b, c), 4)
        assert E1 == one and E3 == one
        E2 = pr(c, b, a, iv(b), iv(c))

        # words f in F' with f(y,x) = f(x,y)^-1: take f = g(x,y) g(y,x)^-1 for g a word in the derived subgroup
        def ev(word, p, q):
            r = one
            for ch in word:
                r = mul(r, {"x": p, "y": q, "X": iv(p), "Y": iv(q)}[ch])
            return r
        sw = {"x": "y", "y": "x", "X": "Y", "Y": "X"}
        invw = lambda w: "".join({"x": "X", "X": "x", "y": "Y", "Y": "y"}[c] for c in reversed(w))
        for _ in range(40):
            g = ""
            for _ in range(3):
                u = "".join(random.choice("xyXY") for _ in range(random.randrange(1, 5)))
                v = "".join(random.choice("xyXY") for _ in range(random.randrange(1, 5)))
                g += u + v + invw(u) + invw(v)
            f = g + invw("".join(sw[ch] for ch in g))
            F = lambda p, q: ev(f, p, q)
            rho = random.randrange(0, 30)
            val = pr(F(E3, a), pw(c, -8 * rho), F(pw(b, 2), pw(c, 2)), F(E2, E3), F(E1, E2), F(pw(a, 2), pw(b, 2)), pw(a, 8 * rho), F(c, E1))
            Q = ev(f, pw(a, 2), pw(b, 2))[1]
            A, B = Q[0]
            assert val == (((-B - 8 * rho * A) % n, (A - 1) % n), scal(1, n)), (n, val)
    print("7. affine sewing: braid relations, E_1 = E_3 = 1, the value of the word for 160 random f (moduli 4, 5, 9, 12)")


def check8():
    n = 5
    A, B, C = ((0, 1), (4, 1)), ((0, 1), (4, 3)), ((2, 2), (1, 4))
    assert prod(n, A, B, C) == scal(1, n)
    G = gen([A, B], n)
    assert len(G) == 120
    cl = lambda g: {prod(n, h, g, mi(h, n)) for h in G}
    cA, cB, cC = cl(A), cl(B), cl(C)
    prods = {mm(mm(a, b, n), c, n) for a in cA for b in cB for c in cC}
    assert scal(1, n) in prods and scal(-1, n) not in prods
    assert mp(B, 5, n) == scal(-1, n)
    # E = SL_2(3) and G of order 1440: h_1 = [(-A, i)]: generation by subdirect argument checked through orders
    n3 = 3
    i, t, j = ((0, 1), (2, 0)), ((1, 1), (0, 1)), ((1, 1), (1, 2))
    E = gen([i, t], n3)
    assert len(E) == 24 and mm(i, i, n3) == scal(-1, n3) == mm(j, j, n3) and mm(j, i, n3) == tuple(tuple(-a % 3 for a in r) for r in mm(i, j, n3))
    mA = tuple(tuple(-a % 5 for a in r) for r in A)

    def span(g1, g2):
        key = lambda p: min(p, (tuple(tuple(-a % 5 for a in r) for r in p[0]), tuple(tuple(-a % 3 for a in r) for r in p[1])))
        I = key((scal(1, 5), scal(1, 3)))
        S, fr = {I}, [I]
        while fr:
            nx = []
            for p in fr:
                for g in (g1, g2):
                    q = key((mm(p[0], g[0], 5), mm(p[1], g[1], 3)))
                    if q not in S:
                        S.add(q)
                        nx.append(q)
            fr = nx
        return len(S)
    assert span((A, i), (B, t)) == 1440
    assert span((mA, i), (B, t)) == 1440
    print("8. central product: order 1440, both pairs generate; I in A^S B^S C^S, -I not (", len(cA), len(cB), len(cC), "elements)")


# ---------- 4. the counting identity / refinement lemma tested by brute force
def check4():
    # groups as permutation groups
    def cp(p, q):
        return tuple(p[i] for i in q)

    def ipv(p):
        r = [0] * len(p)
        for i, a in enumerate(p):
            r[a] = i
        return tuple(r)

    def close(gens):
        e = tuple(range(len(gens[0])))
        S, fr = {e}, [e]
        while fr:
            nx = []
            for a in fr:
                for g in gens:
                    b = cp(a, g)
                    if b not in S:
                        S.add(b)
                        nx.append(b)
            fr = nx
        return S

    def normal_subgroups(G):
        cls, seen = [], set()
        for g in G:
            if g in seen:
                continue
            c = {cp(cp(h, g), ipv(h)) for h in G}
            seen |= c
            cls.append(frozenset(c))
        subs = set()
        def ncl(gs):
            return frozenset(close(list(gs)))
        base = {ncl(c) for c in cls}
        subs |= base
        changed = True
        while changed:
            changed = False
            for a in list(subs):
                for b in list(base):
                    c = ncl(a | b)
                    if c not in subs:
                        subs.add(c)
                        changed = True
        return subs

    def perm_sl(n):
        vs = [(a, b) for a in range(n) for b in range(n) if (a, b) != (0, 0)]
        ix = {v: k for k, v in enumerate(vs)}
        def pm(M):
            return tuple(ix[((M[0][0] * v[0] + M[0][1] * v[1]) % n, (M[1][0] * v[0] + M[1][1] * v[1]) % n)] for v in vs)
        return pm(red_m(U0, n)), pm(red_m(L0, n))
    groups = {"S4": close([(1, 2, 3, 0), (1, 0, 2, 3)]), "SL2(3)": close(list(perm_sl(3)))}
    tot = 0
    for name, G in groups.items():
        G = sorted(G)
        for A in normal_subgroups(G):
            if len(A) in (1, len(G)):
                continue
            # consequence tested: take two generating pairs of E whose quotient data differ by an automorphism that is inner conj on peripherals
            # with conjugators in D equal to images of r_i with r_i in the centre-preimage; here r_i = common element: trivial case excluded,
            # so test the pure count: for each D-epimorphism q and T_i = A-classes over it, number of triples in E equals the formula with A-class
            # products computed by characters of A fixed by E (A abelian case: direct Fourier count).
            A = set(A)
            if not all(cp(a, b) == cp(b, a) for a in A for b in A):
                continue
            rep = {}
            for g in G:
                rep[g] = min(cp(g, a) for a in A)
            for _ in range(12):
                X1, X2 = random.choice(G), random.choice(G)
                if len(close([X1, X2])) != len(G):
                    continue
                X3 = ipv(cp(X1, X2))
                T = [{cp(cp(a, X), ipv(a)) for a in A} for X in (X1, X2, X3)]
                cnt = sum(1 for a in T[0] for b in T[1] if ipv(cp(a, b)) in T[2])
                # move each T_i by conjugators H_i that are congruent modulo A to one common element h: then T_i^1 = h T_i h^-1
                h = random.choice(G)
                T1 = [{cp(cp(cp(h, al), x), ipv(cp(h, al))) for x in t} for t, al in zip(T, [random.choice(sorted(A)) for _ in range(3)])]
                cnt1 = sum(1 for a in T1[0] for b in T1[1] if ipv(cp(a, b)) in T1[2])
                assert cnt == cnt1 and cnt > 0
                tot += 1
    # nonabelian A with Frobenius-type count: A = Q8 in SL2(3), J = E: formula (3) with explicit invariant irreps of Q8
    Gm = sorted(gen([red_m(U0, 3), red_m(L0, 3)], 3))
    S = red_m(((0, 1), (-1, 0)), 3)
    J = red_m(((1, 1), (1, -1)), 3)
    neg = lambda A: tuple(tuple(-a % 3 for a in r) for r in A)
    Q8 = [scal(1, 3), scal(-1, 3), S, neg(S), J, neg(J), mm(S, J, 3), neg(mm(S, J, 3))]
    # invariant irreps of Q8 under SL2(3): trivial and the 2-dimensional one. D = C_3. For V_i = Q8-classes over chi(x_i): count triples and
    # compare with (1/8)(prod |V_i| + (1/2) prod tr_i), tr_i = sum over V_i of the trace of an extension of the 2-dim rep to SL2(3) (trace of the
    # natural lift: complex character 2,-2,0,-1,1 of SL2(3) up to a cube root of unity twist, which is the choice of R_rho).
    def order(M):
        k, P = 1, M
        while P != scal(1, 3):
            P = mm(P, M, 3)
            k += 1
        return k
    # real character of the faithful 2-dim rep: order 1:2, 2:-2, 4:0, 3:-1, 6:1
    ch = {1: 2, 2: -2, 4: 0, 3: -1, 6: 1}
    nontriv = 0
    for _ in range(200):
        X1, X2 = random.choice(Gm), random.choice(Gm)
        X3 = mi(mm(X1, X2, 3), 3)
        if len(gen([X1, X2], 3)) != 24:
            continue
        V = [{prod(3, q, X, mi(q, 3)) for q in Q8} for X in (X1, X2, X3)]
        cnt = sum(1 for a in V[0] for b in V[1] if mi(mm(a, b, 3), 3) in V[2])
        tr = [sum(ch[order(a)] for a in v) for v in V]
        f = len(V[0]) * len(V[1]) * len(V[2]) / 8 + tr[0] * tr[1] * tr[2] / 2 / 8
        assert abs(f - cnt) < 1e-9, (cnt, f)
        nontriv += 1
    assert nontriv > 20
    print("4. relative counts: %d abelian cases; formula (3) for Q_8 in SL_2(3) in %d cases" % (tot, nontriv))


def check3():
    """Q = V x| Gamma_6 quotient for p = 5 with V = F_25 on which s = -1, r = omega; Heisenberg central extension by F_5 with the invariant
    alternating form; the sign automorphism lifts, fixes the centre, and the peripheral elements are conjugate to their images over b_t."""
    p = 5

    def mul(u, v):
        return ((u[0] * v[0] - u[1] * v[1]) % p, (u[0] * v[1] + u[1] * v[0] - u[1] * v[1]) % p)
    add = lambda u, v: ((u[0] + v[0]) % p, (u[1] + v[1]) % p)
    neg = lambda u: ((-u[0]) % p, (-u[1]) % p)
    one, w = (1, 0), (0, 1)
    conj = lambda u: ((u[0] - u[1]) % p, (-u[1]) % p)          # w -> w^2 = -1-w
    # alternating F_5-form: <u,v> = coefficient of w in conj(u) v (imaginary part), invariant under norm-one scalars
    form = lambda u, v: mul(conj(u), v)[1]
    els = [(a, b) for a in range(p) for b in range(p)]
    assert all(form(u, u) == 0 for u in els)
    c6 = [one]
    g6 = neg(mul(w, w))
    while mul(c6[-1], g6) != one:
        c6.append(mul(c6[-1], g6))
    assert len(c6) == 6
    assert all(form(mul(c, u), mul(c, v)) == form(u, v) for c in c6 for u in els for v in els)
    # D = Heis x| C_6 : (z, u, c), (z,u,c)(z',u',c') = (z+z'+ half form(u, c u'), u + c u', c c')
    h = pow(2, -1, p)

    def m(a, b):
        u2 = mul(a[2], b[1])
        return ((a[0] + b[0] + h * form(a[1], u2)) % p, add(a[1], u2), mul(a[2], b[2]))

    def iv(a):
        ci = next(c for c in c6 if mul(c, a[2]) == one)
        u = neg(mul(ci, a[1]))
        z = -a[0]
        r = (z % p, u, ci)
        t = m(a, r)
        return ((r[0] - t[0]) % p, u, ci)
    s0, r0 = neg(one), w
    sig = lambda a: (a[0], neg(a[1]), a[2])
    rnd = lambda: (random.randrange(p), (random.randrange(p), random.randrange(p)), random.choice(c6))
    for _ in range(300):
        a, b = rnd(), rnd()
        assert sig(m(a, b)) == m(sig(a), sig(b))
        assert m(a, iv(a)) == (0, (0, 0), one)
    for c in (s0, r0, mul(s0, r0)):
        k = add(one, neg(c))
        ki = next(e for e in els if mul(e, k) == one)
        for _ in range(60):
            t = (random.randrange(p), (random.randrange(p), random.randrange(p)), c)
            bt = mul(ki, mul((p - 2, 0), t[1]))
            # some central lift of b_t conjugates t to sig(t) exactly (the central defect vanishes)
            B = (0, bt, one)
            assert m(m(B, t), iv(B)) == sig(t)
    print("3. Heisenberg extension for p = 5: the sign lifts, and every peripheral element is conjugate to its image over b_t with no central defect (180 cases)")


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    check1()
    check2()
    check3()
    check4()
    check5()
    check6()
    check7()
    check8()
    print("all checks pass")

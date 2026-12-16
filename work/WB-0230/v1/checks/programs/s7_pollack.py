# Section "The CM elliptic question after Ishii": the first Pollack relation
# [e4,e10] - 3[e6,e8] = 0 for the derivations e_k(a) = A_k,
# e_k(b) = sum_{j<k/2} (-1)^j [A_j, A_{k-1-j}], A_j = ad_a^j(b),
# in the free associative algebra on a, b (words as tuples, a = 0, b = 1).
from collections import defaultdict
from fractions import Fraction
n = 0
def ok(c, msg):
    global n
    assert c, msg
    n += 1
def add(P, Q, s=1):
    R = defaultdict(int, P)
    for w, c in Q.items():
        R[w] += s * c
    return {w: c for w, c in R.items() if c}
def mul(P, Q):
    R = defaultdict(int)
    for w1, c1 in P.items():
        for w2, c2 in Q.items():
            R[w1 + w2] += c1 * c2
    return {w: c for w, c in R.items() if c}
def br(P, Q):
    return add(mul(P, Q), mul(Q, P), -1)
def scal(c, P):
    return {w: c * v for w, v in P.items() if c * v}
a = {(0,): 1}; b = {(1,): 1}
A = [b]
for j in range(1, 20):
    A.append(br(a, A[-1]))
def eps_gen(k):
    va = A[k]
    vb = {}
    for j in range(k // 2):
        vb = add(vb, scal((-1)**j, br(A[j], A[k - 1 - j])))
    return {0: va, 1: vb}
def apply(D, P):
    R = defaultdict(int)
    for w, c in P.items():
        for i, letter in enumerate(w):
            left = (w[:i],); right = (w[i+1:],)
            for v, cv in D[letter].items():
                R[w[:i] + v + w[i+1:]] += c * cv
    return {w: c for w, c in R.items() if c}
def dbr(D1, D2):
    # [D1, D2] on generators: D1(D2(x)) - D2(D1(x))
    return {x: add(apply(D1, D2[x]), apply(D2, D1[x]), -1) for x in (0, 1)}
E = {k: eps_gen(k) for k in (4, 6, 8, 10)}
z = br(a, b)
for k in (4, 6, 8, 10):
    ok(apply(E[k], z) == {}, f'e_{k}([a,b]) = 0')
    # bidegree (k-1, 1)
    ok(all(w.count(0) == k for w in E[k][0]) and all(w.count(1) == 1 for w in E[k][0]), 'bidegree on a')
    ok(all(w.count(0) == k - 1 and w.count(1) == 2 for w in E[k][1]), 'bidegree on b')
B1 = dbr(E[4], E[10]); B2 = dbr(E[6], E[8])
D = {x: add(B1[x], scal(3, B2[x]), -1) for x in (0, 1)}
ok(D[0] == {} and D[1] == {}, '[e4,e10] - 3[e6,e8] = 0 on a and b')
ok(B1[0] != {} and B2[0] != {}, 'both brackets nonzero')
w = (0,)*11 + (1,) + (0, 0) + (1,)
ok(B1[0].get(w, 0) == 6 and B2[0].get(w, 0) == 2, 'coefficients 6 and 2 of a^11 b a^2 b')
# coefficients in the basis [A_j, A_{13-j}], 0 <= j <= 6: solve the linear system exactly
basis = [br(A[j], A[13 - j]) for j in range(7)]
words = sorted({w for P in basis for w in P} | set(B1[0]) | set(B2[0]))
import sympy
M = sympy.Matrix([[P.get(w, 0) for P in basis] for w in words])
ok(M.rank() == 7, 'the seven brackets are independent')
for target, want in ((B1[0], [0, 0, -6, -33, -75, -90, -42]), (B2[0], [0, 0, -2, -11, -25, -30, -14])):
    vec = sympy.Matrix([target.get(w, 0) for w in words])
    sol = M.gauss_jordan_solve(vec)[0]
    ok(list(sol) == want, f'table row {want}')
# the derivation formula for e_k(A_n) printed in the proof, for k in {4,6,8,10}, n <= 6
from math import comb
for k in (4, 6, 8, 10):
    for m in range(1, 7):
        lhs = apply(E[k], A[m])
        rhs = {}
        for r in range(m):
            rhs = add(rhs, scal(comb(m, r + 1), br(A[k + r], A[m - 1 - r])))
        for j in range(k // 2):
            for r in range(m + 1):
                rhs = add(rhs, scal((-1)**j * comb(m, r), br(A[j + r], A[k - 1 - j + m - r])))
        ok(lhs == rhs, f'e_{k}(A_{m}) formula')
print('ALL PASS', n)

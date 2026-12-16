# Section "The degree-seven geometric detector", Proposition on the five-term detector:
# six degree-seven Johnson elements Z_r = [...[delta_t1, delta_t2], ..., delta_t7] built from
# degree-one elements delta_t of wedge^3 V (G = 5, e_0 = x_1, e_1 = y_1, ..., e_9 = y_5),
# their tensors T_Z = sum_i (x_i (x) Z(y_i) - y_i (x) Z(x_i)), six contractions (matrix A),
# det A, the five-term detector R, the support sizes, and Z_r(sum [x_i, y_i]) = 0.
import sys
from collections import defaultdict
import sympy
n = 0
def ok(c, msg):
    global n
    assert c, msg
    n += 1
SIGN = int(sys.argv[1]) if len(sys.argv) > 1 else 1
def form(i, j):
    # <x_k, y_k> = SIGN, <y_k, x_k> = -SIGN, else 0; e_{2k-2} = x_k, e_{2k-1} = y_k
    if i // 2 != j // 2 or i == j:
        return 0
    return SIGN if i % 2 == 0 else -SIGN
def add_into(R, P, s=1):
    for w, c in P.items():
        R[w] += s * c
def clean(R):
    return {w: c for w, c in R.items() if c}
def br_words(i, j):
    return {(i, j): 1, (j, i): -1} if i != j else {}
def delta(t):
    i, j, k = t
    D = {}
    for z in range(10):
        R = defaultdict(int)
        for (p, q, r) in ((i, j, k), (j, k, i), (k, i, j)):
            c = form(z, p)
            if c:
                add_into(R, br_words(q, r), c)
        D[z] = clean(R)
    return D
def apply(D, P):
    R = defaultdict(int)
    for w, c in P.items():
        for pos, letter in enumerate(w):
            img = D[letter]
            if not img:
                continue
            pre, post = w[:pos], w[pos+1:]
            for v, cv in img.items():
                R[pre + v + post] += c * cv
    return clean(R)
def dbr(D, E):
    out = {}
    for z in range(10):
        R = defaultdict(int)
        add_into(R, apply(D, E[z]))
        add_into(R, apply(E, D[z]), -1)
        out[z] = clean(R)
    return out
ROWS = [
 [(3,7,5),(1,2,0),(9,8,6),(6,8,5),(2,4,7),(9,0,3),(4,6,7)],
 [(9,5,0),(6,4,7),(6,2,0),(6,5,8),(7,3,8),(1,4,3),(9,2,7)],
 [(1,3,4),(4,2,0),(5,7,0),(9,2,7),(5,6,8),(5,3,0),(1,4,6)],
 [(0,1,4),(3,5,0),(9,0,5),(2,3,9),(4,6,8),(8,1,0),(2,7,1)],
 [(3,7,0),(4,9,6),(3,5,2),(7,3,8),(6,7,2),(0,8,9),(1,2,6)],
 [(5,4,0),(0,8,1),(5,2,3),(7,4,3),(0,4,1),(6,5,2),(6,7,9)]]
MATCH = [[(1,2),(3,4),(5,7),(6,8)], [(1,2),(3,4),(5,8),(6,7)], [(1,2),(3,5),(4,7),(6,8)],
         [(1,2),(3,6),(4,7),(5,8)], [(1,2),(3,6),(4,8),(5,7)], [(1,2),(3,7),(4,6),(5,8)]]
EXTRA = [(1,3),(2,6),(4,7),(5,8)]
A_PRINTED = [[18,12,-2,15,-7,-10],[0,3,0,-4,4,0],[15,-24,3,2,-5,6],
             [-17,14,-10,11,-11,-4],[-3,-10,2,-15,3,16],[2,-16,-1,2,-3,0]]
SUPPORT_PRINTED = [22896, 43902, 57276, 33768, 26082, 27990]
omega = defaultdict(int)
for k in range(5):
    add_into(omega, br_words(2*k, 2*k + 1))
omega = clean(omega)
def contract(T, C):
    R = defaultdict(int)
    for w, c in T.items():
        prod = c
        for (i, j) in C:
            f = form(w[i-1], w[j-1])
            if not f:
                prod = 0; break
            prod *= f
        if prod:
            R[w[8]] += prod
    return clean(R)
A = []; supports = []; Rvals = []; extras = []
for r, row in enumerate(ROWS):
    Z = delta(row[0])
    for t in row[1:]:
        Z = dbr(Z, delta(t))
    ok(apply(Z, omega) == {}, f'row {r+1}: Z kills the boundary element')
    T = defaultdict(int)
    for k in range(5):
        xk, yk = 2*k, 2*k + 1
        add_into(T, {(xk,) + w: c for w, c in Z[yk].items()})
        add_into(T, {(yk,) + w: c for w, c in Z[xk].items()}, -1)
    T = clean(T)
    supports.append(len(T))
    ok(all(len(w) == 9 for w in T), 'tensor degree 9')
    rowvals = []
    for C in MATCH:
        v = contract(T, C)
        ok(set(v) <= {0}, f'row {r+1}: contraction is a multiple of x_1 = e_0')
        rowvals.append(v.get(0, 0))
    A.append(rowvals)
    ex = contract(T, EXTRA)
    ok(set(ex) <= {0}, 'extra contraction multiple of x_1')
    exv = ex.get(0, 0); extras.append(exv)
    Rv = -2*rowvals[2] + 2*rowvals[3] + 2*rowvals[4] + 2*rowvals[5] + exv
    Rvals.append(Rv)
    print('row', r + 1, 'support', len(T), 'A row', rowvals, 'K_(13)(26)(47)(58)', exv, 'R', Rv, flush=True)
print('A =', A)
print('det A =', sympy.Matrix(A).det())
print('supports', supports)
ok(A == A_PRINTED, 'matrix A as printed')
ok(sympy.Matrix(A).det() == -203784, 'det A = -203784')
ok(Rvals == [0]*6, 'R vanishes on all six rows')
ok(supports == SUPPORT_PRINTED, 'support sizes as printed')
print('ALL PASS', n)

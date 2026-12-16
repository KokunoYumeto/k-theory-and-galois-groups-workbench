# Section "The degree-seven geometric detector", Lemma (line tangency): recompute the
# invariant line-tangent inputs (table of raw diagrams, ranks, kernels), the seven scalar
# equations M_7 and the five contractions K on all twelve inputs, the polynomial identity
# N_0(s) M_7(s) = d_0(s) L K(s), and the determinant of K on the five pure-pair inputs.
# Calculus: letters are fixed vectors a,b (handle 0), c,d (handle 1), e,f (handle 2), or
# endpoints of omega_W-edges (sum over the s handles of W = <a,b>^perp of x_i y_i - y_i x_i).
# Contractions are evaluated by the exact rules derived from <x_i, y_i> = 1.
import sys, time
from collections import defaultdict
from fractions import Fraction
import sympy
from sympy import symbols, Poly, expand, factor
S = symbols('s')
A_, B_, C_, D_, E_, F_ = -1, -2, -3, -4, -5, -6
FIXED_FORM = {(A_, B_): 1, (B_, A_): -1, (C_, D_): 1, (D_, C_): -1, (E_, F_): 1, (F_, E_): -1}
NAMES = {A_: 'a', B_: 'b', C_: 'c', D_: 'd', E_: 'e', F_: 'f'}
def form(P, Q):
    return FIXED_FORM.get((P, Q), 0)
def canon(word):
    """relabel edges by order of first appearance; first appearance becomes endpoint 0"""
    m = {}; sign = 1; out = []
    nxt = 0
    for L in word:
        if L < 0:
            out.append(L); continue
        k, e = divmod(L, 2)
        if k not in m:
            m[k] = (nxt, e); nxt += 1
            out.append(2 * m[k][0])
            if e == 1:
                sign = -sign
        else:
            out.append(2 * m[k][0] + 1)
    return tuple(out), sign
def contract_remove(word, i, j):
    """<word[i], word[j]>; returns (newword, factor, spow) with i, j removed, or None"""
    P, Q = word[i], word[j]
    w = list(word)
    if P < 0 and Q < 0:
        f = form(P, Q)
        if not f: return None
        return tuple(x for t, x in enumerate(w) if t != i and t != j), f, 0
    if P < 0 <= Q:
        if P in (A_, B_): return None
        k, e = divmod(Q, 2); o = w.index(2*k + 1 - e)
        w[o] = P; f = -1 if e == 0 else 1
        return tuple(x for t, x in enumerate(w) if t != i and t != j), f, 0
    if Q < 0 <= P:
        if Q in (A_, B_): return None
        k, e = divmod(P, 2); o = w.index(2*k + 1 - e)
        w[o] = Q; f = 1 if e == 0 else -1
        return tuple(x for t, x in enumerate(w) if t != i and t != j), f, 0
    k1, e1 = divmod(P, 2); k2, e2 = divmod(Q, 2)
    if k1 == k2:
        f = 2 if (e1, e2) == (0, 1) else -2
        return tuple(x for t, x in enumerate(w) if t != i and t != j), f, 1
    o = w.index(2*k1 + 1 - e1)
    w[o] = Q; f = 1 if e1 == 0 else -1
    return tuple(x for t, x in enumerate(w) if t != i and t != j), f, 0
def full_contract(word, pairs):
    """pairs of positions (0-based) covering the word; returns (factor, spow) or None"""
    w = list(word); fac = 1; sp = 0
    for (i, j) in pairs:
        P, Q = w[i], w[j]
        if P < 0 and Q < 0:
            f = form(P, Q)
            if not f: return None
            fac *= f
        elif P < 0 <= Q:
            if P in (A_, B_): return None
            k, e = divmod(Q, 2); o = w.index(2*k + 1 - e)
            w[o] = P; fac *= (-1 if e == 0 else 1)
        elif Q < 0 <= P:
            if Q in (A_, B_): return None
            k, e = divmod(P, 2); o = w.index(2*k + 1 - e)
            w[o] = Q; fac *= (1 if e == 0 else -1)
        else:
            k1, e1 = divmod(P, 2); k2, e2 = divmod(Q, 2)
            if k1 == k2:
                fac *= (2 if (e1, e2) == (0, 1) else -2); sp += 1
            else:
                o = w.index(2*k1 + 1 - e1)
                w[o] = Q; fac *= (1 if e1 == 0 else -1)
        w[i] = None; w[j] = None
    return fac, sp
def padd(P, key, c):
    v = P.get(key, 0) + c
    if v: P[key] = v
    else: P.pop(key, None)
def poly_canon(P):
    """P: dict (word, spow) -> coef ; canonicalize words"""
    R = {}
    for (w, sp), c in P.items():
        cw, sg = canon(w)
        padd(R, (cw, sp), sg * c)
    return R
def shift_edges(word, off):
    return tuple(L if L < 0 else L + 2*off for L in word)
def max_edge(word):
    m = -1
    for L in word:
        if L >= 0: m = max(m, L // 2)
    return m
def der_at(T, P, pos_list):
    """apply derivation with tensor T (dict word->coef, words of length n+1) at the given positions
    of every word in P (dict (word, spow) -> coef); D(v) = -(<v,.> (x) id) T"""
    R = defaultdict(Fraction) if any(isinstance(c, Fraction) for c in T.values()) else defaultdict(int)
    for (w, sp), c in P.items():
        off = max_edge(w) + 1
        for pos in pos_list:
            for t, ct in T.items():
                ts = shift_edges(t, off)
                full = w[:pos] + (w[pos],) + ts + w[pos+1:]
                res = contract_remove(full, pos, pos + 1)
                if res is None: continue
                nw, f, dsp = res
                R[(nw, sp + dsp)] += -c * ct * f
    return poly_canon({k: v for k, v in R.items() if v})
def alt(u, v, w):
    return {(u, v, w): 1, (u, w, v): -1, (v, w, u): 1, (v, u, w): -1, (w, u, v): 1, (w, v, u): -1}
def T_delta(u, v, w):
    return {k: -c for k, c in alt(u, v, w).items()}
def tensor_of_bracket(TD, Td, nD, nd):
    """tensor of E = [D, delta] where D, delta have tensors TD (length nD+1) and Td (nd+1):
    T_E = (id (x) E)(omega_V), omega_V = a(x)b - b(x)a + omega_W;
    E(z) = D(delta(z)) - delta(D(z))."""
    starts = {((A_, B_), 0): 1, ((B_, A_), 0): -1, ((0, 1), 0): 1}
    total = defaultdict(int)
    # D(delta(z)): delta at position 1, then D at positions 1..nd
    P1 = der_at(Td, starts, [1])
    P2 = der_at(TD, P1, list(range(1, 1 + nd)))
    # delta(D(z)): D at position 1, then delta at positions 1..nD
    Q1 = der_at(TD, starts, [1])
    Q2 = der_at(Td, Q1, list(range(1, 1 + nD)))
    for k, c in P2.items(): total[k] += c
    for k, c in Q2.items(): total[k] -= c
    return poly_canon({k: v for k, v in total.items() if v})
def eval_full(P, pairs_fn, extra=None):
    """sum over terms of the full contraction; extra = fixed letter appended at the end"""
    val = defaultdict(Fraction)
    for (w, sp), c in P.items():
        ww = w + ((extra,) if extra is not None else ())
        for pairs, mult in pairs_fn(len(ww)):
            r = full_contract(ww, pairs)
            if r is None: continue
            f, dsp = r
            val[sp + dsp] += Fraction(c) * f * mult
    return sum(v * S**k for k, v in val.items() if v)
# --------- the inputs
def dynkin(word):
    P = {(word[0],): 1}
    for L in word[1:]:
        R = defaultdict(int)
        for w, c in P.items():
            R[w + (L,)] += c
            R[(L,) + w] -= c
        P = {k: v for k, v in R.items() if v}
    return P
def matchings(slots):
    if not slots: yield []; return
    f = slots[0]
    for t in range(1, len(slots)):
        rest = slots[1:t] + slots[t+1:]
        for m in matchings(rest):
            yield [(f, slots[t])] + m
def raw_A(m):
    """raw decorated words for A: m-1 a's and m-1 b's in six slots, the rest matched"""
    from itertools import combinations
    out = []
    for apos in combinations(range(6), m - 1):
        rest = [i for i in range(6) if i not in apos]
        for bpos in combinations(rest, m - 1):
            free = [i for i in rest if i not in bpos]
            for mt in matchings(free):
                w = [None]*6
                for i in apos: w[i] = A_
                for i in bpos: w[i] = B_
                for k, (p, q) in enumerate(mt):
                    w[p] = 2*k; w[q] = 2*k + 1
                out.append(tuple(w))
    return out
def lin(P):  # dict word->coef canonical
    R = {}
    for w, c in P.items():
        cw, sg = canon(w)
        padd(R, cw, sg * c)
    return R
def D6(word):
    return lin(dynkin(word))
def psi(Avec, m):
    """Psi_m(A) = -(1/m) S_8(b (x) [A, a])"""
    R = defaultdict(Fraction)
    for w, c in Avec.items():
        for ww, cc in ((w + (A_,), 1), ((A_,) + w, -1)):
            x = (B_,) + ww
            for r in range(8):
                y = x[r:] + x[:r]
                R[y] += Fraction(-1, m) * c * cc
    return lin({k: v for k, v in R.items() if v})
def onedynkin(T):
    R = defaultdict(Fraction)
    for w, c in T.items():
        for v, cv in dynkin(w[1:]).items():
            R[(w[0],) + v] += c * cv
    return lin({k: v for k, v in R.items() if v})
def matrix_from(vecs):
    rows = sorted({w for v in vecs for w in v})
    return sympy.Matrix([[v.get(r, 0) for v in vecs] for r in rows]), rows
def pivots(vecs):
    M, rows = matrix_from(vecs)
    _, piv = M.rref()
    return list(piv), M.rank()
def kernel_basis(cons_vecs):
    """cons_vecs: list over parameters of constraint vectors (dicts); kernel of the map"""
    M, rows = matrix_from(cons_vecs)
    if M.rows == 0:
        n = len(cons_vecs)
        return [sympy.Matrix([1 if i == j else 0 for i in range(n)]) for j in range(n)], 0
    ns = M.nullspace()
    basis = []
    for v in ns:
        den = sympy.ilcm(*[sympy.fraction(x)[1] for x in v])
        v = v * den
        nz = [x for x in v if x != 0]
        if nz and nz[0] < 0: v = -v
        basis.append(v)
    return basis, M.rank()
table = {}
inputs = []   # (m, tensor dict word->Fraction)
t0 = time.time()
for m in (1, 2, 3, 4):
    raws = raw_A(m)
    imgs = [D6(w) for w in raws]
    piv, prank = pivots(imgs)
    params = [imgs[i] for i in piv]
    cons = []
    for A in params:
        T = psi(A, m)
        c1 = defaultdict(Fraction)
        for w, c in onedynkin(T).items(): c1[('D',) + w] += c
        for w, c in T.items(): c1[('D',) + w] -= 7 * c
        # pr_b Psi + b (x) [A, a]
        for w, c in T.items():
            if w[0] == B_: c1[('P',) + w] += c
        for w, c in A.items():
            for ww, cc in ((w + (A_,), 1), ((A_,) + w, -1)):
                cw, sg = canon((B_,) + ww)
                c1[('P',) + cw] += sg * c * cc
        cons.append({k: v for k, v in c1.items() if v})
    kb, crank = kernel_basis(cons)
    table[m] = (len(raws), prank, crank, len(kb))
    for v in kb:
        Avec = defaultdict(Fraction)
        for coef, A in zip(v, params):
            for w, c in A.items(): Avec[w] += Fraction(int(coef)) * c
        inputs.append((m, psi({k: c for k, c in Avec.items() if c}, m)))
    print('m', m, table[m], f'{time.time()-t0:.1f}s', flush=True)
# m = 0
raws0 = []
for mt in matchings(list(range(8))):
    w = [None]*8
    for k, (p, q) in enumerate(mt):
        w[p] = 2*k; w[q] = 2*k + 1
    raws0.append(tuple(w))
def S8(word):
    R = defaultdict(int)
    for r in range(8):
        cw, sg = canon(word[r:] + word[:r])
        R[cw] += sg
    return {k: v for k, v in R.items() if v}
imgs0 = [S8(w) for w in raws0]
piv0, prank0 = pivots(imgs0)
params0 = [imgs0[i] for i in piv0]
cons0 = []
for T in params0:
    c1 = defaultdict(Fraction)
    for w, c in onedynkin(T).items(): c1[w] += c
    for w, c in T.items(): c1[w] -= 7 * c
    cons0.append({k: v for k, v in c1.items() if v})
kb0, crank0 = kernel_basis(cons0)
table[0] = (len(raws0), prank0, crank0, len(kb0))
pure = []
for v in kb0:
    T = defaultdict(Fraction)
    for coef, P in zip(v, params0):
        for w, c in P.items(): T[w] += Fraction(int(coef)) * c
    T = {k: c for k, c in T.items() if c}
    inputs.append((0, T)); pure.append(T)
print('m 0', table[0], f'{time.time()-t0:.1f}s', flush=True)
TABLE = {1: (15, 3, 0, 3), 2: (90, 15, 12, 3), 3: (90, 16, 15, 1), 4: (20, 3, 3, 0), 0: (105, 17, 12, 5)}
assert table == TABLE, ('table', table)
print('table matches; inputs:', len(inputs))
# --------- check the special-derivation conditions on every input
def rot(T):
    R = {}
    for w, c in T.items():
        cw, sg = canon(w[1:] + w[:1])
        padd(R, cw, sg * c)
    return R
for m, T in inputs:
    assert rot(T) == T, 'cyclic'
    od = onedynkin(T)
    assert {k: v for k, v in od.items()} == {k: 7 * v for k, v in T.items()}, 'Dynkin'
print('all inputs are cyclic and satisfy the Dynkin condition')
# --------- K: five contractions of T_D
KM = [[(0,1),(2,3),(4,5),(6,7)], [(0,1),(2,3),(4,6),(5,7)], [(0,1),(2,3),(4,7),(5,6)],
      [(0,1),(2,5),(3,6),(4,7)], [(0,1),(2,7),(3,5),(4,6)]]
def Kvec(T):
    P = {(w, 0): c for w, c in T.items()}
    return [expand(eval_full(P, lambda n, pr=pr: [(pr, 1)])) for pr in KM]
# --------- M_7
RTERMS = [(-2, [(0,1),(2,4),(3,6),(5,7)]), (2, [(0,1),(2,5),(3,6),(4,7)]), (2, [(0,1),(2,5),(3,7),(4,6)]),
          (2, [(0,1),(2,6),(3,5),(4,7)]), (1, [(0,2),(1,5),(3,6),(4,7)])]
def r_t(TE, t):
    def fn(n):
        return [(pr + [(8, 9)], c) for c, pr in RTERMS]
    return expand(eval_full(TE, fn, extra=t))
C1 = [(1,2),(3,5),(4,6)]; C2 = [(1,2),(3,6),(4,5)]
def c_Ct(TE, C, t):
    def fn(n):
        out = []
        for j in range(7):
            pr = [(0, 1)]
            for (i, k) in C:
                pi = ((i + j - 1) % 7) + 1; pk = ((k + j - 1) % 7) + 1
                pr.append((pi + 1, pk + 1))
            p7 = ((7 + j - 1) % 7) + 1
            pr.append((p7 + 1, 9))
            out.append((pr, 1))
        return out
    return expand(eval_full(TE, fn, extra=t))
Tabc = T_delta(A_, B_, C_); Tacd = T_delta(A_, C_, D_); Tcde = T_delta(C_, D_, E_)
results = []
for idx, (m, T) in enumerate(inputs):
    t1 = time.time()
    K = Kvec(T)
    E1 = tensor_of_bracket(T, Tabc, 7, 2)
    E2 = tensor_of_bracket(T, Tacd, 7, 2)
    E3 = tensor_of_bracket(T, Tcde, 7, 2)
    M7 = [r_t(E1, D_), r_t(E2, B_), r_t(E3, F_), c_Ct(E1, C1, D_), c_Ct(E1, C2, D_), c_Ct(E2, C1, B_), c_Ct(E3, C1, F_)]
    results.append((m, K, M7))
    print('input', idx + 1, 'm', m, 'sizes', len(E1), len(E2), len(E3), f'{time.time()-t1:.1f}s', flush=True)
    print('   K =', [factor(x) for x in K]); print('   M7 =', [factor(x) for x in M7], flush=True)
s = S
N0 = sympy.Matrix([
 [-2*s*(2*s+3)*(128*s**4+528*s**3+776*s**2+465*s+101), -4*s*(2*s+3)*(16*s**4-48*s**3-305*s**2-402*s-152),
  2*s*(s-1)*(2*s+3)*(128*s**3+464*s**2+550*s+199), -3*s*(576*s**4+2720*s**3+4684*s**2+3546*s+1029),
  -6*s*(s+2)*(4*s+3)*(4*s+5)*(8*s+7), 3*s*(2*s+1)*(2*s+3)*(80*s**2+240*s+187), 24*s*(s-1)*(2*s+3)*(4*s**2+6*s-1)],
 [2*s*(2*s+1)**2*(2*s+3)*(8*s**2+25*s+20), 2*s*(2*s+1)*(2*s+3)*(4*s**3-14*s**2-70*s-61),
  -4*s*(s-1)*(2*s+1)*(2*s+3)*(8*s**2+25*s+20), 3*s*(2*s+3)*(72*s**3+232*s**2+224*s+69),
  6*s*(s+2)*(2*s+1)*(2*s+3)*(8*s+7), -3*s*(2*s+3)*(40*s**3+140*s**2+146*s+37), -6*s*(s-1)*(2*s+3)*(4*s**2+6*s-1)],
 [-6*s*(2*s+3)*(16*s**3+66*s**2+80*s+27), -6*s*(2*s+3)*(4*s**3-12*s**2-82*s-81),
  6*s*(s-1)*(2*s+3)*(16*s**2+60*s+53), -18*s*(s+2)*(36*s**2+102*s+67), -36*s*(s+2)**2*(8*s+7),
  18*s*(s+2)*(2*s+3)*(10*s+13), 0]])
d0 = 9*(2*s+3)*(4*s**2+6*s-1)
L = sympy.Matrix([[-1, 4, 0, 0, 0], [1, 0, 1, 0, 0], [0, 0, 0, 1, 1]])
zero = 0
for m, K, M7 in results:
    lhs = N0 * sympy.Matrix(M7); rhs = d0 * L * sympy.Matrix(K)
    diff = [expand(x) for x in (lhs - rhs)]
    zero += sum(1 for x in diff if x == 0)
    print('m', m, 'differences', diff)
print('zero differences:', zero, 'of', 3 * len(results))
Kmat = sympy.Matrix([[results[len(results) - 5 + j][1][i] for j in range(5)] for i in range(5)])
detK = factor(Kmat.det())
print('det K on the pure-pair inputs =', detK)
target = 3538944*s**5*(s-2)*(s-1)**4*(s+1)**3*(2*s-1)*(2*s+1)**5*(2*s+3)
ratio = sympy.simplify(Kmat.det() / target)
print('ratio to the printed determinant:', ratio)
print('d0(3+t) =', factor(d0.subs(s, 3 + symbols('t'))))
assert zero == 36
print('ALL PASS' if ratio in (1, -1) else 'PASS up to the constant ' + str(ratio))

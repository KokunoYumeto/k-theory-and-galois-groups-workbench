# Section "The CM elliptic question after Ishii", subsection "An explicit nonzero
# commutator in finite geometric quotients": the derivations d in D_22 and e, f in D_33
# given by Lyndon coefficient vectors, the Witt dimensions, the boundary equations,
# and the two word coefficients of [d,e](a), [d,f](a) with determinant 96.
from collections import defaultdict
from itertools import permutations
import sympy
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
def is_lyndon(w):
    return all(w < w[i:] for i in range(1, len(w)))
def lyndon_words(na, nb):
    ws = set(''.join(p) for p in permutations('a'*na + 'b'*nb))
    return sorted(w for w in ws if is_lyndon(w))
def bracket(w):
    if len(w) == 1:
        return {(0,) if w == 'a' else (1,): 1}
    for i in range(1, len(w)):
        if is_lyndon(w[i:]):
            u, v = w[:i], w[i:]
            break
    return br(bracket(u), bracket(v))
def tw(s):
    return tuple(0 if ch == 'a' else 1 for ch in s)
# Witt dimensions
dims = {(3, 2): 2, (2, 3): 2, (3, 3): 3, (4, 3): 5, (3, 4): 5, (4, 4): 8}
for (i, j), dval in dims.items():
    ok(len(lyndon_words(i, j)) == dval, f'dim L_{i},{j} = {dval}')
# the printed ordered bases are the Lyndon words in increasing order
ok(lyndon_words(3, 2) == ['aaabb', 'aabab'], 'basis L_32')
ok(lyndon_words(2, 3) == ['aabbb', 'ababb'], 'basis L_23')
ok(lyndon_words(4, 3) == ['aaaabbb', 'aaababb', 'aaabbab', 'aabaabb', 'aababab'], 'basis L_43')
ok(lyndon_words(3, 4) == ['aaabbbb', 'aababbb', 'aabbabb', 'aabbbab', 'abababb'], 'basis L_34')
def comb(words, coeffs):
    P = {}
    for w, c in zip(words, coeffs):
        P = add(P, scal(c, bracket(w)))
    return P
d = {0: comb(['aaabb', 'aabab'], [-2, -1]), 1: comb(['aabbb', 'ababb'], [2, 3])}
B43 = lyndon_words(4, 3); B34 = lyndon_words(3, 4)
e = {0: comb(B43, [1, -5, -6, 1, -2]), 1: comb(B34, [-1, 4, 6, 8, 0])}
f = {0: comb(B43, [-3, -9, -6, -3, -2]), 1: comb(B34, [3, 12, 6, 0, 8])}
def apply(D, P):
    R = defaultdict(int)
    for w, c in P.items():
        for i, letter in enumerate(w):
            for v, cv in D[letter].items():
                R[w[:i] + v + w[i+1:]] += c * cv
    return {w: c for w, c in R.items() if c}
a = {(0,): 1}; b = {(1,): 1}; z = br(a, b)
for name, D in (('d', d), ('e', e), ('f', f)):
    ok(apply(D, z) == {}, f'{name}([a,b]) = 0')
# dim D_rs = dim ker of the boundary map (u,v) -> [u,b] + [a,v], computed by exact rank
def kernel_dim(r, s):
    U = [bracket(w) for w in lyndon_words(r + 1, s)]
    V = [bracket(w) for w in lyndon_words(r, s + 1)]
    imgs = [br(u, b) for u in U] + [br(a, v) for v in V]
    words = sorted({w for P in imgs for w in P})
    M = sympy.Matrix([[P.get(w, 0) for P in imgs] for w in words])
    tgt = len(lyndon_words(r + 1, s + 1))
    return len(imgs) - M.rank(), M.rank() == tgt
k22, surj22 = kernel_dim(2, 2); k33, surj33 = kernel_dim(3, 3)
ok(k22 == 1 and surj22, 'dim D_22 = 1, boundary map surjective')
ok(k33 == 2 and surj33, 'dim D_33 = 2, boundary map surjective')
# e, f independent (last two b-coefficients (8,0) and (0,8))
ok(sympy.Matrix([[8, 0], [0, 8]]).det() != 0, 'e, f independent')
def dbr(D1, D2):
    return {x: add(apply(D1, D2[x]), apply(D2, D1[x]), -1) for x in (0, 1)}
de = dbr(d, e); df = dbr(d, f)
w1 = tw('aaaaabbabbb'); w2 = tw('aaaababbabb')
ok((de[0].get(w1, 0), df[0].get(w1, 0)) == (-2, 6), 'coefficients of aaaaabbabbb')
ok((de[0].get(w2, 0), df[0].get(w2, 0)) == (-22, 18), 'coefficients of aaaababbabb')
ok(sympy.Matrix([[-2, 6], [-22, 18]]).det() == 96, 'det = 96')
# [d,e], [d,f] are derivations of bidegree (5,5) annihilating [a,b]
ok(apply(de, z) == {} and apply(df, z) == {}, '[d,e], [d,f] kill [a,b]')
print('ALL PASS', n)

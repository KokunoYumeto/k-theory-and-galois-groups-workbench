# (1) Xia, Conjecture 4.5: shadows with target N^(q) = PB_3 cap ker(B_3 -> SL_2(Z/q)); brute force for q = 5, 7, 11, 25(partial)
# (2) components with several objects: PSL_2(p), triples (2,3,k)   (3) T^{PB_4} onto, 2m+1 not a unit: PSL_2(41), k = 21, lambda = 3
# fork 2, dd887cb0, Claude Opus 5.5 at effort max, 1 Dec 2026
import itertools, sys
from math import gcd
def mm(A, B, q): return ((A[0]*B[0]+A[1]*B[2]) % q, (A[0]*B[1]+A[1]*B[3]) % q, (A[2]*B[0]+A[3]*B[2]) % q, (A[2]*B[1]+A[3]*B[3]) % q)
def mi(A, q): return (A[3] % q, -A[1] % q, -A[2] % q, A[0] % q)
def mp(A, k, q):
    if k < 0: A, k = mi(A, q), -k
    R = (1, 0, 0, 1)
    while k:
        if k & 1: R = mm(R, A, q)
        A = mm(A, A, q); k >>= 1
    return R
def prod(q, *L):
    R = (1, 0, 0, 1)
    for A in L: R = mm(R, A, q)
    return R
def part1(q):
    U, L = (1, 1, 0, 1), (1, 0, q - 1, 1)
    SL = [(a, b, c, d) for a in range(q) for b in range(q) for c in range(q) for d in range(q) if (a*d-b*c) % q == 1]
    cnt = 0; data = {}; affine = True
    for m in range(2 * q):
        lam = 2 * m + 1
        if gcd(lam, 2 * q) != 1: continue
        s1 = mp(U, lam, q); s2 = mp(L, lam, q); x = mp(U, 2, q); y = mp(L, 2, q); c = (q-1, 0, 0, q-1)
        cm = mp(c, m, q)
        for f in SL:
            fi = mi(f, q); V = prod(q, fi, s2, f)
            if mm(s1, V, q) != prod(q, fi, U, L, mp(x, -m, q), cm): continue
            if mm(V, s1, q) != prod(q, L, U, mp(y, -m, q), cm, f): continue
            cnt += 1
            # D = (lam, beta; 0, 1) with D L D^-1 = V
            ok = False
            for be in range(q):
                li = pow(lam, -1, q)
                D = (lam % q, be, 0, 1); Di = (li, -be * li % q, 0, 1)
                if prod(q, D, L, Di) == V: ok = True; data[(m, be)] = data.get((m, be), 0) + 1
            affine &= ok
    phi = sum(1 for a in range(1, 4*q+1) if gcd(a, 4*q) == 1)
    print('q', q, '|SL_2|', len(SL), 'pairs with hexagons:', cnt, 'expected phi(4q) q =', phi * q, 'all of the form Int(D):', affine, 'distinct (m,beta):', len(data), 'multiplicities', set(data.values()))
for q in (5, 7): part1(q)

# U_M: generators [j], 0<j<M; relations [j]=[-j], [d i] = sum_{j = i mod M/d} [j] for d | M, 1<d<M, 0<i<M/d.  Smith form -> rank and torsion.
# expected: rank r = phi(M)/2 + omega(M) - 1 (M>=3), torsion a 2-group (Kubert; Ennola).   fork 2, dd887cb0, 1 Dec 2026
import sys
from math import gcd
def smith(rows, ncols):
    A = [r[:] for r in rows]; diag = []; m = len(A); r0 = 0; c0 = 0
    while r0 < m and c0 < ncols:
        # find nonzero of least abs
        best = None
        for i in range(r0, m):
            for j in range(c0, ncols):
                if A[i][j] and (best is None or abs(A[i][j]) < abs(A[best[0]][best[1]])): best = (i, j)
                if best and abs(A[best[0]][best[1]]) == 1: break
            if best and abs(A[best[0]][best[1]]) == 1: break
        if best is None: break
        i, j = best
        A[r0], A[i] = A[i], A[r0]
        for row in A: row[c0], row[j] = row[j], row[c0]
        while True:
            p = A[r0][c0]; done = True
            for i in range(r0 + 1, m):
                if A[i][c0]:
                    q = A[i][c0] // p
                    A[i] = [a - q * b for a, b in zip(A[i], A[r0])]
                    if A[i][c0]: A[r0], A[i] = A[i], A[r0]; done = False; break
            if not done: continue
            for j in range(c0 + 1, ncols):
                if A[r0][j]:
                    q = A[r0][j] // p
                    for row in A: row[j] -= q * row[c0]
                    if A[r0][j]:
                        for row in A: row[c0], row[j] = row[j], row[c0]
                        done = False; break
            if done: break
        diag.append(abs(A[r0][c0])); r0 += 1; c0 += 1
    return diag
def phi(n): return sum(1 for a in range(1, n + 1) if gcd(a, n) == 1)
def omega(n):
    s = 0; p = 2
    while n > 1:
        if n % p == 0:
            s += 1
            while n % p == 0: n //= p
        p += 1
    return s
bad = []
for M in range(2, int(sys.argv[1]) + 1):
    rows = []
    for j in range(1, M):
        v = [0] * (M - 1); v[j - 1] += 1; v[(-j) % M - 1] -= 1
        if any(v): rows.append(v)
    for d in range(2, M):
        if M % d: continue
        Mp = M // d
        for i in range(1, Mp):
            v = [0] * (M - 1); v[d * i - 1] += 1
            for j in range(i, M, Mp): v[j - 1] -= 1
            rows.append(v)
    dg = smith(rows, M - 1) if rows else []
    rank = M - 1 - len(dg); tors = sorted(x for x in dg if x != 1)
    r = 1 if M == 2 else phi(M) // 2 + omega(M) - 1
    ok = rank == r and all(x & (x - 1) == 0 for x in tors)
    if not ok: bad.append((M, rank, r, tors))
    if M <= 20 or tors: print(M, 'rank', rank, 'r', r, 'floor(M/2)', M // 2, 'torsion', tors, 'ok' if ok else 'BAD')
print('bad:', bad)

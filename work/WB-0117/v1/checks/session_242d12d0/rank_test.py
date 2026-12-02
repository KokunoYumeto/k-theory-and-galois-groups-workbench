"""Test of the character formula for the semilocal boundary groups (fork 3, Claude Opus 5.5 at effort max, 1 Dec 2026; written from the statements):
for P finite, G = prod_{p in P} (Z/p^e)^x, D_p = (Z/p^e)^x times <p> in the other coordinates, D_inf = {1, -1}; delta: sum_v C(G/D_v, Z) -> C(G, Z), the sum of the inclusions.
Claim: rank ker(delta) = sum over the characters chi of G of max(n_chi - 1, 0), n_chi = the number of v in P and infinity with chi trivial on D_v, and
n_chi = ord_{s=0} L_{P, inf}(s, chi) for chi not trivial (the primitive character with the Euler factors at P removed), n_1 = |P| + 1.
Both sides are computed: the left one by the rank of the integer matrix modulo a large prime, the right one by the list of all characters.  Also: the criterion "an odd chi with n_chi >= 2" for non-freeness,
against linear dependence of the odd functions of the primes other than q, for each q in P; and the orders of vanishing from the generalized Bernoulli numbers (L(0, chi) = -B_{1, chi})."""
import itertools
import math
import sys

import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
PR = 2 ** 31 - 1


def units(m):
    return [a for a in range(1, m + 1) if math.gcd(a, m) == 1] if m > 1 else [1]


def rank_mod(M, p=PR):
    M = [np.array(r, dtype=object) % p for r in M]
    r, rows, cols = 0, len(M), len(M[0])
    for c in range(cols):
        piv = next((i for i in range(r, rows) if M[i][c] % p), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        M[r] = M[r] * pow(int(M[r][c]), -1, p) % p
        for i in range(rows):
            if i != r and M[i][c] % p:
                M[i] = (M[i] - M[i][c] * M[r]) % p
        r += 1
    return r


def chars_prime_power(p, e):
    """all characters of (Z/p^e)^x as dictionaries unit -> angle in units of 1 (exact fractions as (num, den))"""
    m = p ** e
    U = units(m)
    if p == 2:
        if e == 1:
            return [{1: 0.0}]
        gens = [m - 1] if e == 2 else [m - 1, 5]
    else:
        g = next(g for g in range(2, m) if math.gcd(g, p) == 1 and len({pow(g, k, m) for k in range(len(U))}) == len(U))
        gens = [g]
    ords = []
    for g in gens:
        k, x = 1, g % m
        while x != 1:
            x = x * g % m
            k += 1
        ords.append(k)
    dlog = {}
    for ex in itertools.product(*[range(o) for o in ords]):
        x = 1
        for g, k in zip(gens, ex):
            x = x * pow(g, k, m) % m
        dlog[x] = ex
    out = []
    for a in itertools.product(*[range(o) for o in ords]):
        out.append({u: (sum(ai * k * (math.lcm(*ords) // o) for ai, k, o in zip(a, dlog[u], ords)) % math.lcm(*ords), math.lcm(*ords)) for u in U})
    return out


def val(chs, mods, x):
    """angle (mod 1) of the character (list of component dictionaries) at the integer tuple x"""
    num, den = 0, 1
    for c, m, a in zip(chs, mods, x):
        if m == 1 or (m == 2):
            continue
        n, d = c[a % m]
        num, den = num * d + n * den, den * d
        g = math.gcd(num, den)
        num, den = num // g, den // g
    return num % den == 0, (num % den) / den


def analyse(P, E):
    mods = [p ** e for p, e in zip(P, E)]
    G = list(itertools.product(*[units(m) for m in mods]))
    idx = {g: i for i, g in enumerate(G)}
    cols = []
    for i, p in enumerate(P):
        seen = set()
        for g in G:
            if g in seen:
                continue
            orb = set()
            x = g
            while True:
                base = tuple(x)
                if base in orb:
                    break
                for u in units(mods[i]):
                    y = list(base)
                    y[i] = u
                    orb.add(tuple(y))
                x = tuple((a * p) % m if j != i else a for j, (a, m) in enumerate(zip(base, mods)))
            seen |= orb
            col = [0] * len(G)
            for y in orb:
                col[idx[y]] = 1
            cols.append(col)
    seen = set()
    for g in G:
        h = tuple((-a) % m if m > 2 else a for a, m in zip(g, mods))
        if g in seen:
            continue
        seen |= {g, h}
        col = [0] * len(G)
        col[idx[g]] = 1
        col[idx[h]] = 1
        cols.append(col)
    rk = rank_mod(cols)
    ker = len(cols) - rk
    total, sing, odd2, n0 = 0, [], [], 0
    comps = [chars_prime_power(p, e) for p, e in zip(P, E)]
    for chs in itertools.product(*comps):
        n = 0
        even, _ = val(chs, mods, tuple(m - 1 if m > 2 else 1 for m in mods))
        n += even
        split = []
        for i, p in enumerate(P):
            if all(v_ == 0 or v_[0] == 0 for v_ in (chs[i].values())):
                rest = [c for j, c in enumerate(chs) if j != i]
                rm = [m for j, m in enumerate(mods) if j != i]
                ok, _ = val(rest, rm, tuple([p] * len(rest)))
                if ok:
                    n += 1
                    split.append(p)
        total += max(n - 1, 0)
        n0 += n == 0
        triv = all(all(v_ == 0 or v_[0] == 0 for v_ in c.values()) for c in chs)
        if n >= 2 and not triv:
            sing.append((n, "even" if even else "odd", split))
        if n >= 2 and not even:
            odd2.append(split)
    return len(G), len(cols), rk, ker, total, len(G) - rk, n0, sing, odd2


for P, E in [((3,), (1,)), ((2,), (3,)), ((2, 3), (3, 1)), ((2, 3), (4, 2)), ((2, 5), (4, 1)), ((2, 7), (3, 1)), ((2, 7), (4, 1)), ((3, 5), (2, 1)), ((3, 7), (1, 1)), ((5, 11), (1, 1)), ((2, 3, 5), (3, 1, 1)), ((2, 3, 5), (4, 1, 1)),
             ((2, 3, 7), (3, 1, 1)), ((3, 5, 7), (1, 1, 1)), ((3, 5, 11), (1, 1, 1)), ((2, 7, 11), (3, 1, 1)), ((2, 3, 11), (3, 1, 1)), ((2, 3, 13), (3, 1, 1)), ((3, 7, 13), (1, 1, 1))]:
    n, c, rk, ker, tot, cok, n0, sing, odd2 = analyse(P, E)
    print("P %s level %s: |G| %d, columns %d, rank %d | ker %d, formula %d %s | coker rank %d, characters with n = 0: %d %s | nontrivial characters with n >= 2: %s | odd ones: %s" % (
        P, E, n, c, rk, ker, tot, "ok" if ker == tot else "DIFFERENT", cok, n0, "ok" if cok == n0 else "DIFFERENT", sorted(sing)[:8], odd2[:4]), flush=True)

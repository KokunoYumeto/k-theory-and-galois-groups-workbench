"""Exhaustively verify the exact UT3 finite pair obstruction.

This verifies the finite pair system defined in VOL_I_A_TOWER_ut3_obstruction.md.
It does not identify that system with any other author's GT-shadow convention.
"""

from collections import Counter
from itertools import product


def mul(u, v, m):
    a, b, c = u
    d, e, f = v
    return ((a + d) % m, (b + e) % m, (c + f + a * e) % m)


def inverse(u, m):
    a, b, c = u
    return (-a % m, -b % m, (-c + a * b) % m)


def power(u, n, m):
    a, b, c = u
    return (n * a % m, n * b % m, (n * c + n * (n - 1) // 2 * a * b) % m)


def comm(u, v, m):
    a, b, _ = u
    d, e, _ = v
    return (0, 0, (a * e - d * b) % m)


def swap(u, m):
    a, b, c = u
    return (b, a, (a * b - c) % m)


def rotate(u, m):
    a, b, c = u
    return (-b % m, (a - b) % m,
            (c - a * b + b * (b - 1) // 2) % m)


def verify_group(m):
    q = list(product(range(m), repeat=3))
    one = (0, 0, 0)
    x, y, c = (1, 0, 0), (0, 1, 0), (0, 0, 1)
    z = inverse(mul(x, y, m), m)
    assert comm(x, y, m) == c
    assert swap(x, m) == y and swap(y, m) == x
    assert rotate(x, m) == y and rotate(y, m) == z
    assert swap(c, m) == inverse(c, m)
    assert rotate(c, m) == c
    assert len({swap(u, m) for u in q}) == len(q)
    assert len({rotate(u, m) for u in q}) == len(q)
    for u in q:
        assert power(u, m, m) == one
        assert swap(swap(u, m), m) == u
        assert rotate(rotate(rotate(u, m), m), m) == u
    for u in q:
        for v in q:
            uv = mul(u, v, m)
            assert swap(uv, m) == mul(swap(u, m), swap(v, m), m)
            assert rotate(uv, m) == mul(rotate(u, m), rotate(v, m), m)
    commutators = {comm(u, v, m) for u in q for v in q}
    expected_derived = {(0, 0, t) for t in range(m)}
    assert commutators == expected_derived
    pairs = []
    for a in sorted(expected_derived):
        cycle2 = mul(swap(a, m), a, m)
        cycle3 = mul(mul(rotate(rotate(a, m), m), rotate(a, m), m), a, m)
        # E_a fixes both generators because a is central.
        assert mul(mul(inverse(a, m), y, m), a, m) == y
        if cycle2 == one and cycle3 == one:
            pairs.append(a)
    print(f"m={m}: |Q_m|={len(q)}; s,r are automorphisms; "
          f"s^2=r^3=1; A_m central exponents={[a[2] for a in pairs]}")
    return q, pairs


print("Exact direct finite pair system; no identification with other shadow conventions.")
q3, a3 = verify_group(3)
q9, a9 = verify_group(9)


def reduce3(u):
    return tuple(t % 3 for t in u)


for u in q9:
    for v in q9:
        assert reduce3(mul(u, v, 9)) == mul(reduce3(u), reduce3(v), 3)
counts = Counter(map(reduce3, q9))
assert set(counts) == set(q3) and set(counts.values()) == {27}
assert a3 == [(0, 0, 0), (0, 0, 1), (0, 0, 2)]
assert a9 == [(0, 0, 0), (0, 0, 3), (0, 0, 6)]
assert set(map(reduce3, a9)) == {(0, 0, 0)}
print("Q_9 -> Q_3 is a surjective homomorphism with fibers of size 27.")
print("A_9 -> A_3 has singleton image, the identity pair.")
print("The two nonidentity A_3 pairs have no A_9 lift, hence no H1 lift.")

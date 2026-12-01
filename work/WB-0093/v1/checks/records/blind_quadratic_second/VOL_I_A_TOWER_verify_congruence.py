"""Check the matrix algebra in the isolated reconstruction record.

This enumerates finite matrices. It does not construct a profinite word f and
does not claim that every enumerated matrix is the image of an element of H.
"""

from math import gcd


def mul(a, b, p):
    return (
        (a[0] * b[0] + a[1] * b[2]) % p,
        (a[0] * b[1] + a[1] * b[3]) % p,
        (a[2] * b[0] + a[3] * b[2]) % p,
        (a[2] * b[1] + a[3] * b[3]) % p,
    )


def det(a, p):
    return (a[0] * a[3] - a[1] * a[2]) % p


def inv(a, p):
    t = pow(det(a, p), -1, p)
    return (t * a[3] % p, -t * a[1] % p,
            -t * a[2] % p, t * a[0] % p)


def power(a, n, p):
    out = (1, 0, 0, 1)
    if n < 0:
        a, n = inv(a, p), -n
    while n:
        if n & 1:
            out = mul(out, a, p)
        a = mul(a, a, p)
        n >>= 1
    return out


def conj(a, b, p):
    return mul(mul(a, b, p), inv(a, p), p)


def solution_matrices(p):
    """All symmetric determinant-one matrices over F_p."""
    for a in range(p):
        for b in range(p):
            if a:
                yield (a, b, b, (1 + b * b) * pow(a, -1, p) % p)
            elif (-b * b) % p == 1:
                for d in range(p):
                    yield (a, b, b, d)


def expected_matrix(lam, b, p):
    ell = lam % p
    eps = (-1) ** ((lam - 1) // 2)
    return (eps * pow(ell, -1, p) % p, b, b,
            eps * ell * (1 + b * b) % p)


def affine_matrix(lam, b, p):
    ell = lam % p
    eps = (-1) ** ((lam - 1) // 2)
    return (ell, -eps * ell * b % p, 0, 1)


def verify(p):
    one = (1, 0, 0, 1)
    x = (1, 2 % p, 0, 1)
    y = (1, 0, -2 % p, 1)
    z = inv(mul(x, y, p), p)
    s = (0, 1, -1 % p, 0)
    r = (0, 1, -1 % p, 1)
    r2 = mul(r, r, p)
    assert conj(s, x, p) == y
    assert conj(s, y, p) == x
    assert conj(r, x, p) == y
    assert conj(r, y, p) == tuple(-t % p for t in z)
    assert power(r, 3, p) == (-1 % p, 0, 0, -1 % p)
    matrices = list(solution_matrices(p))
    multipliers = [n for n in range(1, 4 * p) if gcd(n, 4 * p) == 1]
    checked = 0
    for lam in multipliers:
        d = (lam - 1) // 2
        found = set()
        for f in matrices:
            assert mul(conj(s, f, p), f, p) == one
            terms = [conj(r2, f, p), power(z, d, p),
                     conj(r, f, p), power(y, d, p), f, power(x, d, p)]
            value = one
            for term in terms:
                value = mul(value, term, p)
            if value == one:
                found.add(f)
            checked += 1
        expected = {expected_matrix(lam, b, p) for b in range(p)}
        assert found == expected, (p, lam, found ^ expected)
        for b in range(p):
            f = expected_matrix(lam, b, p)
            t = affine_matrix(lam, b, p)
            assert conj(t, x, p) == power(x, lam, p)
            assert conj(t, y, p) == conj(inv(f, p), power(y, lam, p), p)
    print(f"p={p}: {len(multipliers)} multiplier classes; "
          f"{checked} symmetric SL2 matrices checked; "
          f"exactly {p} solutions for every multiplier; affine identity verified")


print("Finite matrix verification only; no full-profinite realization claim.")
for prime in (3, 5, 7, 11, 17, 29):
    verify(prime)

"""Check the independently constructed conductor-12 normalizer character.

GPT-6 Astra Pro, 30 November 2026.  This checks the finite algebraic normalizer
at p=5.  It makes no assertion about the image of H or P in that normalizer.
"""

from itertools import product

P = 5
ZERO = (0, 0)
ONE = (1, 0)


def kmul(a, b):
    return ((a[0] * b[0] + 3 * a[1] * b[1]) % P,
            (a[0] * b[1] + a[1] * b[0]) % P)


def knorm(a):
    return (a[0] * a[0] - 3 * a[1] * a[1]) % P


def kinv(a):
    n_inv = pow(knorm(a), -1, P)
    return a[0] * n_inv % P, -a[1] * n_inv % P


def kscale(n, a):
    return n * a[0] % P, n * a[1] % P


def kfrob(a):
    return a[0], -a[1] % P


def parity(a):
    return 0 if pow(knorm(a), (P - 1) // 2, P) == 1 else 1


def apply(a, mu, e, f, vector):
    u, v = vector[:2], vector[2:]
    if f:
        u, v = v, kscale(-1, u)
    if e:
        u, v = kfrob(u), kfrob(v)
    u = kmul(a, u)
    v = kscale(mu, kmul(kinv(a), v))
    return u + v


def matrix(a, mu, e, f):
    columns = [apply(a, mu, e, f, tuple(int(i == j) for i in range(4)))
               for j in range(4)]
    return tuple(tuple(columns[j][i] for j in range(4)) for i in range(4))


def mmul(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(4)) % P
                       for j in range(4)) for i in range(4))


def main():
    field_units = [a for a in product(range(P), repeat=2) if a != ZERO]
    matrices = {}
    for a in field_units:
        for mu, e, f in product(range(1, P), range(2), range(2)):
            m = matrix(a, mu, e, f)
            assert m not in matrices
            matrices[m] = parity(a)
    assert len(matrices) == 4 * (P * P - 1) * (P - 1)
    for a, char_a in matrices.items():
        for b, char_b in matrices.items():
            assert matrices[mmul(a, b)] == char_a ^ char_b
    print("prime:", P)
    print("normalizer order:", len(matrices))
    print("character homomorphism checked on all ordered pairs")
    print("nonzero character values in the algebraic normalizer:",
          sum(matrices.values()))
    print("No claim is made that these elements lift to H or vanish on P.")


if __name__ == "__main__":
    main()

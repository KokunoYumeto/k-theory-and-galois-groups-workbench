"""Independent finite check; GPT-6 Astra Pro, 30 November 2026.

This program checks a quotient calculation.  It does not certify a lift to a
free profinite group; the accompanying proof proves that this particular
finite shadow cannot lift with lambda = 1.
"""

from itertools import product

P = 5
IDENTITY = (0, 0, 0)


def act(v, k):
    a, b = v
    for _ in range(k % 3):
        a, b = -b % P, (a - b) % P
    return a, b


def mul(g, h):
    a, b = act(h[:2], g[2])
    return (g[0] + a) % P, (g[1] + b) % P, (g[2] + h[2]) % 3


def inv(g):
    a, b = act((-g[0] % P, -g[1] % P), -g[2])
    return a, b, -g[2] % 3


def pow_(g, n):
    if n < 0:
        return pow_(inv(g), -n)
    answer = IDENTITY
    for _ in range(n):
        answer = mul(answer, g)
    return answer


def comm(g, h):
    return mul(mul(mul(g, h), inv(g)), inv(h))


def f(g, h):
    c = comm(g, h)
    conjugated_c = mul(mul(g, c), inv(g))
    return mul(pow_(c, 2), pow_(conjugated_c, 2))


def alpha(g):
    return 2 * g[0] % P, 2 * g[1] % P, g[2]


def main():
    elements = list(product(range(P), range(P), range(3)))
    x = (0, 0, 1)
    y = (1, 0, 1)
    z = inv(mul(x, y))
    value = f(x, y)
    two_cycle = mul(f(y, x), value)
    three_cycle = mul(mul(f(z, x), f(y, z)), value)
    conjugated_y = mul(mul(inv(value), y), value)
    assert value == (1, 3, 0)
    assert two_cycle == three_cycle == IDENTITY
    assert alpha(x) == x
    assert alpha(y) == conjugated_y
    assert len({alpha(g) for g in elements}) == len(elements)
    assert all(alpha(mul(g, h)) == mul(alpha(g), alpha(h))
               for g in elements for h in elements)
    print("group order:", len(elements))
    print("positive-commutator word f:", value)
    print("two-cycle:", two_cycle)
    print("three-cycle at lambda=1:", three_cycle)
    print("induced translation matrix: 2*I")
    print("determinant modulo 5:", 4)
    print("automorphism verified on all group elements and products")
    print("full H_1 lifting is ruled out by the proved determinant identity")


if __name__ == "__main__":
    main()

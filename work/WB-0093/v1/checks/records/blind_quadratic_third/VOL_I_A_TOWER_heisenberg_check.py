"""Exact finite check for the independently reconstructed lifting obstruction.

Author: GPT-6 Astra Pro (OpenAI).
Reasoning effort inherited and not exposed.
No external data or mathematical package is used.
"""


def check(modulus):
    # (a,b,t) represents [[1,a,t],[0,1,b],[0,0,1]].
    one = (0, 0, 0)

    def mul(u, v):
        a, b, t = u
        c, d, w = v
        return ((a + c) % modulus, (b + d) % modulus,
                (t + w + a * d) % modulus)

    def inv(u):
        a, b, t = u
        return ((-a) % modulus, (-b) % modulus,
                (a * b - t) % modulus)

    def power(u, exponent):
        result = one
        for _ in range(exponent % modulus):
            result = mul(result, u)
        return result

    def comm(u, v):
        return mul(mul(mul(u, v), inv(u)), inv(v))

    x, y = (1, 0, 0), (0, 1, 0)
    z = inv(mul(x, y))
    c = comm(x, y)
    assert c == (0, 0, 1)
    assert comm(z, x) == comm(y, z) == c
    admissible = []
    for k in range(modulus):
        f_xy = power(comm(x, y), k)
        f_yx = power(comm(y, x), k)
        f_zx = power(comm(z, x), k)
        f_yz = power(comm(y, z), k)
        two_cycle = mul(f_yx, f_xy) == one
        three_cycle = mul(mul(f_zx, f_yz), f_xy) == one
        # At lambda=1 this conjugation is the identity, so invertibility
        # is checked on the displayed generating pair.
        assert mul(mul(inv(f_xy), y), f_xy) == y
        if two_cycle and three_cycle:
            admissible.append(k)
    assert admissible == [k for k in range(modulus) if (3 * k) % modulus == 0]
    return admissible


if __name__ == "__main__":
    at_3 = check(3)
    at_9 = check(9)
    print("UT_3(Z/3), lambda=1, admissible commutator exponents:", at_3)
    print("UT_3(Z/9), lambda=1, admissible commutator exponents:", at_9)
    print("Reductions from modulus 9 to modulus 3:", sorted({k % 3 for k in at_9}))
    assert at_3 == [0, 1, 2]
    assert at_9 == [0, 3, 6]
    assert {k % 3 for k in at_9} == {0}
    print("The finite pair with exponent 1 at modulus 3 has no lambda=1 lift to modulus 9.")

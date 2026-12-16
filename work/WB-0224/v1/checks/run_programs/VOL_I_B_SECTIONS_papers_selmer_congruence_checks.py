"""Enumerate the two-generator Legendre images and their commutator groups."""
from collections import deque


def finite_image(modulus):
    identity = (1, 0, 0, 1)
    def mul(g, h):
        a, b, c, d = g
        e, f, r, s = h
        return tuple(x % modulus for x in (a*e+b*r, a*f+b*s, c*e+d*r, c*f+d*s))
    def inv(g):
        a, b, c, d = g
        return tuple(x % modulus for x in (d, -b, -c, a))
    def generate(gens):
        result = {identity}
        queue = deque([identity])
        while queue:
            x = queue.popleft()
            for g in gens:
                y = mul(x, g)
                if y not in result:
                    result.add(y)
                    queue.append(y)
        return result
    x = (1, 2 % modulus, 0, 1)
    y = (1, 0, -2 % modulus, 1)
    full = generate((x, y))
    comm = mul(mul(x, y), inv(mul(y, x)))
    orbit = {mul(mul(g, comm), inv(g)) for g in full}
    derived = generate(orbit)
    return len(full), len(derived), len(full) // len(derived)


if __name__ == '__main__':
    for m, expected in ((16, (256, 4, 64)), (32, (2048, 32, 64)),
                        (3, (24, 8, 3)), (5, (120, 120, 1)),
                        (7, (336, 336, 1))):
        actual = finite_image(m)
        assert actual == expected
        print(f'level {m}: |H|={actual[0]}, |[H,H]|={actual[1]}, |H^ab|={actual[2]}')

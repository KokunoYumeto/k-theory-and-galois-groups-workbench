"""Finite-field verification of the rank-one cover calculations."""


def polynomial_remainder(a, b):
    while a and a.bit_length() >= b.bit_length():
        a ^= b << (a.bit_length() - b.bit_length())
    return a


def polynomial_gcd(a, b):
    while b:
        a, b = b, polynomial_remainder(a, b)
    return a


class Field:
    def __init__(self, degree):
        self.degree = degree
        self.q = 1 << degree
        for poly in range(self.q + 1, 2 * self.q, 2):
            self.poly = poly
            if self.is_irreducible():
                break
        else:
            raise ArithmeticError('No irreducible modulus')

    def mul(self, a, b):
        z = 0
        while b:
            if b & 1:
                z ^= a
            b >>= 1
            a <<= 1
            if a & self.q:
                a ^= self.poly
        return z

    def power(self, a, exponent):
        if exponent < 0:
            if not a:
                raise ZeroDivisionError
            exponent %= self.q - 1
        value = 1
        while exponent:
            if exponent & 1:
                value = self.mul(value, a)
            a = self.mul(a, a)
            exponent >>= 1
        return value

    def is_irreducible(self):
        x = polynomial_remainder(2, self.poly)
        z = x
        for i in range(1, self.degree + 1):
            z = self.mul(z, z)
            if 2 * i <= self.degree and polynomial_gcd(z ^ x, self.poly) != 1:
                return False
        return z == x

    def trace(self, x):
        y = 0
        for _ in range(self.degree):
            y ^= x
            x = self.mul(x, x)
        assert y in (0, 1)
        return y


def audit(m):
    f = Field(m)
    q = f.q
    as_roots = {}
    for d in range(q):
        as_roots.setdefault(f.mul(d, d) ^ d, []).append(d)
    positive = 0
    for a in range(1, q):
        b, r = f.power(a, -16), f.power(a, 4)
        d_values = as_roots.get(f.mul(b, r), [])
        assert len(d_values) == 2 * (1 - f.trace(f.power(a, -3)))
        positive += bool(d_values)
    charsum = 0 if m % 2 else -2 * (-2) ** (m // 2)
    assert (positive, q - 1 - positive) == ((q + charsum) // 2 - 1, (q - charsum) // 2)
    print(f'q={q}: split and conjugate theta pairs {positive}, {q - 1 - positive}')
    if m not in (1, 2, 4, 8):
        return
    h_count = 1
    for t in range(q):
        rhs = f.power(t, 5) ^ f.power(t, 3) ^ t ^ 1
        h_count += len(as_roots.get(rhs, []))
    print(f'  H(1,1) point count {h_count}')
    assert h_count == {1: 3, 2: 9, 4: 25, 8: 289}[m]


def quotient_identities():
    f = Field(4)
    power, mul = f.power, f.mul
    samples = 0
    targets = {}
    for a in range(1, f.q):
        r, b = power(a, 4), power(a, -16)
        ds = [d for d in range(f.q) if power(d, 2) ^ d == mul(b, r)]
        for beta in range(1, f.q):
            if power(beta, 5) != b:
                continue
            for d in ds:
                for u in range(f.q):
                    rhs = mul(b, power(u, 5)) ^ mul(a, power(u, 3)) ^ u
                    for v in range(f.q):
                        if (power(v, 2) ^ mul(power(u, 2), v)) != rhs:
                            continue
                        fv = v ^ mul(d, power(u, 2)) ^ mul(a, u) ^ power(a, 2)
                        fv_conjugate = fv ^ power(u, 2)
                        assert mul(fv, fv_conjugate) == mul(b, power(u ^ r, 5))
                        for w in range(1, f.q):
                            if power(w, 5) != fv:
                                continue
                            s = mul(beta, u ^ r)
                            cap_u = w ^ mul(s, power(w, -1))
                            if not cap_u:
                                continue
                            t = power(cap_u, -1)
                            linear = mul(1 ^ mul(power(beta, 2), cap_u), u)
                            y = mul(linear, mul(power(beta, -1), power(t, 3)))
                            y ^= mul(mul(beta, r), power(t, 2))
                            rhs_h = mul(power(r, 2), power(t, 5))
                            rhs_h ^= mul(mul(r, power(beta, -1)), power(t, 3))
                            rhs_h ^= mul(power(beta, -2), t) ^ 1
                            assert (power(y, 2) ^ y) == rhs_h
                            scale = mul(power(a, 6), power(beta, 2))
                            scaled_t = mul(t, power(scale, -1))
                            reduced_rhs = power(scaled_t, 5) ^ power(scaled_t, 3) ^ scaled_t
                            assert rhs_h == (mul(power(a, 6), reduced_rhs) ^ 1)
                            targets.setdefault((a, b), set()).add((t, y))
                            samples += 1
    print(f'F16 reflection/norm identities: {samples} affine points with nonzero denominators; {len(targets)} coefficient pairs')
    assert samples and targets


if __name__ == '__main__':
    for degree in range(1, 10):
        audit(degree)
    quotient_identities()

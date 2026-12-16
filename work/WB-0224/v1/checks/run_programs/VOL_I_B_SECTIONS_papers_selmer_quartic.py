"""Complete dyadic quartic all-twists test via the signed-relation formula."""
from fractions import Fraction as F
from itertools import combinations
from math import prod


def v2(x):
    x = F(x)
    def power(a):
        a = abs(a)
        return (a & -a).bit_length() - 1
    return power(x.numerator) - power(x.denominator)


def power_class(x):
    x = F(x)
    exponent = v2(x)
    unit = x / F(2) ** exponent
    return exponent % 4, unit.numerator * pow(unit.denominator, -1, 16) % 16


def quotient(a, b):
    return (a[0] - b[0]) % 4, a[1] * pow(b[1], -1, 16) % 16


def hilbert(a, b):
    ex, u = a
    ey, v = b
    return ((u - 1) // 2 * ((v - 1) // 2)
            + ex * ((v * v - 1) // 8) + ey * ((u * u - 1) // 8)) % 2


def image(marking):
    # Integral scale; 1+16Z_2 is the subgroup of fourth powers in Z_2^x.
    scalar = F(2) ** max(0, -min(v2(x) for x in marking if x))
    marks = [scalar * x for x in marking]
    depth = max(v2(a - b) for a, b in combinations(marks, 2))
    cutoff = depth + 4
    # Store a rational centre for each row.
    obtained = {}
    def insert(y):
        t = y / scalar
        if t not in marking:
            row = tuple(power_class(t - d) for d in marking)
            obtained.setdefault(row, t)
    for residue in range(2 ** (depth + 12)):
        y = F(residue, 16)
        if any(y == d or v2(y - d) >= cutoff for d in marks):
            continue
        insert(y)
    for exponent in range(4):
        for unit in range(1, 16, 2):
            insert(F(unit) * F(2) ** (-8 + exponent))
            v = cutoff + (exponent - cutoff) % 4
            for d in marks:
                insert(d + F(unit) * F(2) ** v)
    return obtained


def check(old, c):
    points = image([*old, c])
    grouped = {}
    for row, centre in points.items():
        grouped.setdefault(row[:-1], {})[row[-1]] = centre
    for a, columns in grouped.items():
        if len(columns) < 2:
            continue
        ratios = [quotient(power_class(c - d), ai) for d, ai in zip(old, a)]
        for count in range(1, len(old) + 1):
            for subset in combinations(range(len(old)), count):
                exponent = sum(ratios[i][0] for i in subset)
                unit = -prod(ratios[i][1] for i in subset) % 16
                if exponent % 2 or unit % 8 != 1:
                    continue
                for root_unit in range(1, 8, 2):
                    if root_unit ** 2 % 16 != unit:
                        continue
                    character = (1 + exponent // 2, root_unit)
                    ev = [(hilbert(b, character), t) for b, t in columns.items()]
                    for value, t in ev:
                        if value != ev[0][0]:
                            return len(points), len(grouped), (ev[0][1], t, subset, character)
    return len(points), len(grouped), None


if __name__ == '__main__':
    examples = [
        ('two old marks, asymmetric new mark', [F(0), F(1)], F(3, 7), True),
        ('harmonic configuration', [F(0), F(1), F(1, 2)], F(2), True),
        ('three-mark counterexample', [F(4, 15), F(-64, 15), F(869, 868)], F(1), False),
        ('pointed negative example', [F(-7, 4), F(4, 15), F(64)], F(1), False),
        ('three consecutive old marks', [F(0), F(1), F(2)], F(3), None),
    ]
    for description, marks, c, expected in examples:
        rows, groups, witness = check(marks, c)
        print(description, 'rows', rows, 'old rows', groups, 'constant', witness is None)
        if witness: print('  distinguishing centres, subset indices, Hilbert argument:', witness)
        if expected is not None:
            assert (witness is None) == expected

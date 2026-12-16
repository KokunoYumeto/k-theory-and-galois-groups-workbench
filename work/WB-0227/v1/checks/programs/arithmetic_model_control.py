#!/usr/bin/env python3
"""Exact controls for 2*y = x*(x-1), not a test of the general theorem.

Runtime dependencies: Python 3 standard library only (itertools, json, sys).
Input: one JSON file with moduli and integer_power_radius.
Output: one complete deterministic JSON report on stdout; no files are read
other than the supplied input, and this program itself writes no files.
"""

import itertools
import json
import sys


VARIABLES = ("x", "y", "a", "b", "c", "d", "t", "u")
ZERO_EXP = (0,) * len(VARIABLES)


def const(n):
    return {ZERO_EXP: n} if n else {}


def var(i):
    exponent = [0] * len(VARIABLES)
    exponent[i] = 1
    return {tuple(exponent): 1}


def add(*polynomials):
    result = {}
    for polynomial in polynomials:
        for exponent, coefficient in polynomial.items():
            result[exponent] = result.get(exponent, 0) + coefficient
    return {e: c for e, c in result.items() if c}


def scale(n, polynomial):
    return {e: n * c for e, c in polynomial.items() if n * c}


def sub(a, b):
    return add(a, scale(-1, b))


def mul(a, b):
    result = {}
    for ea, ca in a.items():
        for eb, cb in b.items():
            exponent = tuple(x + y for x, y in zip(ea, eb))
            result[exponent] = result.get(exponent, 0) + ca * cb
    return {e: c for e, c in result.items() if c}


def square(a):
    return mul(a, a)


def relation(x, y):
    return add(scale(2, y), scale(-1, square(x)), x)


def symbolic_controls():
    x, y, a, b, c, d, t, u = map(var, range(len(VARIABLES)))
    residuals = {
        "relation_preserved_by_product": sub(
            relation(add(x, a), add(y, b, mul(x, a))),
            add(relation(x, y), relation(a, b)),
        ),
        "relation_preserved_by_inverse": sub(
            relation(scale(-1, x), add(y, x)), relation(x, y)
        ),
        "inverse_product_second_coordinate_equals_relation": sub(
            add(y, y, x, scale(-1, square(x))), relation(x, y)
        ),
        "associativity_second_coordinate": sub(
            add(y, b, mul(x, a), d, mul(add(x, a), c)),
            add(y, b, d, mul(a, c), mul(x, add(a, c))),
        ),
        "interpolating_map_satisfies_relation": relation(
            scale(2, t), sub(scale(2, square(t)), t)
        ),
        "interpolating_map_addition_first_coordinate": sub(
            scale(2, add(t, u)), add(scale(2, t), scale(2, u))
        ),
        "interpolating_map_addition_second_coordinate": sub(
            sub(scale(2, square(add(t, u))), add(t, u)),
            add(sub(scale(2, square(t)), t),
                sub(scale(2, square(u)), u), scale(4, mul(t, u))),
        ),
    }
    for name, residual in residuals.items():
        assert residual == {}, (name, residual)
    return [{"name": name, "nonzero_residual_coefficients": []}
            for name in sorted(residuals)]


def product(p, q, modulus=None):
    x, y = p
    a, b = q
    value = (x + a, y + b + x * a)
    return tuple(z % modulus for z in value) if modulus else value


def inverse(p, modulus=None):
    x, y = p
    value = (-x, y + x)
    return tuple(z % modulus for z in value) if modulus else value


def power(p, exponent, modulus=None):
    if exponent < 0:
        p = inverse(p, modulus)
        exponent = -exponent
    result = (0, 0)
    for _ in range(exponent):
        result = product(result, p, modulus)
    return result


def interpolate(t, modulus):
    return (2 * t % modulus, (2 * t * t - t) % modulus)


def finite_control(modulus):
    points = [(x, y) for x in range(modulus) for y in range(modulus)
              if (2 * y - x * (x - 1)) % modulus == 0]
    point_set = set(points)
    for p in points:
        assert product(p, (0, 0), modulus) == p
        assert inverse(p, modulus) in point_set
        assert product(p, inverse(p, modulus), modulus) == (0, 0)
    for p, q in itertools.product(points, repeat=2):
        assert product(p, q, modulus) in point_set
        assert product(p, q, modulus) == product(q, p, modulus)
    for p, q, r in itertools.product(points, repeat=3):
        assert product(product(p, q, modulus), r, modulus) == product(
            p, product(q, r, modulus), modulus)
    for a, b in itertools.product(range(modulus), repeat=2):
        assert interpolate(a, modulus) in point_set
        assert interpolate((a + b) % modulus, modulus) == product(
            interpolate(a, modulus), interpolate(b, modulus), modulus)
    g = (1 % modulus, 0)
    order = next(n for n in range(1, len(points) + 1)
                 if power(g, n, modulus) == (0, 0))
    g_squared = power(g, 2, modulus)
    assert interpolate(1, modulus) == g_squared
    return {
        "modulus": modulus,
        "point_count": len(points),
        "point_pairs_checked": len(points) ** 2,
        "point_triples_checked": len(points) ** 3,
        "additive_pairs_checked": modulus ** 2,
        "generator_order": order,
        "generator_square": list(g_squared),
        "interpolating_value_at_one": list(interpolate(1, modulus)),
        "all_assertions_passed": True,
    }


def main():
    if len(sys.argv) != 2:
        raise SystemExit("usage: arithmetic_model_control.py INPUT.json")
    with open(sys.argv[1], encoding="utf-8") as input_file:
        supplied = json.load(input_file)
    assert set(supplied) == {"moduli", "integer_power_radius"}
    assert all(isinstance(n, int) and n >= 2 for n in supplied["moduli"])
    radius = supplied["integer_power_radius"]
    assert isinstance(radius, int) and radius >= 0
    integer_values = []
    for n in range(-radius, radius + 1):
        actual = power((1, 0), n)
        expected = (n, n * (n - 1) // 2)
        assert actual == expected
        integer_values.append({"exponent": n, "coordinates": list(actual)})
    finite = [finite_control(n) for n in supplied["moduli"]]
    mod_two = next(report for report in finite if report["modulus"] == 2)
    assert mod_two["generator_square"] == [0, 1]
    report = {
        "purpose": "Exact algebra and finite controls for one explicit group model; not a proof of the general theorem.",
        "runtime": {
            "python_version": sys.version.split()[0],
            "dependencies": ["Python 3 standard library: itertools, json, sys"],
        },
        "input": supplied,
        "symbolic_integer_polynomial_controls": symbolic_controls(),
        "integer_power_controls": integer_values,
        "finite_ring_controls": finite,
        "characteristic_two_obstruction": {
            "two_times_one_in_additive_F2": 0,
            "generator_square_in_G_F2": [0, 1],
            "identity_in_G_F2": [0, 0],
            "generator_is_not_killed_by_two": True,
        },
        "all_assertions_passed": True,
    }
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

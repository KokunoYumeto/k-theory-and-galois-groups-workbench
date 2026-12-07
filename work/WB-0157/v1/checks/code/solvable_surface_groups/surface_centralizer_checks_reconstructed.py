#!/usr/bin/env python3
"""Fresh definition-based surface checks; not recovery/replay of absent old code.

Written after reading the supplied mathematical definitions. Standard library
only. These finite computations prove no compact inverse-limit or all-depth
profinite assertion. Run with --input input.json --output results.json.
"""
from argparse import ArgumentParser
from collections import deque
from hashlib import sha256
from itertools import product, combinations
from math import gcd, prod
from pathlib import Path
import json
import platform


def rank_basis(rows, p):
    basis = {}
    for raw in rows:
        row = [a % p for a in raw]
        for j in sorted(basis):
            if row[j]:
                c = row[j]
                row = [(a - c*b) % p for a, b in zip(row, basis[j])]
        pivot = next((j for j, a in enumerate(row) if a), None)
        if pivot is not None:
            inv = pow(row[pivot], -1, p)
            basis[pivot] = [(a*inv) % p for a in row]
    return basis


def reduce_vector(raw, basis, p):
    row = [a % p for a in raw]
    for j in sorted(basis):
        if row[j]:
            c = row[j]
            row = [(a-c*b) % p for a, b in zip(row, basis[j])]
    return row


def surface_cover(g, q):
    """Lift the literal commutator word; edge (v,j) goes from v to v+e_j."""
    d = 2*g
    vertices = list(product(range(q), repeat=d))
    index = {v: i for i, v in enumerate(vertices)}
    count = len(vertices)
    plus, minus = [], []
    for v in vertices:
        positive, negative = [], []
        for j in range(d):
            w = list(v); w[j] = (w[j]+1) % q
            positive.append(index[tuple(w)])
            w = list(v); w[j] = (w[j]-1) % q
            negative.append(index[tuple(w)])
        plus.append(positive); minus.append(negative)
    edges = d*count
    d1 = [[0]*edges for _ in vertices]
    for v in range(count):
        for j in range(d):
            d1[v][v*d+j] -= 1
            d1[plus[v][j]][v*d+j] += 1
    word = []
    for i in range(g):
        word.extend([(2*i, 1), (2*i+1, 1), (2*i, -1), (2*i+1, -1)])
    faces = []
    for start in range(count):
        row = [0]*edges
        current = start
        for j, sign in word:
            if sign == 1:
                row[current*d+j] += 1
                current = plus[current][j]
            else:
                current = minus[current][j]
                row[current*d+j] -= 1
        assert current == start
        faces.append(row)
    # Independent coefficient expression from the printed Fox column.
    fox = []
    for v in range(count):
        row = [0]*edges
        for i in range(g):
            a, b = 2*i, 2*i+1
            row[v*d+a] += 1
            row[plus[v][b]*d+a] -= 1
            row[plus[v][a]*d+b] += 1
            row[v*d+b] -= 1
        fox.append(row)
    assert faces == fox
    return {"g": g, "q": q, "d": d, "vertices": vertices,
            "plus": plus, "minus": minus, "d1": d1, "faces": faces}


def chain_boundary(model, chain):
    out = [0]*len(model["vertices"])
    d = model["d"]
    for edge, c in enumerate(chain):
        if c:
            v, j = divmod(edge, d)
            out[v] -= c
            out[model["plus"][v][j]] += c
    return out


def translate_chain(model, chain, j):
    d = model["d"]
    out = [0]*len(chain)
    for edge, c in enumerate(chain):
        v, generator = divmod(edge, d)
        out[model["plus"][v][j]*d+generator] += c
    return out


def cellular_case(case, cache):
    g, q, p = (case[k] for k in ("genus", "deck_modulus", "coefficient_prime"))
    model = cache.setdefault((g, q), surface_cover(g, q))
    vcount = len(model["vertices"])
    edges = model["d"]*vcount
    assert all(not any(chain_boundary(model, f)) for f in model["faces"])
    r1 = len(rank_basis(model["d1"], p))
    basis2 = rank_basis(model["faces"], p)
    r2 = len(basis2)
    betti = [vcount-r1, edges-r1-r2, vcount-r2]
    cover_genus = 1+vcount*(g-1)
    assert betti == [1, 2*cover_genus, 1]
    # A finite-level fixed cycle is nonzero in H1, including p dividing q.
    cycle = [0]*edges
    current = 0
    for _ in range(q):
        cycle[current*model["d"]] += 1
        current = model["plus"][current][0]
    assert current == 0 and not any(chain_boundary(model, cycle))
    assert translate_chain(model, cycle, 0) == cycle
    assert any(reduce_vector(cycle, basis2, p))
    omitted = model["faces"][0][:]
    omitted[0] -= 1
    assert any(a % p for a in chain_boundary(model, omitted))
    flipped = model["faces"][0][:]
    flipped[0] -= 2
    sign_detected = any(a % p for a in chain_boundary(model, flipped))
    assert sign_detected == (p != 2)
    assert flipped != model["faces"][0]
    return dict(case, vertices=vcount, edges=edges, faces=vcount,
                d1_rank=r1, d2_rank=r2, betti=betti,
                lifted_word_equals_fox_column_over_integers=True,
                finite_nonzero_translation_fixed_H1_class=True,
                omitted_edge_rejected=True,
                sign_flip_detected_over_coefficient_field=sign_detected,
                sign_flip_invisible_mod_two=(p == 2),
                sign_flip_changes_integer_chain=True)


def cyclic_orbits(length, shift):
    unseen = set(range(length))
    out = []
    while unseen:
        start = min(unseen)
        orbit = []
        current = start
        while current in unseen:
            unseen.remove(current); orbit.append(current)
            current = (current+shift) % length
        assert current == start
        out.append(orbit)
    return out


def norm_basis(finite_factor, length, shift):
    rows = []
    for b in range(finite_factor):
        for orbit in cyclic_orbits(length, shift):
            row = [0]*(finite_factor*length)
            for j in orbit:
                row[b*length+j] = 1
            rows.append(row)
    return rows


def translate_ring(vector, finite_factor, length, shift):
    out = [0]*len(vector)
    for b in range(finite_factor):
        for j in range(length):
            out[b*length+(j+shift) % length] = vector[b*length+j]
    return out


def project_ring(vector, finite_factor, large, small):
    assert large % small == 0
    out = [0]*(finite_factor*small)
    for b in range(finite_factor):
        for j in range(large):
            out[b*small+j % small] += vector[b*large+j]
    return out


def norm_case(case):
    p, s, n, b = (case[k] for k in
                  ("prime", "coefficient_power", "exponent", "finite_factor_order"))
    modulus = p**s
    small = p*n
    base = norm_basis(b, small, n)
    base_set = set(map(tuple, base))
    assert len(base) == b*gcd(n, small) and len(base) > 0
    assert all(translate_ring(v, b, small, n) == v and any(v) for v in base)
    steps = []
    for k in sorted({p, modulus}):
        large = k*small
        upstairs = norm_basis(b, large, n)
        assert len(upstairs) == len(base)
        all_zero = True
        for v in upstairs:
            assert translate_ring(v, b, large, n) == v
            image = project_ring(v, b, large, small)
            assert all(a % k == 0 for a in image)
            assert tuple(a//k for a in image) in base_set
            all_zero = all_zero and all(a % modulus == 0 for a in image)
            if k == modulus:
                # A section is not the group-ring projection that sums fibres.
                wrong = [v[j+b0*large] for b0 in range(b) for j in range(small)]
                assert any(a % modulus for a in wrong)
                assert [a % modulus for a in image] != wrong
        assert all_zero == (k % modulus == 0)
        steps.append({"refinement_index": k,
                      "projection_multiplier": k,
                      "all_invariant_images_zero_mod_coefficient": all_zero})
    return dict(case, small_cyclic_order=small,
                finite_fixed_basis_size=len(base),
                fixed_vectors_at_finite_level_are_nonzero=True,
                projections=steps, section_instead_of_fibre_sum_rejected=True,
                inverse_limit_vanishing_not_inferred=True)


def boundary_case(case):
    p, q = case["coefficient_prime"], case["deck_modulus"]
    model = surface_cover(1, q)
    boundaries = model["faces"]
    d = len(boundaries)
    assert d >= 4
    assert len(rank_basis(boundaries, p)) == d-1
    assert all(sum(row[j] for row in boundaries) == 0
               for j in range(len(boundaries[0])))
    assert all(gcd(*row) == 1 for row in boundaries)
    pairs = 0
    for a, b in combinations(boundaries, 2):
        assert len(rank_basis([a, b], p)) == 2
        pairs += 1
    difference = [a-b for a, b in zip(boundaries[0], boundaries[1])]
    assert any(difference)
    integer_multiple = [p*a for a in difference]
    assert any(integer_multiple)
    assert not any(a % p for a in integer_multiple)
    assert any(a % (p*p) for a in integer_multiple)
    # The out-of-scope two-boundary homology model has e_2=-e_1.
    two_boundaries = [[1], [-1]]
    assert len(rank_basis(two_boundaries, p)) == 1
    return dict(case, boundary_count=d, boundary_span_rank=d-1,
                sole_relation_is_diagonal=True,
                primitive_integer_boundary_vectors=True,
                separated_boundary_pairs=pairs,
                two_boundary_line_separation_claim_rejected=True,
                integer_cancellation_from_mod_p_rejected=True,
                distinction_reappears_mod_p_squared=True)


def affine_mul(a, b, modulus):
    return (a[0]*b[0] % modulus, (a[1]+a[0]*b[1]) % modulus)


def affine_inv(a, modulus):
    inv = pow(a[0], -1, modulus)
    return (inv, -inv*a[1] % modulus)


def affine_comm(a, b, modulus):
    value = affine_mul(a, b, modulus)
    value = affine_mul(value, affine_inv(a, modulus), modulus)
    return affine_mul(value, affine_inv(b, modulus), modulus)


def affine_relator(theta, values, modulus):
    value = (1, 0)
    for i in range(0, len(theta), 2):
        value = affine_mul(value, affine_comm(
            (theta[i], values[i]), (theta[i+1], values[i+1]), modulus), modulus)
    return value


def crossed_case(case):
    p, s = case["prime"], case["valuation"]
    alpha, beta = case["alpha"], case["beta"]
    d = 2*len(alpha)
    modulus = p**(s+1)
    coefficients = [x for pair in zip(alpha, beta) for x in pair]
    theta = [(1+p**s*c) % modulus for c in coefficients]
    good, bad, witness = 0, 0, None
    for values in product(range(p), repeat=d):
        obstruction = sum(-beta[i]*values[2*i]+alpha[i]*values[2*i+1]
                          for i in range(len(alpha))) % p
        direct = affine_relator(theta, values, modulus)
        assert direct == (1, p**s*obstruction % modulus)
        if obstruction == 0:
            good += 1
        else:
            bad += 1
            if witness is None:
                witness = values
    assert good == p**(d-1) and bad == p**d-good and witness is not None
    target = affine_relator(theta, witness, modulus)
    lift_count = 0
    for higher in product(range(p**s), repeat=d):
        values = [a+p*b for a, b in zip(witness, higher)]
        assert affine_relator(theta, values, modulus) == target
        assert target[1] != 0
        lift_count += 1
    assert lift_count == p**(s*d)
    for c in range(modulus):
        coboundary = [((a-1)*c) % modulus for a in theta]
        assert not any(a % p for a in coboundary)
        assert affine_relator(theta, coboundary, modulus) == (1, 0)
    assert affine_relator([1]*d, witness, modulus) == (1, 0)
    return dict(case, coefficient_modulus=modulus,
                mod_p_assignments=p**d, zero_obstruction_assignments=good,
                nonzero_obstruction_assignments=bad,
                nonlifting_mod_p_witness=list(witness),
                all_lifts_tested=lift_count, relator_value_for_every_lift=target[1],
                coboundaries_reduce_to_zero=True,
                ignoring_orientation_action_rejected=True)


def alternating_case(case):
    p, g = case["prime"], case["genus"]
    d = 2*g
    pairs = list(combinations(range(d), 2))
    pivot = pairs.index((0, 1))
    omega = [int(i % 2 == 0 and j == i+1) for i, j in pairs]

    def quotient(z):
        scalar = z[pivot]
        return tuple((a-scalar*w) % p for k, (a, w) in enumerate(zip(z, omega))
                     if k != pivot)

    def beta(v, w):
        return quotient([v[i]*w[j] for i, j in pairs])

    zero_v, zero_w = (0,)*d, (0,)*(len(pairs)-1)

    def mul(a, b):
        return (tuple((x+y) % p for x, y in zip(a[0], b[0])),
                tuple((x+y+z) % p for x, y, z in zip(a[1], b[1], beta(a[0], b[0]))))

    def inv(a):
        return (tuple(-x % p for x in a[0]),
                tuple((-x+y) % p for x, y in zip(a[1], beta(a[0], a[0]))))

    def comm(a, b):
        return mul(mul(mul(a, b), inv(a)), inv(b))

    identity = (zero_v, zero_w)
    basis = [tuple(int(i == j) for i in range(d)) for j in range(d)]
    generators = [(v, zero_w) for v in basis]
    relation = identity
    for i in range(g):
        relation = mul(relation, comm(generators[2*i], generators[2*i+1]))
    assert relation == identity
    centralizing = []
    for v in product(range(p), repeat=d):
        direct = comm((v, zero_w), generators[0])
        wedge = quotient([v[i]*basis[0][j]-v[j]*basis[0][i] for i, j in pairs])
        assert direct == (zero_v, wedge)
        if direct == identity:
            centralizing.append(v)
    line = {tuple([a]+[0]*(d-1)) for a in range(p)}
    if g >= 2:
        assert set(centralizing) == line
    else:
        assert len(centralizing) == p**d and set(centralizing) != line
    power = identity
    for _ in range(p):
        power = mul(power, generators[0])
    assert power == identity
    assert all(comm((v, zero_w), power) == identity
               for v in product(range(p), repeat=d))
    return dict(case, wedge_quotient_dimension=len(pairs)-1,
                surface_relator_is_identity=True,
                abelian_images_centralizing_a1=len(centralizing),
                exactly_a1_line=(set(centralizing) == line),
                genus_one_closed_claim_rejected=(g == 1),
                power_p_is_identity_in_this_finite_quotient=True,
                cancellation_of_p_from_this_quotient_not_permitted=True)


def identity_matrix():
    return tuple(int(i == j) for i in range(4) for j in range(4))


def matrix_add_entries(entries, p):
    row = list(identity_matrix())
    for i, j, a in entries:
        row[4*i+j] = (row[4*i+j]+a) % p
    return tuple(row)


def matrix_mul(a, b, p):
    return tuple(sum(a[4*i+k]*b[4*k+j] for k in range(4)) % p
                 for i in range(4) for j in range(4))


def matrix_inv(a, p):
    eye = identity_matrix()
    nil = tuple((x-y) % p for x, y in zip(a, eye))
    square = matrix_mul(nil, nil, p)
    cube = matrix_mul(square, nil, p)
    result = tuple((a0-a1+a2-a3) % p for a0, a1, a2, a3
                   in zip(eye, nil, square, cube))
    assert matrix_mul(a, result, p) == eye
    return result


def matrix_comm(a, b, p):
    result = matrix_mul(a, b, p)
    result = matrix_mul(result, matrix_inv(a, p), p)
    return matrix_mul(result, matrix_inv(b, p), p)


def ut4_case(case):
    p = case["prime"]
    eye = identity_matrix()
    generators = [matrix_add_entries([(i, i+1, 1)], p) for i in range(3)]

    def phi(a):
        return (a[1], a[6], a[11])

    group, pending = {eye}, deque([eye])
    while pending:
        a = pending.popleft()
        for b in generators:
            c = matrix_mul(a, b, p)
            assert phi(c) == tuple((x+y) % p for x, y in zip(phi(a), phi(b)))
            if c not in group:
                group.add(c); pending.append(c)
    assert len(group) == p**6
    normal = {matrix_add_entries([(0, 2, a), (0, 3, b), (1, 3, c)], p)
              for a, b, c in product(range(p), repeat=3)}
    assert len(normal) == p**3
    assert normal == {a for a in group if phi(a) == (0, 0, 0)}
    assert all(matrix_mul(a, b, p) == matrix_mul(b, a, p)
               for a in normal for b in normal)
    assert all(matrix_comm(a, b, p) in normal
               for a in generators for b in generators)
    x = matrix_add_entries([(0, 1, 1), (1, 2, 1)], p)
    y = matrix_add_entries([(2, 3, 1)], p)
    c = matrix_comm(x, y, p)
    assert c == matrix_add_entries([(1, 3, 1)], p)
    conjugate = matrix_mul(matrix_mul(x, c, p), matrix_inv(x, p), p)
    assert conjugate == matrix_add_entries([(1, 3, 1), (0, 3, 1)], p)
    assert matrix_comm(c, conjugate, p) == eye
    powers, current = [], eye
    for _ in range(p):
        powers.append(current)
        current = matrix_mul(current, c, p)
    assert current == eye and len(set(powers)) == p
    assert conjugate not in powers and conjugate != c
    return dict(case, group_order=len(group), abelian_normal_kernel_order=len(normal),
                first_superdiagonal_is_abelian_quotient=True,
                metabelian_verified_in_this_finite_group=True,
                commutator=[list(c[4*i:4*i+4]) for i in range(4)],
                conjugated_commutator=[list(conjugate[4*i:4*i+4]) for i in range(4)],
                boundary_image_order=p, conjugate_centralizes_boundary=True,
                conjugate_not_in_boundary_cyclic_subgroup=True,
                metabelian_does_not_imply_derived_is_central=True)


def orbit_growth_case(case):
    p, valuation, maximum = (case[k] for k in ("prime", "valuation", "max_level"))
    denominator = 1-p*p
    rows = []
    previous_residue = None
    previous_order = 1
    for r in range(1, maximum+1):
        order = p**r
        residue = p**valuation*pow(denominator, -1, order) % order
        if previous_residue is not None:
            assert residue % previous_order == previous_residue
        orbits = cyclic_orbits(order, residue)
        orbit = orbits[0]
        assert len(orbit) == p**max(r-valuation, 0)
        assert len(orbits) == gcd(residue, order)
        rows.append({"level": r, "modulus": order, "regular_residue": residue,
                     "regular_orbit_size": len(orbit), "regular_orbit_count": len(orbits),
                     "zero_component_orbit_size": 1})
        previous_residue, previous_order = residue, order
    projections = []
    for r in range(max(1, valuation), maximum):
        small, large = p**r, p**(r+1)
        lo = p**valuation*pow(denominator, -1, small) % small
        hi = p**valuation*pow(denominator, -1, large) % large
        low_norm = norm_basis(1, small, lo)[0]
        high_norm = norm_basis(1, large, hi)[0]
        assert project_ring(high_norm, 1, large, small) == [p*a for a in low_norm]
        delta_large, delta_small = [1]+[0]*(large-1), [1]+[0]*(small-1)
        assert translate_ring(delta_large, 1, large, 0) == delta_large
        assert project_ring(delta_large, 1, large, small) == delta_small
        projections.append({"from_level": r+1, "to_level": r,
                            "regular_norm_multiplier": p,
                            "zero_component_delta_retained": True})
    return dict(case, regular_padic_coordinate={"numerator": p**valuation,
                                               "denominator": denominator},
                levels=rows, projection_examples=projections,
                universal_regular_exponent_theorem_not_inferred=True)


def run(data):
    cache = {}
    result = {
        "cellular": [cellular_case(c, cache) for c in data["cellular"]],
        "norm_projection": [norm_case(c) for c in data["norm_projection"]],
        "boundary": [boundary_case(c) for c in data["boundary"]],
        "crossed_cocycle": [crossed_case(c) for c in data["crossed_cocycle"]],
        "alternating_form": [alternating_case(c) for c in data["alternating_form"]],
        "ut4": [ut4_case(c) for c in data["ut4"]],
        "orbit_growth_illustration": [orbit_growth_case(c) for c in data["orbit_growth_illustration"]],
    }
    return result


def main():
    parser = ArgumentParser()
    parser.add_argument("--input", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    data = json.loads(args.input.read_text())
    assert data["schema"] == "solvable-surface-fresh-cases-v1"
    result = run(data)
    counts = {name: len(rows) for name, rows in result.items()}
    result = {
        "status": "PASS",
        "provenance": "New definition-based checks; absent historical program and inputs were not replayed.",
        "model": "GPT-6 Astra Pro",
        "effort": "Inherited from coordinating session; exact effort setting not exposed by runtime.",
        "python_version": platform.python_version(),
        "program_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
        "input_sha256": sha256(args.input.read_bytes()).hexdigest(),
        "counts": counts,
        "core_cases": sum(v for k, v in counts.items() if k != "orbit_growth_illustration"),
        "additional_orbit_illustrations": counts["orbit_growth_illustration"],
        "limits": [
            "Finite cases do not prove compact inverse-limit exactness, all prime sets, or all derived depths.",
            "Nonzero finite-level invariant vectors are retained; their inverse-limit vanishing is not inferred.",
            "A finite quotient can enlarge centralizers, especially when an exponent becomes zero.",
            "Orbit illustrations do not prove the regular profinite exponent extension.",
            "No historical expected-output hash or absent executable is represented as reproduced.",
        ],
        "results": result,
    }
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True)+"\n")
    print(json.dumps({"status": result["status"], "counts": counts,
                      "output_sha256": sha256(args.output.read_bytes()).hexdigest()},
                     sort_keys=True))


if __name__ == "__main__":
    main()


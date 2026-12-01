#!/usr/bin/env python3
"""Original exact enumeration of the order-1440 peripheral obstruction.

Audit provenance:
  * The mathematical statement/proof in peripheral_finite_obstruction.tex
    was read.
  * No supplied verification program was opened or copied.
  * This is a targeted computational check, not a blind reconstruction.

Only Python's standard library is used. Matrix groups are enumerated directly
from the determinant equation. Elements of the central product are equivalence
classes of pairs, with coordinate multiplication followed by simultaneous
sign identification. Commutator subgroups and conjugacy products are enumerated
exhaustively; they are not inferred from the expected theorem.
"""

import argparse
from collections import Counter, deque
from itertools import product
import json
from pathlib import Path


def generated_subgroup(generators, multiply, inverse, identity):
    steps = set(generators)
    steps.update(inverse(a) for a in tuple(steps))
    known = {identity}
    queue = deque([identity])
    while queue:
        a = queue.popleft()
        for b in steps:
            c = multiply(a, b)
            if c not in known:
                known.add(c)
                queue.append(c)
    return known


def commutator_subgroup(left, right, multiply, inverse, identity):
    values = {
        multiply(multiply(multiply(a, b), inverse(a)), inverse(b))
        for a in left for b in right
    }
    subgroup = generated_subgroup(values, multiply, inverse, identity)
    return subgroup, len(values)


def element_order(a, multiply, identity):
    value = identity
    order = 0
    while True:
        value = multiply(value, a)
        order += 1
        if value == identity:
            return order


def power(a, n, multiply, identity):
    value = identity
    for _ in range(n):
        value = multiply(value, a)
    return value


class MatrixGroup:
    def __init__(self, p):
        self.p = p
        self.matrices = [
            (a, b, c, d)
            for a, b, c, d in product(range(p), repeat=4)
            if (a*d - b*c) % p == 1
        ]
        self.index = {a: i for i, a in enumerate(self.matrices)}
        self.identity = self.index[(1, 0, 0, 1)]
        self.negative_identity = self.index[(p-1, 0, 0, p-1)]
        self.elements = set(range(len(self.matrices)))
        self.table = [
            [self.index[self.matrix_product(a, b)] for b in self.matrices]
            for a in self.matrices
        ]
        self.inverse_table = [
            self.index[(d, -b % p, -c % p, a)]
            for a, b, c, d in self.matrices
        ]
        self.negative_table = [
            self.index[tuple(-v % p for v in a)] for a in self.matrices
        ]

    def matrix_product(self, a, b):
        p = self.p
        return (
            (a[0]*b[0] + a[1]*b[2]) % p,
            (a[0]*b[1] + a[1]*b[3]) % p,
            (a[2]*b[0] + a[3]*b[2]) % p,
            (a[2]*b[1] + a[3]*b[3]) % p,
        )

    def multiply(self, a, b):
        return self.table[a][b]

    def inverse(self, a):
        return self.inverse_table[a]

    def negative(self, a):
        return self.negative_table[a]

    def conjugate(self, a, g):
        return self.multiply(self.multiply(g, a), self.inverse(g))

    def matrix(self, a):
        b = self.matrices[a]
        return [list(b[:2]), list(b[2:])]


class CentralProduct:
    def __init__(self, left, right):
        self.left = left
        self.right = right

        def canonical(a, b):
            return min((a, b), (left.negative(a), right.negative(b)))

        self.representatives = sorted({
            canonical(a, b) for a in left.elements for b in right.elements
        })
        representative_index = {
            pair: k for k, pair in enumerate(self.representatives)
        }
        self.pair_index = {
            (a, b): representative_index[canonical(a, b)]
            for a in left.elements for b in right.elements
        }
        self.identity = self.pair_index[(left.identity, right.identity)]
        self.elements = set(range(len(self.representatives)))
        self.inverse_table = [
            self.pair_index[(left.inverse(a), right.inverse(b))]
            for a, b in self.representatives
        ]

    def image(self, a, b):
        return self.pair_index[(a, b)]

    def multiply(self, a, b):
        a1, a2 = self.representatives[a]
        b1, b2 = self.representatives[b]
        return self.image(self.left.multiply(a1, b1),
                          self.right.multiply(a2, b2))

    def inverse(self, a):
        return self.inverse_table[a]

    def conjugate(self, a, g):
        return self.multiply(self.multiply(g, a), self.inverse(g))

    def representative_matrices(self, a):
        left, right = self.representatives[a]
        return {
            "SL2_F5_coordinate": self.left.matrix(left),
            "SL2_F3_coordinate": self.right.matrix(right),
        }


def normalizes(ambient, subgroup, conjugate):
    return all(conjugate(a, g) in subgroup
               for g in ambient for a in subgroup)


def subgroup_closed(subgroup, multiply, inverse, identity):
    return (
        identity in subgroup
        and all(inverse(a) in subgroup for a in subgroup)
        and all(multiply(a, b) in subgroup
                for a in subgroup for b in subgroup)
    )


def conjugacy_class(a, subgroup, conjugate):
    return {conjugate(a, g) for g in subgroup}


def triple_histogram(classes, multiply):
    return Counter(
        multiply(multiply(a, b), c)
        for a in classes[0] for b in classes[1] for c in classes[2]
    )


def projective_line_action(matrix, p=3):
    lines = [(1, 0), (0, 1), (1, 1), (1, 2)]
    indices = {v: i for i, v in enumerate(lines)}
    a, b, c, d = matrix
    result = []
    for x, y in lines:
        u, v = (a*x+b*y) % p, (c*x+d*y) % p
        if u:
            w = pow(u, -1, p)
            normalized = (1, v*w % p)
        else:
            normalized = (0, 1)
        result.append(indices[normalized])
    return tuple(result)


def permutation_is_even(perm):
    return sum(perm[i] > perm[j]
               for i in range(len(perm))
               for j in range(i+1, len(perm))) % 2 == 0


def main():
    S, E = MatrixGroup(5), MatrixGroup(3)
    A = S.index[(0, 1, 4, 1)]
    B = S.index[(0, 1, 4, 3)]
    C = S.index[(2, 2, 1, 4)]
    i = E.index[(0, 1, 2, 0)]
    t = E.index[(1, 1, 0, 1)]
    j = E.index[(1, 1, 1, 2)]
    ij = E.multiply(i, j)

    quaternion_elements = {E.identity, i, j, ij}
    quaternion_elements.update(E.negative(a) for a in tuple(quaternion_elements))

    S_generated = generated_subgroup([A, B], S.multiply, S.inverse, S.identity)
    S_derived, S_distinct_commutators = commutator_subgroup(
        S.elements, S.elements, S.multiply, S.inverse, S.identity)
    E_generated = generated_subgroup([i, t], E.multiply, E.inverse, E.identity)
    E_derived, E_distinct_commutators = commutator_subgroup(
        E.elements, E.elements, E.multiply, E.inverse, E.identity)
    E_second, _ = commutator_subgroup(
        E_derived, E_derived, E.multiply, E.inverse, E.identity)
    E_third, _ = commutator_subgroup(
        E_second, E_second, E.multiply, E.inverse, E.identity)

    S_classes = [conjugacy_class(a, S.elements, S.conjugate) for a in (A, B, C)]
    S_products = triple_histogram(S_classes, S.multiply)

    G = CentralProduct(S, E)
    D = {G.image(a, E.identity) for a in S.elements}
    N = {G.image(a, b) for a in S.elements for b in quaternion_elements}
    center_sign = G.image(S.negative_identity, E.identity)
    diagonal_kernel = {
        (a, b) for a in S.elements for b in E.elements
        if G.image(a, b) == G.identity
    }

    g1 = G.image(A, i)
    g2 = G.image(B, t)
    g3 = G.image(C, E.inverse(E.multiply(i, t)))
    a1 = G.image(S.identity, j)
    a2 = a3 = G.identity
    h1 = G.conjugate(g1, a1)
    h2 = G.conjugate(g2, a2)
    h3 = G.conjugate(g3, a3)

    old_generated = generated_subgroup(
        [g1, g2], G.multiply, G.inverse, G.identity)
    new_generated = generated_subgroup(
        [h1, h2], G.multiply, G.inverse, G.identity)

    N_second, N_commutator_values = commutator_subgroup(
        N, N, G.multiply, G.inverse, G.identity)
    N_third, DN_commutator_values = commutator_subgroup(
        N_second, N, G.multiply, G.inverse, G.identity)
    lower_central_series = [N, N_second, N_third]

    old_D_classes = [
        conjugacy_class(a, D, G.conjugate) for a in (g1, g2, g3)
    ]
    new_D_classes = [
        conjugacy_class(a, D, G.conjugate) for a in (h1, h2, h3)
    ]
    old_D_products = triple_histogram(old_D_classes, G.multiply)
    new_D_products = triple_histogram(new_D_classes, G.multiply)

    E_permutations = {
        a: projective_line_action(E.matrices[a]) for a in E.elements
    }
    perm_identity = tuple(range(4))
    projective_kernel = {
        a for a in E.elements if E_permutations[a] == perm_identity
    }
    quotient_permutations = {
        g: E_permutations[G.representatives[g][1]] for g in G.elements
    }
    quotient_kernel = {
        g for g in G.elements if quotient_permutations[g] == perm_identity
    }
    quotient_image = set(quotient_permutations.values())
    quaternion_quotient_image = {
        E_permutations[a] for a in quaternion_elements
    }
    D_cosets = {frozenset(G.multiply(g, d) for d in D) for g in G.elements}
    ND_cosets = {frozenset(G.multiply(n, d) for d in D) for n in N}

    checks = {
        "SL2_F5_order_120": len(S.elements) == 120,
        "SL2_F3_order_24": len(E.elements) == 24,
        "A_B_generate_SL2_F5": S_generated == S.elements,
        "A_B_C_product_identity": S.multiply(S.multiply(A, B), C) == S.identity,
        "C_is_inverse_AB": C == S.inverse(S.multiply(A, B)),
        "A_inverse_B_squared_upper_unipotent": power(
            S.multiply(S.inverse(A), B), 2, S.multiply, S.identity
        ) == S.index[(1, 1, 0, 1)],
        "A_B_inverse_squared_lower_unipotent": power(
            S.multiply(A, S.inverse(B)), 2, S.multiply, S.identity
        ) == S.index[(1, 0, 1, 1)],
        "B_fifth_power_negative_identity": power(
            B, 5, S.multiply, S.identity) == S.negative_identity,
        "SL2_F5_is_perfect": S_derived == S.elements,
        "S_class_product_contains_identity": S_products[S.identity] > 0,
        "S_class_product_excludes_negative_identity":
            S_products[S.negative_identity] == 0,
        "S_class_product_is_exactly_S_minus_negative_identity":
            set(S_products) == S.elements - {S.negative_identity},
        "i_t_generate_SL2_F3": E_generated == E.elements,
        "i_squared_negative_identity": E.multiply(i, i) == E.negative_identity,
        "j_squared_negative_identity": E.multiply(j, j) == E.negative_identity,
        "j_i_equals_negative_i_j": E.multiply(j, i) == E.negative(ij),
        "Q8_order_8": len(quaternion_elements) == 8,
        "Q8_closed_subgroup": subgroup_closed(
            quaternion_elements, E.multiply, E.inverse, E.identity),
        "Q8_normal_in_SL2_F3": normalizes(
            E.elements, quaternion_elements, E.conjugate),
        "t_preserves_Q8": {E.conjugate(a, t) for a in quaternion_elements}
            == quaternion_elements,
        "SL2_F3_derived_subgroup_is_Q8": E_derived == quaternion_elements,
        "SL2_F3_solvable": E_third == {E.identity},
        "projective_kernel_exactly_plus_minus_identity":
            projective_kernel == {E.identity, E.negative_identity},
        "projective_image_is_A4":
            len(set(E_permutations.values())) == 12
            and all(permutation_is_even(p) for p in E_permutations.values()),
        "diagonal_quotient_kernel_exactly_two_specified_pairs":
            diagonal_kernel == {
                (S.identity, E.identity),
                (S.negative_identity, E.negative_identity)},
        "diagonal_pair_central_in_direct_product": all(
            S.multiply(S.negative_identity, a) == S.multiply(a, S.negative_identity)
            and E.multiply(E.negative_identity, b) == E.multiply(b, E.negative_identity)
            for a in S.elements for b in E.elements),
        "central_product_order_1440": len(G.elements) == 1440,
        "central_product_identity_and_inverses": all(
            G.multiply(g, G.identity) == g
            and G.multiply(G.identity, g) == g
            and G.multiply(g, G.inverse(g)) == G.identity
            and G.multiply(G.inverse(g), g) == G.identity
            for g in G.elements),
        "D_order_120": len(D) == 120,
        "S_embedding_into_D_injective": len(D) == len(S.elements),
        "N_order_480": len(N) == 480,
        "D_normal_in_G": normalizes(G.elements, D, G.conjugate),
        "N_normal_in_G": normalizes(G.elements, N, G.conjugate),
        "quotient_G_D_is_A4":
            quotient_kernel == D and len(quotient_image) == 12
            and all(permutation_is_even(p) for p in quotient_image),
        "quotient_N_D_is_V4":
            len(quaternion_quotient_image) == 4
            and all(
                tuple(p[p[k]] for k in range(4)) == perm_identity
                for p in quaternion_quotient_image),
        "N_N_commutator_subgroup_is_D": N_second == D,
        "D_N_commutator_subgroup_is_D": N_third == D,
        "nilpotent_residual_N_is_D":
            N_second == N_third == D,
        "old_peripheral_product_is_identity":
            G.multiply(G.multiply(g1, g2), g3) == G.identity,
        "old_pair_generates_G": old_generated == G.elements,
        "a2_a3_are_identity": a2 == a3 == G.identity,
        "h1_has_A_negative_i_representative":
            h1 == G.image(A, E.negative(i)),
        "h1_has_negative_A_i_representative":
            h1 == G.image(S.negative(A), i),
        "h2_equals_g2_and_h3_equals_g3": h2 == g2 and h3 == g3,
        "new_pair_generates_G": new_generated == G.elements,
        "all_three_h_and_g_images_equal_mod_D": all(
            quotient_permutations[h] == quotient_permutations[g]
            for h, g in zip((h1, h2, h3), (g1, g2, g3))),
        "a1_image_mod_D_is_nonidentity_involution":
            quotient_permutations[a1] != perm_identity
            and tuple(quotient_permutations[a1][quotient_permutations[a1][k]]
                      for k in range(4)) == perm_identity,
        "a1_image_centralizes_g1_image": (
            tuple(quotient_permutations[a1][quotient_permutations[g1][k]]
                  for k in range(4))
            ==
            tuple(quotient_permutations[g1][quotient_permutations[a1][k]]
                  for k in range(4))),
        "old_D_class_product_is_D_minus_center_sign":
            set(old_D_products) == D - {center_sign},
        "new_D_class_product_has_no_identity": new_D_products[G.identity] == 0,
        "new_D_class_product_is_exactly_D_minus_identity":
            set(new_D_products) == D - {G.identity},
        "new_D_class_triples_tested_4800":
            sum(new_D_products.values()) == 4800,
    }

    failed = [name for name, result in checks.items() if not result]
    result = {
        "provenance": {
            "check_type": "targeted exact finite enumeration",
            "blind_reproof": False,
            "mathematical_source_read": "peripheral_finite_obstruction.tex",
            "supplied_verification_program_read_or_copied": False,
            "model": "GPT-6 Astra Pro",
            "reasoning_effort": "not exposed",
            "dependencies": "Python standard library only",
            "commutator_convention": "[a,b] = a b a^-1 b^-1",
            "conjugation_convention": "g a g^-1",
            "quotient_convention": "(a,b) identified with (-a,-b)",
        },
        "groups": {
            "SL2_F5_order": len(S.elements),
            "SL2_F3_order": len(E.elements),
            "Q8_order": len(quaternion_elements),
            "direct_product_order": len(S.elements)*len(E.elements),
            "diagonal_kernel_order": len(diagonal_kernel),
            "G_order": len(G.elements),
            "N_order": len(N),
            "D_order": len(D),
            "G_over_D_order_by_cosets": len(D_cosets),
            "N_over_D_order_by_cosets": len(ND_cosets),
            "G_over_D_identification":
                "action on P1(F3), image equals the 12 even permutations of four points",
            "projective_lines": [[1, 0], [0, 1], [1, 1], [1, 2]],
            "Q8_element_order_histogram": dict(sorted(Counter(
                element_order(a, E.multiply, E.identity)
                for a in quaternion_elements).items())),
        },
        "derived_and_lower_central_calculations": {
            "SL2_F5_derived_order": len(S_derived),
            "SL2_F5_distinct_commutators": S_distinct_commutators,
            "SL2_F3_derived_series_orders":
                [len(E.elements), len(E_derived), len(E_second), len(E_third)],
            "SL2_F3_distinct_first_commutators": E_distinct_commutators,
            "N_lower_central_series_orders_until_stability":
                [len(a) for a in lower_central_series],
            "N_N_distinct_commutators": N_commutator_values,
            "D_N_distinct_commutators": DN_commutator_values,
            "nilpotent_residual_order": len(N_third),
            "nilpotent_residual_equals_D": N_third == D,
            "method": "enumerate every pairwise commutator and generate its subgroup",
        },
        "generation": {
            "A_B_generated_order": len(S_generated),
            "i_t_generated_order": len(E_generated),
            "g1_g2_generated_order": len(old_generated),
            "h1_h2_generated_order": len(new_generated),
            "method": "exhaustive Cayley closure using generators and inverses",
        },
        "specified_data": {
            "A": S.matrix(A), "B": S.matrix(B), "C": S.matrix(C),
            "i": E.matrix(i), "t": E.matrix(t), "j": E.matrix(j),
            "g_images_in_A4": [list(quotient_permutations[a]) for a in (g1, g2, g3)],
            "h_images_in_A4": [list(quotient_permutations[a]) for a in (h1, h2, h3)],
            "conjugator_images_in_A4":
                [list(quotient_permutations[a]) for a in (a1, a2, a3)],
            "permutation_notation": "zero-based image lists on the displayed projective lines",
        },
        "conjugacy_products": {
            "S_class_sizes_A_B_C": [len(a) for a in S_classes],
            "S_distinct_class_triples": sum(S_products.values()),
            "S_product_set_size": len(S_products),
            "S_triples_with_product_identity": S_products[S.identity],
            "S_triples_with_product_negative_identity": S_products[S.negative_identity],
            "old_D_conjugacy_class_sizes": [len(a) for a in old_D_classes],
            "new_D_conjugacy_class_sizes": [len(a) for a in new_D_classes],
            "old_D_distinct_class_triples": sum(old_D_products.values()),
            "new_D_distinct_class_triples": sum(new_D_products.values()),
            "old_D_product_set_size": len(old_D_products),
            "new_D_product_set_size": len(new_D_products),
            "old_D_triples_with_product_identity": old_D_products[G.identity],
            "new_D_triples_with_product_identity": new_D_products[G.identity],
            "new_D_triples_with_product_center_sign": new_D_products[center_sign],
            "all_ordered_D_conjugator_triples_covered": len(D)**3,
            "reduction_to_distinct_class_triples":
                "each D-conjugacy class is fully enumerated before testing its Cartesian product",
            "stronger_exact_result": "h1^D h2^D h3^D = D minus {identity}",
        },
        "checks": checks,
        "summary": {
            "checks_total": len(checks),
            "checks_passed": len(checks)-len(failed),
            "failed_checks": failed,
            "all_checks_passed": not failed,
        },
    }

    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    encoded = json.dumps(result, indent=2, sort_keys=True) + "\n"
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(encoded, encoding="utf-8")
    print(encoded, end="")
    if failed:
        raise SystemExit("Failed exact checks: " + ", ".join(failed))


if __name__ == "__main__":
    main()

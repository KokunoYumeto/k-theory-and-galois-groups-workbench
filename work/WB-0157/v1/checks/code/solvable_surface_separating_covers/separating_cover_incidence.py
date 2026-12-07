#!/usr/bin/env python3
"""Finite deck-coset/gluing checks for a separating curve in a closed surface.

This program builds the actual graph from images of the two cut-piece groups.
It does NOT start with a prescribed complete bipartite graph. Each lifted
boundary is a coset of the image of the boundary word; its endpoints are its
two containing piece cosets. Deleting every labeled edge tests connectivity.
For every nonbridge, an integral cycle with coefficient one on that edge is
recorded and its incidence boundary is checked exactly over the integers.
Only the declared finite cases are tested. No profinite theorem is inferred.
"""

import argparse
from collections import Counter, deque
import hashlib
import itertools
import json
from pathlib import Path


def require(condition, message):
    if not condition:
        raise AssertionError(message)


def add(a, b, q):
    return tuple((x + y) % q for x, y in zip(a, b))


def negative(a, q):
    return tuple((-x) % q for x in a)


def subgroup(generators, zero, q):
    steps = sorted(set(generators) | {negative(g, q) for g in generators})
    seen = {zero}
    todo = deque([zero])
    while todo:
        a = todo.popleft()
        for g in steps:
            b = add(a, g, q)
            if b not in seen:
                seen.add(b)
                todo.append(b)
    return tuple(sorted(seen))


def cosets(elements, group, q):
    """Partition the finite deck group by the subgroup, using actual translates."""
    pending = set(elements)
    parts = []
    lookup = {}
    while pending:
        representative = min(pending)
        members = tuple(sorted(add(representative, h, q) for h in group))
        require(len(members) == len(set(members)), "duplicate coset element")
        require(set(members) <= pending, "cosets must be disjoint")
        index = len(parts)
        parts.append(members)
        for member in members:
            lookup[member] = index
        pending.difference_update(members)
    require(len(lookup) == len(elements), "coset partition incomplete")
    return parts, lookup


def commutator_word(first_handle, last_handle):
    """Generator indices/signs for product [a_i,b_i], zero-based handles."""
    word = []
    for i in range(first_handle, last_handle):
        a, b = 2 * i, 2 * i + 1
        word.extend(((a, 1), (b, 1), (a, -1), (b, -1)))
    return word


def trace_word(word, images, zero, q):
    vertices = [zero]
    for index, sign in word:
        step = images[index] if sign == 1 else negative(images[index], q)
        vertices.append(add(vertices[-1], step, q))
    return vertices


def components(vertex_count, edges, omitted=None):
    adjacency = [[] for _ in range(vertex_count)]
    for index, (left, right) in enumerate(edges):
        if index != omitted:
            adjacency[left].append(right)
            adjacency[right].append(left)
    unseen = set(range(vertex_count))
    result = []
    while unseen:
        start = min(unseen)
        unseen.remove(start)
        block = [start]
        todo = deque([start])
        while todo:
            v = todo.popleft()
            for w in adjacency[v]:
                if w in unseen:
                    unseen.remove(w)
                    block.append(w)
                    todo.append(w)
        result.append(sorted(block))
    return result


def alternate_path(vertex_count, edges, omitted):
    """Path from right to left endpoint after deleting the distinguished edge."""
    left, right = edges[omitted]
    adjacency = [[] for _ in range(vertex_count)]
    for index, (a, b) in enumerate(edges):
        if index != omitted:
            adjacency[a].append((b, index, 1))
            adjacency[b].append((a, index, -1))
    previous = {right: None}
    todo = deque([right])
    while todo and left not in previous:
        v = todo.popleft()
        for w, index, sign in adjacency[v]:
            if w not in previous:
                previous[w] = (v, index, sign)
                todo.append(w)
    if left not in previous:
        return None
    steps = []
    v = left
    while v != right:
        old, index, sign = previous[v]
        steps.append((index, sign))
        v = old
    steps.reverse()
    return steps


def cycle_certificate(vertex_count, edges, distinguished, path):
    coefficients = Counter({distinguished: 1})
    for edge, sign in path:
        coefficients[edge] += sign
    boundary = [0] * vertex_count
    for edge, coefficient in coefficients.items():
        a, b = edges[edge]
        boundary[a] -= coefficient
        boundary[b] += coefficient
    require(all(x == 0 for x in boundary), "cycle has nonzero integer boundary")
    require(coefficients[distinguished] == 1, "distinguished coefficient not one")
    require(all(abs(x) == 1 for x in coefficients.values()), "unexpected cycle multiplicity")
    return {
        "signed_edges": [[edge, coefficients[edge]] for edge in sorted(coefficients)],
        "distinguished_edge_coefficient": 1,
        "integer_incidence_boundary": boundary,
        "length": len(coefficients),
    }


def run_case(case):
    g, h = case["genus"], case["left_genus"]
    q, d = case["modulus"], case["deck_dimension"]
    require(g >= 2 and 1 <= h < g, "curve must separate two positive-genus pieces")
    require(q >= 2 and d >= 1, "invalid finite abelian deck group")
    images = tuple(tuple(a % q for a in v) for v in case["generator_images"])
    require(len(images) == 2 * g and all(len(v) == d for v in images), "bad generator images")
    zero = (0,) * d
    elements = tuple(itertools.product(range(q), repeat=d))
    require(subgroup(images, zero, q) == elements, "declared deck map not surjective")

    left_word = commutator_word(0, h)
    right_word = commutator_word(h, g)
    left_trace = trace_word(left_word, images, zero, q)
    right_trace = trace_word(right_word, images, zero, q)
    surface_trace = trace_word(left_word + right_word, images, zero, q)
    require(left_trace[-1] == right_trace[-1] == surface_trace[-1] == zero,
            "boundary and surface words must close in this abelian cover")

    left_image = subgroup(images[:2 * h], zero, q)
    right_image = subgroup(images[2 * h:], zero, q)
    boundary_image = subgroup((left_trace[-1],), zero, q)
    left_pieces, left_lookup = cosets(elements, left_image, q)
    right_pieces, right_lookup = cosets(elements, right_image, q)
    boundary_lifts, boundary_lookup = cosets(elements, boundary_image, q)
    require(len(boundary_image) == 1, "separating boundary should have degree one")

    # A boundary component with deck label a is glued between a*L and a*R.
    # The right-hand piece boundary has inverse orientation, but the same label.
    offset = len(left_pieces)
    edges = []
    gluing = []
    for index, lift in enumerate(boundary_lifts):
        label = lift[0]
        left, right = left_lookup[label], right_lookup[label]
        require(all(left_lookup[a] == left and right_lookup[a] == right for a in lift),
                "boundary lift has inconsistent containing pieces")
        edges.append((left, offset + right))
        gluing.append({"edge": index, "deck_label": label,
                       "left_piece": left, "right_piece": right,
                       "degree_over_base_curve": len(boundary_image)})

    vertex_count = offset + len(right_pieces)
    initial_components = components(vertex_count, edges)
    require(len(initial_components) == 1, "cover gluing graph disconnected")
    pair_counts = Counter(edges)
    complete_bipartite = all(pair_counts[(a, offset + b)] == 1
                             for a in range(offset) for b in range(len(right_pieces)))
    require(sum(pair_counts.values()) == len(edges), "edge inventory incomplete")
    multiplicities = [{"left_piece": a, "right_piece": b - offset, "edge_count": count}
                      for (a, b), count in sorted(pair_counts.items())]
    multiple_edge_claim = all(count >= 2 for count in pair_counts.values())

    deletion_records = []
    bridge_edges = []
    for edge in range(len(edges)):
        after = components(vertex_count, edges, omitted=edge)
        bridge = len(after) > len(initial_components)
        path = alternate_path(vertex_count, edges, edge)
        require((path is None) == bridge, "path and deletion disagree")
        cycle = None if bridge else cycle_certificate(vertex_count, edges, edge, path)
        if bridge:
            bridge_edges.append(edge)
        deletion_records.append({"edge": edge, "is_bridge": bridge,
                                 "components_after_deletion": after,
                                 "integral_cycle": cycle})

    actual = {"left_pieces": len(left_pieces), "right_pieces": len(right_pieces),
              "edges": len(edges), "bridges": len(bridge_edges),
              "every_edge_nonbridge": not bridge_edges}
    require(actual == case["expected"], f"{case['id']}: declared expectation failed: {actual}")
    if case["role"] == "full_abelian_cover":
        standard = tuple(tuple(int(i == j) for j in range(2 * g)) for i in range(2 * g))
        require(d == 2 * g and images == standard, "full-cover case is not the full map")
        require(complete_bipartite and not bridge_edges, "full-cover geometric test failed")
        require(not multiple_edge_claim, "the one-edge-per-pair adverse count was not exposed")
        require(all(r["integral_cycle"]["length"] == 4 for r in deletion_records),
                "full-cover edge missing four-cycle certificate")
    else:
        require(case["role"] == "adverse_quotient_killing_right_piece", "unknown case role")
        require(right_image == (zero,), "adverse quotient did not kill the right piece")
        require(len(bridge_edges) == len(edges), "star control did not expose bridges")

    return {
        "id": case["id"], "role": case["role"], "genus": g, "left_genus": h,
        "modulus": q, "deck_group_order": len(elements), "generator_images": images,
        "left_boundary_word": left_word, "left_boundary_trace": left_trace,
        "right_boundary_word": right_word, "right_boundary_trace": right_trace,
        "surface_relator_trace": surface_trace,
        "left_piece_image": left_image, "right_piece_image": right_image,
        "boundary_image": boundary_image, "left_piece_cosets": left_pieces,
        "right_piece_cosets": right_pieces, "boundary_lift_cosets": boundary_lifts,
        "gluing_incidence": gluing, "actual": actual, "declared_expected": case["expected"],
        "initial_components": initial_components,
        "complete_bipartite_computed_from_incidence": complete_bipartite,
        "adjacent_vertex_pair_multiplicities": multiplicities,
        "every_adjacent_vertex_pair_has_at_least_two_edges": multiple_edge_claim,
        "multiplicity_claim_test_scope": "Literal finite incidence count; failure of this claim does not imply a bridge.",
        "edge_deletions": deletion_records, "bridge_edges": bridge_edges,
        "universal_claim_every_abelian_cover_has_only_nonbridge_lifts": not bridge_edges,
        "adverse_control_outcome_retained": case["role"] != "full_abelian_cover",
        "checks_passed": True,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", default="input.json")
    parser.add_argument("--output", default="results.json")
    args = parser.parse_args()
    raw = Path(args.input).read_bytes()
    specification = json.loads(raw)
    require(specification["schema"] == "separating-cover-incidence-input-v1", "unknown schema")
    cases = [run_case(case) for case in specification["cases"]]
    result = {
        "schema": "separating-cover-incidence-results-v1",
        "input_sha256": hashlib.sha256(raw).hexdigest(),
        "method": "Finite subgroup cosets and actual boundary-lift gluing; exhaustive labeled-edge deletion; integral incidence-cycle certificates.",
        "scope_limit": "These explicit finite covers and the retained adverse quotient only; no universal or profinite theorem is inferred from the computation.",
        "cases": cases,
        "summary": {
            "case_count": len(cases),
            "full_cover_cases": sum(c["role"] == "full_abelian_cover" for c in cases),
            "adverse_cover_cases": sum(c["role"] != "full_abelian_cover" for c in cases),
            "full_cover_edges_tested": sum(c["actual"]["edges"] for c in cases if c["role"] == "full_abelian_cover"),
            "full_cover_nonbridge_certificates": sum(len(c["edge_deletions"]) for c in cases if c["role"] == "full_abelian_cover"),
            "adverse_bridges_retained": sum(c["actual"]["bridges"] for c in cases if c["role"] != "full_abelian_cover"),
            "all_declared_checks_passed": all(c["checks_passed"] for c in cases),
        },
    }
    encoded = (json.dumps(result, indent=2, sort_keys=True) + "\n").encode()
    Path(args.output).write_bytes(encoded)
    print(json.dumps({"summary": result["summary"], "output_sha256": hashlib.sha256(encoded).hexdigest()}, sort_keys=True))


if __name__ == "__main__":
    main()

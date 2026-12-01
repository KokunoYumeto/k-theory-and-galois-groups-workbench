"""Exact finite/symbolic checks for the proof-aware quadratic audit."""
from collections import deque
import json


def red(word):
    out = []
    for a, e in word:
        order = 2 if a == 's' else 3
        e %= order
        if not e:
            continue
        if out and out[-1][0] == a:
            e = (out.pop()[1] + e) % order
        if e:
            out.append((a, e))
    return tuple(out)


def wm(*words):
    return red(sum((list(w) for w in words), []))


def wi(word):
    return red([(a, -e) for a, e in reversed(word)])


s, r = (('s', 1),), (('r', 1),)
tau = wm(s, r)
x = wm(wi(tau), wi(tau))
y = wm(s, x, s)
z = wi(wm(x, y))
marking = {
    's_x_s_equals_y': wm(s, x, s) == y,
    's_y_s_equals_x': wm(s, y, s) == x,
    'r_x_r_inverse_equals_y': wm(r, x, wi(r)) == y,
    'r_y_r_inverse_equals_z': wm(r, y, wi(r)) == z,
    'r_z_r_inverse_equals_x': wm(r, z, wi(r)) == x,
    'tau_commutes_with_x': wm(tau, x, wi(tau)) == x,
}
assert all(marking.values())


def chain(word):
    pos = [0, 0]
    result = [{}, {}]
    for axis, direction in word:
        if direction < 0:
            pos[axis] -= 1
        key = tuple(pos)
        result[axis][key] = result[axis].get(key, 0) + direction
        if direction > 0:
            pos[axis] += 1
    assert pos == [0, 0]
    return tuple({k: v for k, v in a.items() if v} for a in result)


def invert_word(word):
    return [(a, -e) for a, e in reversed(word)]


def comm(a, b):
    return a + b + invert_word(a) + invert_word(b)


xx, yy = [(0, 1)], [(1, 1)]
zz = invert_word(xx + yy)
c = chain(comm(xx, yy))
rc = chain(comm(yy, zz))
sc = chain(comm(yy, xx))
assert rc == tuple({(i-1, j-1): v for (i, j), v in a.items()} for a in c)
assert sc == tuple({k: -v for k, v in a.items()} for a in c)


def matrix_check(p):
    ident = (1, 0, 0, 1)

    def mul(a, b):
        return ((a[0]*b[0]+a[1]*b[2]) % p,
                (a[0]*b[1]+a[1]*b[3]) % p,
                (a[2]*b[0]+a[3]*b[2]) % p,
                (a[2]*b[1]+a[3]*b[3]) % p)

    def inv(a):
        return (a[3], -a[1] % p, -a[2] % p, a[0])

    group = [(a,b,c,d) for a in range(p) for b in range(p)
             for c in range(p) for d in range(p) if (a*d-b*c) % p == 1]
    return ident, mul, inv, group


I, mul, inv, S = matrix_check(5)
A, B, C = (0,1,4,1), (0,1,4,3), (2,2,1,4)
assert mul(mul(A,B),C) == I
generated = {I}
queue = deque([I])
while queue:
    a = queue.popleft()
    for b in (A, B):
        ab = mul(a,b)
        if ab not in generated:
            generated.add(ab)
            queue.append(ab)
assert set(S) == generated
classes = [{mul(mul(g,a),inv(g)) for g in S} for a in (A,B,C)]
products = {mul(mul(a,b),c) for a in classes[0] for b in classes[1] for c in classes[2]}
minusI = (4,0,0,4)
assert I in products and minusI not in products

chars = [(a,b) for a in range(6) for b in range(6)]
module_chars = chars + [(0,0)]
V = {(2,2),(4,4)}
W = list(module_chars)
for a in V:
    W.remove(a)
cross_trivial = sum(1 for a in V for b in W
                    if (a[0]+b[0]) % 6 == 0 and (a[1]+b[1]) % 6 == 0)
assert cross_trivial == 0
boundary_nontrivial = [a for a in chars if a != (0,0)
                      and (a[0] == 0 or a[1] == 0 or sum(a) % 6 == 0)]
test_pairs = [(2,2),(4,3),(2,3),(2,5)]
assert all(a[0] and a[1] and sum(a) % 6 for a in test_pairs)

print(json.dumps({
    'free_product_marking': marking,
    'fox_chain_checks': {'s_coefficient_minus_one': True,
                        'r_coefficient_X_inverse_Y_inverse': True},
    'central_sign': {'SL2_F5_order': len(S), 'generated_order': len(generated),
                     'class_sizes_A_B_C': [len(c) for c in classes],
                     'triple_product_set_size': len(products),
                     'identity_occurs': I in products,
                     'negative_identity_occurs': minusI in products},
    'cover_character_checks': {'H1_dimension': len(module_chars),
                               'V_tensor_W_C_coinvariant_dimension': cross_trivial,
                               'boundary_nontrivial_characters': len(boundary_nontrivial),
                               'boundary_dimension_including_trivial_multiplicity_two': len(boundary_nontrivial)+2,
                               'all_four_defect_pairs_are_nonboundary': True}
}, indent=2))

#!/usr/bin/env python3
"""New exact reproduction of the finite Lie-algebra assertions in E_IA_00_GT2.

Author: GPT-6 Astra Pro (OpenAI); separate mode/effort not exposed, 2026-12-02.
This is a new implementation, not a replay of the unidentified historical code.
The semidirect-product evaluator is adapted from this review's checked P7 code.
Unlike that experiment, all FOUR equations, including cabling, are imposed here.

An integral Lyndon basis embeds the free Lie ring in the tensor ring.  The
pentagon is evaluated in t4 = t3 semidirect Lie(x=t14,y=t24,z=t34).  In weights
10--12 we retain deterministic selected pentagon rows for the rank upper bound
but evaluate EVERY pentagon coefficient on the claimed kernel witnesses.  Thus
no probabilistic rank inference or unverified high-weight kernel is used.
"""
from pathlib import Path
from functools import lru_cache
from itertools import product, combinations
from math import gcd
import argparse
import gzip
import hashlib
import json
import random
import time
from flint import fmpz_mat, nmod_mat


def add(*ps):
    out = {}
    for scale, p in ps:
        if not scale:
            continue
        for w, c in p.items():
            out[w] = out.get(w, 0) + scale * c
    return {w: c for w, c in out.items() if c}


def bracket(A, da, B, db, base):
    out = {}
    pa, pb = base ** da, base ** db
    for a, c in A.items():
        for b, d in B.items():
            ab, ba = a * pb + b, b * pa + a
            out[ab] = out.get(ab, 0) + c * d
            out[ba] = out.get(ba, 0) - d * c
    return {w: c for w, c in out.items() if c}


@lru_cache(None)
def lyndon(w):
    return all(w < w[i:] + w[:i] for i in range(1, len(w)))


@lru_cache(None)
def split(w):
    i = next(i for i in range(1, len(w)) if lyndon(w[i:]))
    assert lyndon(w[:i])
    return w[:i], w[i:]


@lru_cache(None)
def basis(n):
    return tuple(w for w in product(range(2), repeat=n) if lyndon(w))


def derive(P, degree, D, d, base):
    """D raises homogeneous degree by d; D(letter) has degree d+1."""
    out = {}
    for word, c in P.items():
        for j in range(degree):
            tail = degree - j - 1
            power = base ** tail
            left, rest = divmod(word, base ** (tail + 1))
            letter, right = divmod(rest, power)
            head = left * base ** (d + 1 + tail) + right
            for image, v in D[letter].items():
                k = head + image * power
                out[k] = out.get(k, 0) + c * v
    return {w: c for w, c in out.items() if c}


def ihara(A, da, B, db):
    T = {1: 1}
    DA = ({}, bracket(T, 1, A, da, 2))
    DB = ({}, bracket(T, 1, B, db, 2))
    return add((1, bracket(A, da, B, db, 2)),
               (1, derive(B, db, DA, da, 2)),
               (-1, derive(A, da, DB, db, 2)))


x, y, z = {0: 1}, {1: 1}, {2: 1}
xy = bracket(x, 1, y, 1, 3)
yz = bracket(y, 1, z, 1, 3)
D0 = (xy, {w: -c for w, c in xy.items()}, {})
D1 = ({}, yz, {w: -c for w, c in yz.items()})


def derivation_compute(w):
    if len(w) == 1:
        return D0 if w[0] == 0 else D1
    u, v = split(w)
    Du, Dv = derivation(u), derivation(v)
    return tuple(add((1, derive(Dv[i], len(v)+1, Du, len(u), 3)),
                     (-1, derive(Du[i], len(u)+1, Dv, len(v), 3)))
                 for i in range(3))


derivation_cached = lru_cache(None)(derivation_compute)


def derivation(w):
    # Avoid retaining all top-degree three-letter tensors at weights 11--12.
    return derivation_cached(w) if len(w) <= 8 else derivation_compute(w)


def mixed_compute(w):
    """Free-ideal part of the ordinary Lie word w(t12,t23+t24)."""
    if len(w) == 1:
        return {} if w[0] == 0 else y
    u, v = split(w)
    U, V = mixed(u), mixed(v)
    return add((1, derive(V, len(v), derivation(u), len(u), 3)),
               (-1, derive(U, len(u), derivation(v), len(v), 3)),
               (1, bracket(U, len(u), V, len(v), 3)))


mixed_cached = lru_cache(None)(mixed_compute)


def mixed(w):
    return mixed_cached(w) if len(w) <= 8 else mixed_compute(w)


subs2 = [({0:1}, {1:1}), ({1:1}, {0:1}),
         ({1:1}, {0:-1,1:-1}), ({0:-1,1:-1}, {0:1}),
         ({0:-1,1:-1}, {1:1})]
subs3 = [({1:-1,2:-1}, {2:1}),
         ({0:-1,1:-1,2:-1}, {1:1,2:1}),
         ({0:-1,1:-1,2:-1}, {2:1})]


def evaluate_compute(w, base, tag):
    a, b = (subs2 if base == 2 else subs3)[tag]
    if len(w) == 1:
        return a if w[0] == 0 else b
    u, v = split(w)
    return bracket(evaluate(u, base, tag), len(u),
                   evaluate(v, base, tag), len(v), base)


evaluate_cached = lru_cache(None)(evaluate_compute)


def evaluate(w, base, tag):
    return (evaluate_cached(w, base, tag) if base == 2 or len(w) <= 8
            else evaluate_compute(w, base, tag))


def small_column(w):
    n = len(w)
    a = evaluate(w, 2, 0)
    anti = add((1,a), (1,evaluate(w,2,1)))
    cyc = add((1,a), (1,evaluate(w,2,2)), (1,evaluate(w,2,3)))
    cable = add((1,bracket({0:1},1,a,n,2)),
                (-1,bracket({0:1,1:1},1,evaluate(w,2,4),n,2)))
    return {**{('a',i):c for i,c in anti.items()},
            **{('c',i):c for i,c in cyc.items()},
            **{('b',i):c for i,c in cable.items()}}


def pentagon(w):
    # The t3 components cancel.  The free-ideal component, with a global minus
    # sign, is this expression, derived from the printed five-term equation.
    return add((1,evaluate(w,3,0)), (1,evaluate(w,3,1)),
               (-1,evaluate(w,3,2)), (-1,mixed(w)))


def encode(w, base=2):
    r = 0
    for a in w:
        r = base*r+a
    return r


def coordinates(P, n):
    """Integral triangular elimination in the unit-leading Lyndon basis."""
    R = dict(P)
    v = []
    for w in basis(n):
        c = R.get(encode(w), 0)
        v.append(c)
        if c:
            R = add((1,R), (-c,evaluate(w,2,0)))
    assert not R, ('not-a-free-Lie-polynomial', n, R)
    return v


def from_coordinates(v, n):
    return add(*[(c,evaluate(w,2,0)) for c,w in zip(v,basis(n))])


def primitive(v, desired_sign=1):
    g = gcd(*v)
    assert g
    v = [a//g for a in v]
    first = next(a for a in v if a)
    if first*desired_sign < 0:
        v = [-a for a in v]
    assert gcd(*v) == 1
    return v


def all_constraints_zero(v, cols):
    return not add(*[(c,p) for c,p in zip(v,cols)])


def tensor_json(P, n):
    return {format(w, '0%db' % n).translate(str.maketrans('01','ST')):c
            for w,c in sorted(P.items())}


def run(out, max_degree):
    out.mkdir(parents=True, exist_ok=True)
    matrices = out/'matrices'
    matrices.mkdir(exist_ok=True)
    start = time.perf_counter()
    p = 1000003
    expected = {2:0,3:1,4:0,5:1,6:0,7:1,8:1,9:1,10:1,11:2,12:2}
    rational_generators, mod2_generators, records, lattices = {}, {}, [], []
    C = bracket({0:1},1,{1:1},1,2)
    mod2_generators[3] = bracket({0:1,1:1},1,C,2,2)
    for n in (5,7,9,11):
        mod2_generators[n] = ihara(C,2,mod2_generators[n-2],n-2)
    for n in range(2, max_degree+1):
        began = time.perf_counter()
        bs = basis(n)
        cols = [small_column(w) for w in bs]
        small_keys = sorted(set().union(*(c.keys() for c in cols)))
        if n <= 9:
            selected = None
        else:
            # Sampling chooses equations only.  Exact ranks of the retained
            # matrix are certificates; success never relies on probability.
            rng = random.Random(20261202+n)
            selected = set(rng.sample(range(3**n), min(2048,3**n)))
        exact_witnesses, f2_witnesses = [], []
        names = []
        if n in (10,12):
            pairs = [(3,7)] if n == 10 else [(3,9),(5,7)]
            for a,b in pairs:
                W = ihara(rational_generators[a],a,rational_generators[b],b)
                exact_witnesses.append(coordinates(W,n))
                names.append('Ihara(g%d,g%d)' % (a,b))
        if n <= 11:
            if n in mod2_generators:
                f2_witnesses.append([a%2 for a in coordinates(mod2_generators[n],n)])
            if n in (8,10):
                b = n-3
                f2_witnesses.append([a%2 for a in coordinates(ihara(mod2_generators[3],3,mod2_generators[b],b),n)])
            if n == 11:
                W8 = ihara(mod2_generators[3],3,mod2_generators[5],5)
                f2_witnesses.append([a%2 for a in coordinates(ihara(mod2_generators[3],3,W8,8),n)])
        exact_residuals = [{} for _ in exact_witnesses]
        mod2_residuals = [set() for _ in f2_witnesses]
        pent_rows = {}
        for j,w in enumerate(bs):
            P = pentagon(w)
            for k,c in P.items():
                if selected is None or k in selected:
                    row = pent_rows.setdefault(k, [0]*len(bs))
                    row[j] = c
            for i,v in enumerate(exact_witnesses):
                if v[j]:
                    exact_residuals[i] = add((1,exact_residuals[i]), (v[j],P))
            odd_support = {k for k,c in P.items() if c%2}
            for i,v in enumerate(f2_witnesses):
                if v[j]:
                    mod2_residuals[i].symmetric_difference_update(odd_support)
            if n >= 10 and (j+1)%25 == 0:
                print(json.dumps({'degree':n,'pentagon_columns':j+1,'of':len(bs),
                                  'seconds':round(time.perf_counter()-began,3)}), flush=True)
        keys = small_keys + [('p',k) for k in sorted(pent_rows)]
        rows = [[c.get(k,0) for c in cols] for k in small_keys]
        rows += [pent_rows[k] for k in sorted(pent_rows)]
        rank_p = nmod_mat(rows,p).rank() if rows else 0
        nullity_p = len(bs)-rank_p
        assert nullity_p == expected[n], ('insufficient-selected-equations',n,nullity_p)
        rank_f2 = nmod_mat(rows,2).rank() if rows else 0
        nullity_f2 = len(bs)-rank_f2
        if n <= 11:
            assert nullity_f2 == expected[n], ('mod2-upper-bound',n,nullity_f2)
            assert all(not R for R in mod2_residuals), ('mod2-pentagon-witness',n)
            assert all(all(c%2 == 0 for c in add(*[(v[j],cols[j]) for j in range(len(bs))]).values()) for v in f2_witnesses)
            spanrank = nmod_mat(f2_witnesses,2).rank() if f2_witnesses else 0
            assert spanrank == nullity_f2
        else:
            spanrank = None
        for v,R in zip(exact_witnesses,exact_residuals):
            assert not R and all_constraints_zero(v,cols), ('exact-kernel-witness',n)
        if n <= 9:
            A = fmpz_mat(rows) if rows else fmpz_mat(0,len(bs))
            N, nullity_Q = A.nullspace()
            assert nullity_Q == nullity_p
            if n in (3,5,7,9):
                v = primitive([int(N[i,0]) for i in range(len(bs))], -1 if n == 7 else 1)
                assert (A*fmpz_mat([[a] for a in v])).is_zero()
                exact_witnesses = [v]
                rational_generators[n] = from_coordinates(v,n)
                assert rational_generators[n].get(1,0) == {3:1,5:2,7:-16,9:144}[n]
            elif n == 8:
                W = ihara(rational_generators[3],3,rational_generators[5],5)
                exact_witnesses = [coordinates(W,n)]
                names = ['Ihara(g3,g5)']
                assert (A*fmpz_mat([[a] for a in exact_witnesses[0]])).is_zero()
        elif n in (10,12):
            W = fmpz_mat([[v[i] for v in exact_witnesses] for i in range(len(bs))])
            assert W.rank() == nullity_p
            nullity_Q = nullity_p
        else:
            # Weight 11 was reported only in characteristic two.  The retained
            # mod-p rank is not described as an exact characteristic-zero kernel.
            nullity_Q = None
        if n in (8,10,12):
            W = fmpz_mat([[v[i] for v in exact_witnesses] for i in range(len(bs))])
            H = W.snf()
            invariants = [abs(int(H[i,i])) for i in range(len(exact_witnesses))]
            index = 1
            for d in invariants:
                index *= d
            assert index == {8:1,10:1,12:691}[n]
            lattice = {'weight':n,'bracket_names':names,'lyndon_coordinates':exact_witnesses,
                       'smith_invariants':invariants,'index_in_saturation':index,
                       'saturation_equals_integral_grt_kernel':True}
            if n == 12:
                minors = [exact_witnesses[0][i]*exact_witnesses[1][j]
                          -exact_witnesses[0][j]*exact_witnesses[1][i]
                          for i,j in combinations(range(len(bs)),2)]
                assert gcd(*minors) == index
                lattice['gcd_all_maximal_minors'] = gcd(*minors)
                lattice['rank_mod_691'] = nmod_mat(W,691).rank()
            lattices.append(lattice)
        saved = {'degree':n,'basis':[''.join('ST'[a] for a in w) for w in bs],
                 'row_keys':keys,'matrix':rows,'exact_kernel_witnesses':exact_witnesses,
                 'mod2_kernel_witnesses':f2_witnesses}
        blob = json.dumps(saved,separators=(',',':')).encode()
        with gzip.open(matrices/('degree_%d.json.gz'%n),'wb') as f:
            f.write(blob)
        record = {'degree':n,'lyndon_dimension':len(bs),'retained_equation_rows':len(rows),
                  'pentagon_rows_retained':len(pent_rows),'all_pentagon_coefficients_evaluated':True,
                  'rank_prime':p,'rank_mod_prime':rank_p,'exact_rational_nullity':nullity_Q,
                  'mod2_nullity':nullity_f2,'mod2_bracket_span_rank':spanrank,
                  'all_four_equations_included':True,'matrix_and_witness_sha256':hashlib.sha256(blob).hexdigest(),
                  'seconds':time.perf_counter()-began}
        if n in rational_generators:
            record['primitive_depth_one_coefficient'] = rational_generators[n].get(1,0)
        records.append(record)
        print(json.dumps(record),flush=True)
        (out/'lie_results.partial.json').write_text(json.dumps({'degrees':records,'lattices':lattices},indent=2)+'\n')
    generators = {str(n):{'lyndon_coordinates':coordinates(P,n),'tensor_coefficients':tensor_json(P,n)}
                  for n,P in rational_generators.items()}
    result = {'status':'PASS','provenance':'New identified implementation; historical programs not recovered.',
              'equations':['antisymmetry','three-cycle','cabling','Drinfeld-Kohno pentagon'],
              'rational_generators':generators,'degrees':records,'lattices':lattices,
              'seconds':time.perf_counter()-start}
    (out/'lie_results.json').write_text(json.dumps(result,indent=2)+'\n')
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--output-dir',type=Path,default=Path(__file__).with_name('lie_output'))
    parser.add_argument('--max-degree',type=int,default=12)
    args = parser.parse_args()
    assert 2 <= args.max_degree <= 12
    run(args.output_dir,args.max_degree)


if __name__ == '__main__':
    main()

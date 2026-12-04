"""Main's own check of Proposition 4.2 (cyclic Kummer separation) of the reconstruction paper, from the definitions:
Gal(F(mu_l, a^{1/l}, b^{1/l})/F) = {(u, v, chi)} = F_l^2 x| F_l^*, acting on the roots a^{1/l} zeta^j by
j -> chi*j + u and on the roots of b by j -> chi*j + v. Enumerate all ordered pairs of group elements and count those
with a root of a fixed by both and no root of b fixed by both; compare with the paper's p_l.
(main 84594201, Claude Opus 5.5 at effort max, 3 Dec 2026)  usage: python -I -B check_separation.py"""
from fractions import Fraction as Fr
import itertools
import json
import sys

out = {}
for l in (3, 5, 7):
    G = [(u, v, c) for u in range(l) for v in range(l) for c in range(1, l)]
    good = 0
    for g1, g2 in itertools.product(G, repeat=2):
        fa = any((g1[2] * j + g1[0]) % l == j and (g2[2] * j + g2[0]) % l == j for j in range(l))
        fb = any((g1[2] * j + g1[1]) % l == j and (g2[2] * j + g2[1]) % l == j for j in range(l))
        if fa and not fb:
            good += 1
    count = Fr(good, len(G) ** 2)
    L = Fr(l)
    paper = (1 - 1 / (L - 1) ** 2) * (1 / L) * (1 - 1 / L) + (1 / (L - 1) ** 2) * (1 / L ** 2) * (1 - 1 / L ** 2)
    out[l] = {"enumerated": str(count), "paper_formula": str(paper), "equal": count == paper,
              "at_least_1/(2l)": paper >= Fr(1, 2 * l)}
json.dump(out, sys.stdout, indent=1)

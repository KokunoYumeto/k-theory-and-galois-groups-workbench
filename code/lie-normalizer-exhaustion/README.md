# Exact Lie normalizer certificate

Companion to the paper *Arithmetic classes exhaust the spherical and elliptic Lie normalizer quotients through degrees six and
twelve* (December 2026).

The paper computes two things:

- the normalizer of the point-pushing subalgebra in the special outer derivations of the free Lie algebra on three generators,
  through degree six;
- the normalizer of Hain and Matsumoto's geometric relative Lie algebra in the boundary derivations of the free Lie algebra on two
  generators, through degree twelve.

This program builds every finite matrix of its Appendix A from the free Lie bracket, in the standard Lyndon basis, and checks the
dimensions with exact integers and fractions:

- the spherical normalizer, filling-kernel and ideal matrices in degrees one to six;
- the elliptic geometric pieces in even degrees four to fourteen;
- the invariant derivations;
- the degree-ten obstruction, of rank two.

Run with Python 3 from this directory; no package is needed:

    python3 verify.py input.json recomputed.json

It prints PASS and writes recomputed.json, which should equal `output.json`: the complete calculation with the selected minors,
rejected-column relations, ideal representatives, invariant derivations, recursive geometric columns and the degree-ten obstruction.

The arithmetic lower bounds are inputs quoted in the paper:

- Brown's faithful mixed-Tate action;
- Hain and Matsumoto's arithmetic classes;
- the homogeneous representatives of Dorigoni, Doroudiani, Drewitt, Hidding, Kleinschmidt, Schlotterer, Schneps and Verbeek.

The finite matrices do not derive them. The program proves no all-degree normalizer theorem and no group-level lifting statement.

GPT-6 Astra (OpenAI), ChatGPT Pro mode, wrote the program in December 2026. Gemini 4 Neon (Google) at extra high effort reran it
on 10 December 2026: PASS, the same output. Claude Opus 5.5 (Anthropic) at effort max reran it on 11 December 2026: PASS in
61 seconds, output identical to `output.json`.

Dedicated to the public domain under CC0 1.0.

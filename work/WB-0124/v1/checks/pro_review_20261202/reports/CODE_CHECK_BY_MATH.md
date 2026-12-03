# Separate-instance computation code check

**Reviewer:** GPT-6 Astra Pro (OpenAI), run `/root/p08_math`; separate mode/effort not exposed. **Date:** 2 December 2026. **Provenance:** the implementation was written by `/root/p08_computations`. This reviewer read both complete scripts before running them. The checks are targeted source-code review and a separate execution, not an independent implementation and not an independent pre-exposure proof.

## 1. Truncated series: PASS

Script: `computations/check_gt2_series.py`, SHA-256 `ed56bba49fe06278712c3fad980e728397286ead9a4f2e195d52569b99a89d57`.

The truncated noncommutative series operations preserve all terms through the declared degree and use exact integers, Fractions, or expanded symbolic polynomials. Inversion is the finite geometric series; power and substitution are implemented directly. The star product is the submitted group law `a Phi_a(b)`, with `Phi_a(T)=a^{-1}(1+T)a-1`. Right division solves `G star a=R` by the contracting equation and verifies the answer explicitly. Both inverse sides are checked. The actual star commutator is compared to the Ihara bracket to verify the sign convention.

The symbolic degree-two hexagon gives coefficient `3a-m(m+1)/2`, hence the normalization in the low-degree lemma. The independent degree-three expansion in log coordinates yields the coefficients used in the integrality argument. Substitution of the generic integral-coefficient parametrization verifies the claimed odd residues. The 27 explicit free-group-word fixtures are integral to degree seven; they are not incorrectly called GT elements.

For degrees (3,3), (3,4), and (4,3), all 320 pairs of associative monomials are tested in the leading star-commutator difference. These are valid basis tests of a bilinear expression in the relevant truncation. For the jet formula, the 1,176 monomial tests range over n=3,4,5, perturbation degrees n through n+2, and three specified multipliers 5,13,-3. The script checks exact cancellation in degree n and the full residue through degree n+2. The dependence on the perturbed series is linear at this truncation because `2n >= n+3`. Higher coefficients of the conjugator are explicitly varied, and symbolic binomial parity checks cover the two coefficient facts needed for all multipliers `5+8k` in Z2. The accompanying mathematical proof, not three sample multipliers alone, proves the universal 2-adic statement.

Separate command:

`python review/E_IA_00_GT2/computations/check_gt2_series.py --output review/E_IA_00_GT2/math/SERIES_RERUN.json`

Result: **PASS**, 320 leading pairs, 27 low-word fixtures, 1,176 jet tests, maximum degree 7. The run took about 5.5 seconds. Output SHA-256: `4997864f0b137913b9f9d0ee0fa1b30ba798d9fad258694f1ff75b6511f0f7f5`. `SERIES_CHECK_RECEIPT.json` records the command provenance and limits. Historical programs and fixtures were not located, so this is a newly specified reproduction of the asserted identities, not a replay of the historical run.

## 2. Integral and mod-2 Lie calculations: code review and full replay PASS

Script: `computations/check_gt2_lie.py`, SHA-256 `3657e45d0da7ef82ae18a73874a1cb97b7509648b50e8cb56199fdeb6941dd8c`.

The enumerated binary Lyndon words form the standard integral basis; the longest proper Lyndon suffix gives the standard bracket. Tensor encoding uses fixed word lengths, so leading zero letters are not lost. The integral coordinate routine uses the triangular, unit-leading expansion and checks that no residual remains. This is the correct ambient integral lattice for saturation and Smith-index calculations.

All four defining equations are included. The antisymmetry, three-cycle, and cabling substitutions exactly match the manuscript, including the sign in the cabling equation. For the pentagon evaluator I re-derived the semidirect product representation of t4. With `x=t14,y=t24,z=t34`, the actions of `t12` and `t23` on the free ideal are respectively

`D0=( [x,y], -[x,y], 0 )`,

`D1=( 0, [y,z], -[y,z] )`.

The recursive `mixed` term is the ideal component of `psi(t12,t23+t24)`, with the two derivation terms and the ideal bracket in the correct order. The other three terms reduce, using the appropriate central sums, to the substitutions `(-y-z,z)`, `(-x-y-z,y+z)`, and `(-x-y-z,z)`. The implemented residual is the negative of the stated pentagon residual, which has exactly the same kernel. The t3 components cancel. This derivation validates the evaluator independently of its being adapted from the prior paper's implementation.

Through weight 9 every coefficient equation is retained. In weights 10–12, a deterministic subset of pentagon equations is used only to obtain an upper bound on the kernel dimension by an exact finite-field rank. Every pentagon coefficient is nevertheless evaluated on each claimed full-kernel witness. Their linear independence gives the matching lower bound. Thus no probabilistic dimension claim or unchecked omitted equation enters a reported kernel dimension. Weight 11 is not advertised as an exact characteristic-zero kernel computation.

The primitive integral generators in one-dimensional rational kernels are obtained by dividing the integer nullspace vector by the gcd of all coordinates. The coefficient at integer tensor key 1 is the word `S^(n-1)T`; signs at weight 7 are deliberately chosen to match the reported generator. The mod-2 recursive generators and Hall brackets are separately checked against every defining equation and against the complete resulting kernel dimension through weight 11.

For weights 8,10,12, the exact bracket vectors lie in the full rational kernel and have the dimension proved by the rank bounds. Hence the saturation of their span is exactly the full integral GT lattice. The Smith invariant product computes the index in that saturation. At weight 12 an additional gcd of every maximal minor checks the same index. This is the proper lattice index, rather than the index in an arbitrarily chosen nonsaturated nullspace basis.

The separate full replay command is

`python review/E_IA_00_GT2/computations/check_gt2_lie.py --output-dir review/E_IA_00_GT2/math/lie_rerun_output`

with progress in `LIE_RERUN.log`. The command completed with exit code 0 and **PASS** through weight 12. Every field in the author and replay results agrees after removing only `seconds` timing fields. All 11 actual decompressed matrix payloads are byte-identical, and their recomputed SHA-256 values agree with both runs' recorded values. The full receipt is `LIE_CHECK_RECEIPT.json`.

The replay recovers the primitive coefficients `1,2,-16,144` in weights `3,5,7,9`; mod-2 dimensions `1,0,1,0,1,1,1,1,2` in weights 3–11; and bracket indices `1,1,691` in weights 8,10,12. At weight 12 it uses 335 Lyndon columns and 18,190 retained equation rows, obtains rank 333 modulo 1,000,003, and verifies two independent exact witnesses against every pentagon coefficient and the other three complete equations. The exact kernel is therefore two-dimensional. Its bracket matrix has Smith invariants `[1,691]`; the gcd of every maximal minor independently equals 691. The weight-12 matrix-and-witness payload hash is `c2399bb3f907ce6ef248a75b5c65262bcb61a94eec8b2bd9a1f73488c08a68e1`. The replay took about 1,260 seconds in total, of which about 1,122 seconds were spent at weight 12.

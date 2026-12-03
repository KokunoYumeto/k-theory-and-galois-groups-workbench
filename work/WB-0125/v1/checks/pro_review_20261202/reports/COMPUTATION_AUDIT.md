# GPT-6 Astra Pro — exact computation audit for E_IA_00B_SHADOWS

Reviewer: GPT-6 Astra Pro (OpenAI), `p01_recursion`; separate runtime mode and effort setting not exposed. Date: 2 December 2026. All programs described here were newly implemented after the manuscript and formulas were read, except the separately attributed root/PARI and math-reviewer programs. No independent mathematical re-proof or historical-code replay is claimed.

## 1. Original-code search and historical claims

The cited public workbench is `https://github.com/KokunoYumeto/k-theory-and-galois-groups-workbench`. Its pinned commit is `c4210390d6608fdf542262e52357a3e72310df82`, dated2026-12-02; the commit's git-tree SHA is `482df252ef58f012da6269e1f1525e4d636c566b`. The complete recursive path listing has295 entries and is not truncated. The API response and commit metadata are preserved outside this deliverable in `sources/p07`. The initial tree endpoint accepted the commit alias and returned that alias in its top-level SHA; the actual git-tree SHA was obtained from the commit object. These identifiers are distinguished deliberately.

I inspected the public workbench's index and relevant old GT programs: WB-0093's `fork2_gt_check.py`, and WB-0010's `check_examples.py` and `search_examples.py`. They concern different quadratic/modular quotient checks and small noninvertible substitutions. They do not supply this paper's 1946 marked kernels, ten fake targets, unnamed fourteen cyclic fixtures, or current quotient-shadow fixtures. The attached current-paper files and relevant catalogue keyword searches likewise did not identify those programs. This is a bounded, documented retrieval result, not a claim that every historical archive anywhere was searched.

The following assertions retain their historical attribution in the audit but **were not reproduced as historical runs**:

- 1946 marked kernels of quotient order at most1000, ten fake targets, five at486 and five at972, each two-thirds fake;
- the exact historical quotient choices at1458 and4374 when no presentation is supplied;
- the exact unnamed fourteen cyclic `(M,n)` inputs;
- the unspecified coefficient moduli of the original coinvariant checks;
- the original script behind the modular, free-Lie, and degree-four checks.

This lack of fixtures is not evidence that the historical counts are wrong. It prevents claiming that those old runs were replayed. New, fully specified replacements are used below, following the parent's D009 decision. Original third-party papers and unchanged fetched source files are excluded from the return package.

## 2. Completed new exact suites

|Program / owner|Explicit inputs|Completed result|
|---|---|---|
|`check_matrix_targets.py` / this reviewer|q=5,7; every admissible m modulo2q and every SL2(q) matrix f|4992 candidate pairs;40 and84 shadows; all accepted pairs satisfy the exact signed Nakamura formula and generate the pure image|
|same|PSL2(13),k7; PSL2(41),k21 andk7|Trace-square object counts3,6,3; all displayed representatives generate the whole simple group|
|same|p41,k21,lambda3,k'7|Explicit phi,psi,f verify all three braid identities; four old/new simple projections onto; six pairwise kernel witnesses for each family; PB2 index3 and PB3 abelian obstruction index27|
|`check_cyclic_linear.py` / this reviewer|All30 pairs2≤M≤16,n∈{3,5}|Multiplier-one dimension floor(M/2), with explicit Laurent-polynomial lifts; every one of708 admissible multiplier classes has exactly n^floor(M/2) hexagon solutions|
|same|Every2≤M≤66|65 exact integer Smith forms have the stated free rank and only2-power torsion; the only nontrivial torsion in this range is Z/2 atM60|
|`check_coinvariants.py` / this reviewer|M2..6, coefficient fieldsF7 andF11|Ten explicit Schreier/Fox representations; A dimensions5,8,11,14,17; exterior coinvariant dimension zero in all ten|
|`check_free_lie.py` / this reviewer|Homogeneous commutator degrees2..10; characteristics2,3,5,7,11 and characteristic zero|All claimed odd-prime extra solutions reproduced; no additional mod2 dimension in this range|
|`check_pentagon_series.py` / this reviewer|f=[x,y], exact displayed five cofaces, four-strand Artin action overZ, total degree≤4|Two pentagon actions agree exactly, and their common action is nonidentity|
|`check_ab_groups.py` / mathematical reviewer; separately read/replayed here|Explicit targets486,1458,4374; exact class-three quotient|18/6,18/6,18/18 hexagon/genuine counts and direct Lochak–Schneps survivor sets6/6/18 for the explicit replacements; class-three quotient order729|
|`check_dessins_elliptic.py` / mathematical reviewer; separately read/replayed here|Displayed degree9/19/171 permutations and elliptic formulas|3,6,18 classes; genuine orbit6, combined orbit18; monodromy81,171,4617; cubic discriminant729 and exact tripling/contact checks|
|`certify_class_numbers.gp` / root; separately read/replayed here|Three quadratic fields and the conductor163 cubic|Certified class groupsC3,C3,C5,C2×C2; each `bnfcertify` returns1|

The new class-two order4374 target is not the class-three order4374 target of B. The former is a precisely stated replacement for an unspecified historical computation; the latter is independently verified by the class-three generated-unit model. The paper must keep those inputs distinguishable.

## 3. Modular and PSL2 algorithms

Matrices are flat4-tuples of integer residues. Multiplication, inversion, powers, and subgroup closure are exact. PSL2 elements are canonicalized under A↦−A. The modular enumeration uses Dolgushev–Guynee's original braid hexagons (3.3)–(3.4), including the factor c^m= (−I)^m. The central factor was initially omitted during development; the resulting assertion failure exposed it, and it was corrected before the final successful run. No failed development run is represented as a result.

Every candidate f is eligible as a commutator image because F2 maps onto the perfect SL2(q) in these cases. Accepted candidates are separately checked for the braid relation, central relation, Delta identity, exact D-conjugation, pure-image generation, and the signed arithmetic formula. The enumeration finds40 forq5 and84 forq7, not merely the predicted cardinality without inspecting candidates.

For F, trace-zero S and trace-one R are constructed explicitly, all product traces are examined, and representatives are grouped by trace square. The actual generated projective groups are enumerated, with orders1092 and34440. For the weakened-generation example the code finds psi with first generator *equal* to phi(sigma1)^3. It records the actual matrices. The four-factor image is certified using full simple projections and distinct kernels, invoking the separately checked subdirect-product argument; it is not an enumeration of34440^4 elements.

## 4. Cyclic hexagons and Smith forms

The first cyclic calculation represents the commutator module by Laurent monomials X^aY^b,0≤a,b<M, and maps them to the three cyclic restrictions. Its exact finite-field constraint rank gives the dimension of the multiplier-one solution space after quotienting the kernel of this representation. It verifies the displayed polynomial lifts integrally before reduction, including cases where n divides M, so no division by M or X−1 is silently performed in the coefficient ring.

A second, word-level calculation covers all m. It obtains the commutator images from Schreier coordinates in the three cyclic covers, computes the two affine hexagon matrices including the base word x^m z^m y^m, and checks equality of the coefficient and augmented ranks. Every admissible m has the asserted affine dimension. This gives exact counts even when the solution set is too large to list. It counts hexagon solutions; their identification with shadows uses the checked generation argument in Theorem D.

The even-distribution program constructs every relation exactly as printed, including [j]=[−j] and every allowed divisor distribution. The Smith normal forms are overZ, not floating-point rank estimates. All invariant factors greater than one are recorded. The M2 exception is handled explicitly.

## 5. Coinvariant algorithm

A spanning tree in the Cayley graph of(Z/M)^2 supplies a free Schreier basis of rankM²+1 for K. Each basis word is mapped into the abelianizations of three cyclic covers, giving the quotient A directly. Independent columns give a basis of its image. The theta and tau substitutions are evaluated on every Schreier generator, including dependent columns; the program verifies that the resulting action factors through this image. It checks S²=R³=(SR)^{2M}=1, constructs the induced exterior-square matrices, and computes the rank of the full coinvariant relation space. The ten coefficient fields are explicit replacements, not assumed historical fixtures.

## 6. Integral free-Lie algorithm and output

The ambient Lie basis consists of the standard Lyndon words in two letters. The brackets are expanded in the free associative algebra overZ, so no denominators or characteristic-zero-only identities are used. The antisymmetry and three-cycle equations are evaluated directly. The pentagon uses the integral split description

`t4 = t3 semidirect Lie(x=t14,y=t24,z=t34)`.

The t12 derivation sends(x,y,z) to([x,y],[y,x],0), and t23 sends it to(0,[y,z],[z,y]). The free-factor component of psi(t12,t23+t24) is computed recursively with these actual derivations. The other three pentagon terms reduce to the explicit inner-action substitutions psi(−y−z,z), psi(−x−y−z,y+z), and psi(−x−y−z,z); the t3 components cancel. This is a faithful integral calculation, rather than a test in one unrelated finite-dimensional quotient.

|Degree|Lyndon dimension|Nonzero equation rows|Q nullity|F2 nullity|Relevant extra nullity|
|---:|---:|---:|---:|---:|---|
|2|1|2|0|0|F3:1|
|3|2|12|1|1|—|
|4|3|56|0|0|F5:1|
|5|6|210|1|1|—|
|6|9|638|0|0|F7:1|
|7|18|2058|1|1|—|
|8|30|6224|1|1|—|
|9|56|19170|1|1|—|
|10|99|57782|1|1|F11:2|

FLINT computes exact integer/rational ranks and exact prime-field ranks. The full integral matrices, ordered row labels and basis lists are preserved under `free_lie_matrices/` as compressed JSON, with hashes of their uncompressed coefficient arrays. The degree-ten calculation does not extrapolate from smaller degrees. Since the integer kernel is saturated, its reduction has the same dimension as its characteristic-zero kernel; comparing nullities is exactly the stated lift test. Degree one is excluded by the commutator condition. No cabling condition is added.

## 7. Artin/Magnus pentagon and proof limit

The Artin braid generators and their inverses act on the four group-like series1+Xi. The implementation checks their inverse, braid, and far-commutativity identities before evaluating the five actual coface commutator words. It uses integer coefficients throughout and retains every term of total degree≤4. The left/right actions agree; their common images have nonzero degree-three and degree-four terms, so the equality test is not vacuous. The inference to membership in gamma4 also uses graded injectivity of the Artin action, explained in the proof audit; a truncated equality is not mislabeled as a freestanding proof of that structural theorem.

## 8. Separate checking, repairs, and completion

The peer programs were copied to temporary directories before replay, leaving their original outputs untouched. `AB_DESSINS_REPLAY_BY_RECURSION_RECEIPT.json` records exact source/output hashes. During the code check I identified the elliptic denominator issue and the mathematical reviewer replaced mere nonzero remainders by unit-ideal checks; the final script and replay pass. `CLASS_NUMBERS_REPLAY_BY_RECURSION_RECEIPT.json` records the certified PARI replay and actual binary hash.

The other mathematical reviewer has completed independent instance code reads and isolated replays of all five final programs. All pass and match the original outputs apart from elapsed times; the five named receipts and `CODE_CHECK_BY_MATH.md` bind the actual final sources. These are separate checks/replays, not independently written implementations. The final source-review receipt will bind the exact manuscript hash. Original calculations and failed development assertions are accurately distinguished from final passing executions; no unavailable historical fixture or formal certificate is asserted to have been recovered.

Final A/B extension: source `d7ab34a7462703c71d1335018acc562e16c80f24d66dc0451138659ba7f6abf7` directly exhausts both BDHP Corollary1.8 equations for g and h, in both multiplier-modulo-three branches. This reviewer read the actual source on p.7, separately checked the added code, and replayed it successfully. The final source hash of the paper is recorded in `../recursion/FINAL_SOURCE_CHECK.json`.

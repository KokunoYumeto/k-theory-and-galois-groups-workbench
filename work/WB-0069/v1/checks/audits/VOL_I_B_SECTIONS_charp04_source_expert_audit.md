# Paper04 source and expert audit

Snapshot: 2026-11-30T07:03:04Z. Auditor: GPT-6 Astra (OpenAI), ChatGPT Pro mode; effort not exposed; paper04 assembler. No human review. This is exposed source-guided assembly and a complete expert proof check, not an independent reproof.

## Outcome and precise reading

**PASS at the printed mathematical scope. Separate independent-reconstruction and final editorial gates remain open.** Source SHA-256: beeeb07874ff4ce09d1a06ae1d4597fb0034ee412501fd573dd97148a7bec0c5. PDF SHA-256: c3ae8901b267252ea798ffbe622857b0af800e08e8f90561e35f38350388956f. The PDF has 20 pages and zero overfull, underfull or unresolved-reference warnings.

The initial assembled text was read consecutively in complete spans1–260,261–520,521–780,781–1040,1041–1300,1301–1524, including every proof and bibliography entry. All subsequent mathematical and editorial changes were read in the complete source diff and in their revised context. The overview's integral identity was also read after correction. Exact final changed spans and hashes appear in VOL_I_B_SECTIONS_charp04_source_revision.json, with the full companion diff. The parent reported an additional whole newcomer/argument reading of the initial1,524-line manuscript; its final-diff sign-off is a separate parent-owned event.

## Mathematical checks

1. The geometric quotient alone is prime-to-p; G_K is whole throughout. The finite-field theorem includes every finite extension. The finitely generated theorem includes all hyperbolic compactification types and imperfect fields.
2. Free-fibre injection uses the Frattini automorphism kernel, the fully proved Magnus-centre calculation, and compactness to dominate finite quotients. No split discrete extension is assumed.
3. The configuration proof labels all punctures on a finite A-cover. Monodromy is trivial on boundary and compact homology, hence has r-group image. The core over A×A preserves a normal r-subgroup even if r divides |A|. No full mixed-prime fibre injection is claimed.
4. Lifting and specialization concern smooth proper pairs and a transverse fibre of multiplicity one. The arithmetic comparison is an isomorphism on geometric kernels and the identity on the whole G_k.
5. The boundary right-exact sequence follows from tame root charts and descent. The explicit Heisenberg commutator detects infinite r-inertia, the fibre injection preserves it, and two conjugations make transport lie over the identity proper group.
6. The open-subgroup lemma uses two finite cores without an index hypothesis. Compactification recovers the full pro-r group, its Frobenius action and the boundary residue degrees at every open level.
7. Point recognition uses finite intersections of section neighbourhoods and two compactness arguments. It does not presume surjective transitions on rational points or known labels.
8. P≠Q is now explicit in the orientation statement. Its primitive degree-one class at every finite r-power coefficient forces inertia multiplier one. The crossed homomorphism has residues(1,−1); its integral identity never divides by n.
9. Arithmetic Frobenius is specified on Hom(T_rJ,Z_r(1)). Self-normalization moves a comparison conjugator into central inertia, so the difference cocycle evaluates to zero over each individual residue field.
10. Nonzero Jacobian difference fibres have at most two pairs; the proof handles a shared base point, uniqueness of the degree-two pencil and inseparability in characteristic two. An odd-primary subgroup fixes p-primary torsion and every pair, giving one proper support field.
11. Exactness of the divisor-class order n rules out a geometric rth root even when r divides n. The constants tower has finite intersection with the support field, so the exceptional count is bounded and the displayed Weil inequality is impossible. No Boxall or exceptional-finiteness theorem is a premise.
12. The pointed-cover equivalence preserves full prime-to-p topology. Hilbert90 uniqueness specifies a(u)=u∘a⁻¹; the invariant divisor degree is −p^e and cannot be divisible by the free deck order. Characteristic covers, unique descent and norms give one fixed full path.
13. Proper specialization uses a smooth model with disjoint sections and arithmetic surjectivity from a normal henselian domain. Affine genus zero uses a multiplicative coordinate. Affine genus one uses a prime-to-p multiplication cover and a reduced generalized Jacobian; its torus has no geometric p-primary torsion, so the exact function degree contradicts the boundary zero count.
14. The characteristic-zero branch is separate and uses the full geometric profinite group. Its all-prime Kummer/Abel proof has Lang–Néron, Mordell–Weil and the number-field unit theorem at their proper scopes.

## Corrections made in the assembled reading

- Added P≠Q in the two-residue statement; the main proof already used only this case.
- Removed division by n from the overview.
- Made Π_C^Σ uniform and defined the arithmetic cusp quotient and root stack.
- Restricted expanded successor compactification/recognition to Σ⊂p′.
- Removed the duplicated statement at the start of the open-subgroup proof while preserving its full argument.
- Used only the direct necessary inclusion in the Kummer intersection before its explicit converse, avoiding an unnecessary inverse-limit assertion.
- Added exact primary Jacobian, unit theorem and Conrad locators, and explicit arithmetic Frobenius.
- Added ordinary theorem-type names in prose references, the Hilbert90 action convention, and the initial distinct-points contradiction hypothesis in the affine proof.

## Whole source statements and proofs

The following are full statement-plus-proof spans, not claims to have read entire large monolithic source files. Original source and independent-reconstruction files remain unchanged.

|Source|Statement|Whole lines|Proof-body SHA-256|
|---|---|---|---|
|VOL_I_B_SECTIONS_source/returns/ANABELIAN_A1/ANABELIAN_A1/ANABELIAN_A1_paper.tex|A.30|1604–1651|db187467021f57b9a5ab56c96f394cca317f3e055f5db7a1ff5fd99f711b5a1c|
|VOL_I_B_SECTIONS_source/returns/ANABELIAN_A1/ANABELIAN_A1/ANABELIAN_A1_paper.tex|A.2|126–170|8ad18d1652d5277765269db81df67e4d860c290e7fe53d1545be44ec2d872f31|
|VOL_I_B_SECTIONS_source/returns/ANABELIAN_A1/ANABELIAN_A1/ANABELIAN_A1_paper.tex|A.3|172–248|cb34dace07adf544bd7a7ad7234f065a700aba937d9de48baa7de643ca842d47|
|VOL_I_B_SECTIONS_source/returns/ANABELIAN_A1/ANABELIAN_A1/ANABELIAN_A1_paper.tex|A.4|250–324|3cab42b581fdeef6f91141b5a7b9d1f157965cdb1b0c483ccf58760b43ab9bde|
|VOL_I_B_SECTIONS_source/returns/ANABELIAN_A1/ANABELIAN_A1/ANABELIAN_A1_paper.tex|A.5|326–408|0d010c436f3c5475b763d778c11d1f024d19e8ad4f805f708612a996b3969a60|
|VOL_I_B_SECTIONS_source/returns/ANABELIAN_A1/ANABELIAN_A1/ANABELIAN_A1_paper.tex|A.14|961–981|8bfd000979121293b8a28c04b9e7c0aba3b6526a0e22e8d58089337b212cb4d3|
|VOL_I_B_SECTIONS_source/returns/ANABELIAN_A1_SUCCESSOR/ANABELIAN_A1_SUCCESSOR_paper.tex|A.15|1033–1192|12e158684d582b715641ec8780d4059924d54a2df32c9fa0ecca23e8f6808cb8|
|VOL_I_B_SECTIONS_source/returns/ANABELIAN_A1_SUCCESSOR/ANABELIAN_A1_SUCCESSOR_paper.tex|A.49|3249–3304|064fb23e862de1c67d9960c978f27bced67bb7db4016dc1f53cfcb1820253fa3|
|VOL_I_B_SECTIONS_source/returns/ANABELIAN_A1_SUCCESSOR/ANABELIAN_A1_SUCCESSOR_paper.tex|A.42|2614–2729|69a98ac8d1f6af07571b457f9f6b7b8fe2b0100e248aea7ce615491302ae6d30|
|VOL_I_B_SECTIONS_source/returns/ANABELIAN_A1_SUCCESSOR/ANABELIAN_A1_SUCCESSOR_paper.tex|A.43|2733–2763|fe77bf04b14c15b3f8e875ae75dfc81a311f12c25d19f74567af6d0ad535fa20|
|VOL_I_B_SECTIONS_source/returns/ANABELIAN_A1/ANABELIAN_A1/ANABELIAN_A1_paper.tex|A.31|1653–1700|b23d9a6ad59c0dba5ca44f29d289439caa9bbf6d5e955c4c09a2a204e0a03c42|
|VOL_I_B_SECTIONS_source/returns/ANABELIAN_A1/ANABELIAN_A1/ANABELIAN_A1_paper.tex|A.32|1702–1734|a521369c0cdef8425261560b4f75cb256da7e675387d9828ced254a9dfab361a|
|VOL_I_B_SECTIONS_source/returns/ANABELIAN_A1/ANABELIAN_A1/ANABELIAN_A1_paper.tex|A.33|1736–1802|358140f3360f0c42ffd244fabfa6edc413e25152eadd5054bcea329b948340b0|
|VOL_I_B_SECTIONS_source/returns/ANABELIAN_A1/ANABELIAN_A1/ANABELIAN_A1_paper.tex|A.1|66–99|5611c7c522f278d5a7ef929b26a5b898109627cfbd8a78f7e5fa18fb0462210f|
|VOL_I_B_SECTIONS_source/returns/ANABELIAN_A1/ANABELIAN_A1/ANABELIAN_A1_paper.tex|A.15|983–1023|a7f1953e320858bfdcf516377e36541721ca2d580d1b47273e88d647013e654e|
|VOL_I_B_SECTIONS_source/returns/ANABELIAN_A1/ANABELIAN_A1/ANABELIAN_A1_paper.tex|A.17|1063–1087|14ecfb61630ae0fb8e52d48fa78d48ecebdeccba0b17944b916bffcc5921a072|
|VOL_I_B_SECTIONS_source/returns/ANABELIAN_A1/ANABELIAN_A1/ANABELIAN_A1_paper.tex|A.18|1089–1119|a881201d6940a8f29e8a8b31e9d4e743814f660a0f3c5c51924c51f5833d583a|
|VOL_I_B_SECTIONS_source/returns/ANABELIAN_A1/ANABELIAN_A1/ANABELIAN_A1_paper.tex|A.19|1121–1212|b7c5ade25f3b8bf2f2d8d762607a42c901a932e201886250b5e651502f7ca3da|
|VOL_I_B_SECTIONS_source/returns/ANABELIAN_A1/ANABELIAN_A1/ANABELIAN_A1_paper.tex|A.20|1214–1258|c90a56dcf5c29963c6220f79b0425c91faa6e4d08a69ba068a581d3fac0b0c2f|
|VOL_I_B_SECTIONS_source/returns/ANABELIAN_A1/ANABELIAN_A1/ANABELIAN_A1_paper.tex|A.21|1260–1311|51666536c4b607783232d8e229910813275a50ca8fc236d82f61688b7c3f3637|
|VOL_I_B_SECTIONS_source/returns/ANABELIAN_A1_SUCCESSOR/ANABELIAN_A1_SUCCESSOR_paper.tex|B.68|12447–12553|cb25061463177c52207bdce9081fa67e820d986b50945f7b0ee3c0460b4b6040|

Contextual base-source reading spans were1–408,950–1325,1320–1375,1580–1805; successor spans were1015–1200,1290–1420,2610–2766,3249–3345,12447–12580. Incidental neighbouring text in these spans is not a certificate of the neighbouring theorems. The optional finite-exception route was read for comparison, but the paper uses the elementary support-field route.

## Source provenance

The SOURCE_LOCATORS and source_verification records distinguish current-run source-auditor openings from additional assembler openings. Complete audit records were read before reusing their verified references. Milne's generalized-Jacobian modulus description is §8, printedp28/PDFindex27; Proposition9.1 on connected abelian covers is separately printedp30/PDFindex29. Conrad Theorem2.1 and Example2.4 and Milne ANT Theorem5.1 were read in primary local texts. The Milne Jacobian and étale-cohomology PDFs were opened on the primary web source; direct local requests returned HTTP406 and no local copy is invented.

SGA1 XIII2.10 is a section. Recomposed printed and original marginal page numbers are distinguished. Hoshi–Sawada–Tsujimura2024 has the full tame base; Hoshi–Tsujimura2026 has the full-étale affine Artin–Schreier hypotheses. Neither is promoted beyond those scopes.

## Classification and remaining gates

The crosswalk has exactly20 rows, one per printed statement, with canonical ledger IDs verified against the existing classification. No global classification was changed. The p∈Σ successor extension, arbitrary-prime-set criteria, the full nonreduced-modulus/abelianization B.68 statement, and distinct primitive-cover or small-cover witness constructions remain separate at unprinted scopes. There is no blanket subsumption of a source return.

The finite-field statement-only independent reconstruction remains open at this snapshot, and prior unsuccessful attempts remain immutable. Final parent changed-text/newcomer sign-off, all-page visual verification of the final PDF, global metadata and filing are separate gates. This audit does not claim them complete.

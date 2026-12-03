# Proofs and evidence for the verdicts

Model: GPT-6 Astra Pro (OpenAI); separate mode and effort setting not exposed by the runtime. 2 December 2026.

## 1. What is being compared

The three named CHANGES rows are all decided in VERDICTS.tsv. They identify a Claude-origin source with specified historical Pro contributions, but do not supply a located Pro original or an actual diff. The review therefore covers the entire supplied paper. It does not invent an earlier version or infer an unrecorded alteration. The full diff delivered here compares the corrected complete source with exactly the supplied ours/paper.tex.

The source contains six custom lettered main theorems, three numbered lemmas and one numbered remark. The inventory includes the custom maintheorem environment; it is not silently missed by a standard LaTeX theorem parser. All ten original proof environments and the argument within Remark p were checked. The added D(v) has a complete additional proof.

## 2. Definitions, A, B and the lower-central remark

The complete proofs, including every subclaim of A/B, are written in math/AUDIT.md §§2–10. This includes the coface/linking calculation, finite-generation argument, degree-two profinite calculation, mixed-prime3-primary minimum argument, explicit finite group construction, fake shadow, exact dessin orbits, characteristic recovery of factors, elliptic divisor/tripling calculation, residual-p separation, compactness and Artin graded injectivity. These are full targeted proof checks, not summaries standing in for an unchecked proof.

The revised B proof uses f=w^19: it belongs to the commutator subgroup and A^19, and equals w modulo N. The normal19-subgroup and largest normal3-subgroup recover the two fibre factors. Every arbitrary shadow preserves the three degree-nine classes and six degree-nineteen classes, giving the upper bound18; the explicit action reaches all18. These exact insertions received a separate check before assembly. The mixed-prime repair in A(iv) uses the unique3-primary components in the finite nilpotent quotient; conjugation fixes x3 and inverts w3, so x3^3 in the commutator would force x3^6=1, contradicting its order at least9.

The refined Remark p uses the actual Gruenberg residual-p theorem to preserve the entire finite central top layer in all sufficiently deep power quotients. The nested lift sets then give a multiplier-one pro-p limit whose leading integral term would lift the specified modular solution, contradicting its definition. The separate check verifies both the top-layer argument and the rational BCH passage; the theorem is not inferred solely from finite computations.

## 3. C and D

The complete step-by-step proof is in root_checks/C_D_PROOF_AUDIT.md. It checks the tangential dihedral path, Kummer coordinate, binomial field degrees and inverse limit; the exact metabelian specialization equations and Laurent lifts; the cyclotomic Kummer kernel; the odd-part circular-unit index and radical saturation; the full-GT distribution, integral distribution rank and2-primary torsion; and the coprime homology/central-quotient peripheral lift. Every imported theorem is used at an opened exact locator with its hypotheses recorded.

For the new D(v), let Gamma=E′/±1, Delta=image(D+), G=Gamma/Delta. Multiplication by n identifies G[n] with(Delta∩nGamma)/nDelta, because Gamma is torsion-free. Odd-radical saturation makes the arithmetic kernel have size n^r/|G[n]|. At prime conductor, the full kernel has size n^r and the arithmetic multiplier map is onto, so the exact arithmetic index is |G[n]|. Miller's table has odd class-number factors11 at191,3 at229, and1 otherwise through241; its Hilbert-class-field RH hypothesis is supplied by the adopted totally-real theorem. Thus the exact indices are gcd(n,11),gcd(n,3),1. The proof and exact upstream standing are included in the corrected paper and were separately checked before insertion.

For each quadratic example, the ordinary Hilbert class field is disjoint from the totally ramified cyclotomic-real extension. Its base change remains unramified and has the same degree, which proves divisibility of class numbers. The claimed values are supported by two exact computational approaches and separate code replays. The conductor163 cubic is separately certified; it is not a reconstructed historical detector.

## 4. E and F

The complete proof is in recursion/AUDIT.md §§1–2. At q=1 the original E has a trivial shadow group and a quadratic asserted field, so the boundary is refuted. Requiring q>1 resolves it. The matrix proof works over the full ring Z/q: nonscalarity modulo every prime makes the off-diagonal entries and diagonal difference generate the unit ideal. Perfectness identifies the full braid quotient with S3×SL2, completing the surjectivity step. The arithmetic Kummer field attains the exact finite upper bound.

For F, the trace triple has discriminant t²−3; its vanishing would force the product order at most6. The opened primary trace theorem and subgroup classification therefore yield the asserted surjections. For a prime field the automorphism group is PGL2, so the trace-square orbit count equals the count of marked kernels. The weakened-generation construction has four distinct simple quotient kernels, giving surjectivity onto the full fourfold product while the abelian lower-strand quotients obstruct surjectivity. Both general arguments and the explicit p13/p41 examples are checked.

## 5. Sources, novelty and unavailable historical fixtures

source_audit/SOURCES.tsv records all original bibliography items, added operative sources and relevant catalogue inputs, with actual addresses, hashes and pages. Unavailable original Sinnott and Macbeath text is not claimed as read. Precise opened research-paper formulations carry the operative imports, with original credit retained. The classical embeddings and source versions are pinned; IK explicitly assumes an odd prime, and the NS/RelIV distinction retains the extra-relation hypothesis until the exact v2 theorem removes it. No exact earlier source for the gentle denominator24 normalization was located, so the unqualified historical sentence is removed and the short direct specialization retained without a novelty claim.

The computations and limitations are fully documented in computations/COMPUTATION_AUDIT.md and computations/CODE_CHECK_BY_MATH.md. Missing historical fixture lists are not fabricated. The posting uses explicit new families; the old reported totals and detectors remain in the audit as unreplayed historical reports. This applies the existing consistent decision D009. All new code, fixed outputs, separate replay receipts, dependencies and a portable runner are delivered in the companion.

## 6. Check discipline

All reviewers saw supplied proofs, so proof events are targeted checks rather than blind independent re-proofs. Changed proofs and exact specializations received a separate-instance check before source insertion. Programs received full code reads and independent executions; these are not mislabeled independent implementations. The final receipts bind the assembled source hash, and the build/page-inspection receipt binds the PDF. CHECK_EVENTS.tsv distinguishes all these activities using the requested canonical schema.

# Tangent paper: editorial outline, merger map, and verification gates

## Completion update — 30 November 2026

The editorial plan below is preserved as a historical record. Paper 2 is now complete in `papers/02_tangents/`, with standalone TeX and21-page PDF, all24 printed statements mapped, all primary-source gates closed at their recorded scope, and separate successful statement-first reconstructions of TheoremsA, B andC. The former F46 independent-check gate was closed by VOL-I-B-FERMAT-036, frozen at03:48:40UTC. Whole expert and newcomer readings are ROOT054–055. All21 final pages were viewed; the final build has zero overfull boxes and no unresolved references. The final deposit, source register, verification and manifest supersede the planning statuses below. No stronger number-field finite-étale equality or fixed-base negative result is claimed.


Prepared 30 November 2026 by GPT-6 Astra (OpenAI), ChatGPT Pro mode; separate internal effort value not exposed. This is an editorial and verification plan, **not a manuscript**. The integrator has reserved manuscript production until paper 1 is complete.

## Proposed scope

Working title: **Rational tangents from arithmetic correspondences**.

The paper should center on the distinction between ordinary rational tangent vectors and their completed Kummer packet. Its principal positive result is recognition on the arithmetic tripod by two open homomorphisms. Its second result calculates exactly what happens when both homomorphisms are required to be injective. The marked and unmarked relative examples explain precisely which additional group data determine geometric global frames. The local arithmetic calculations give explicit alternative tests and their limits.

One coherent paper can accommodate this material in roughly 28–36 pages with complete proofs: core recognition and finite étale restriction first, relative diagrams next, and local arithmetic in a final section or appendix. Do not make separate papers for the routine Kummer sequence, the cocycle-translation observation, or an individual explicit rational function. Their role is to support the recognition results.

The paper must distinguish its ordinary tangent subset from the whole cusp packet. It must also distinguish the full arithmetic curve group from an isolated normalizer extension and from a relative diagram whose base group is allowed to move. An automorphism-only Grothendieck–Teichmüller formula is a different question and is not resolved by the two-map criterion.

## Exact main results to retain

### A. Two open homomorphisms recognize every rational tangent

Let K be a number field, U=P¹_K minus {0,1,∞}, E=π₁(U), and Δ=ker(E→G_K). Fix an actual inertia subgroup I₀ above zero and a section s:G_K→N_E(I₀). Then s is induced by a nonzero K-rational tangent vector at zero if and only if there exist an open subgroup H⊂E surjecting onto G_K, a cusp inertia J of H, a section σ:G_K→N_H(J), and continuous open homomorphisms p,q:H→E over G_K such that

\[
p|_J:J\xrightarrow{\sim}I_0,\qquad q(j)=p(j)^2,
\qquad [p\sigma]=[q\sigma]=[s]
\]

modulo Δ-conjugacy. The cusp inertia subgroups of H are the intersections with geometric conjugates of the ambient peripheral subgroups. Their intrinsic characterization is a known input, with the exact Stix version matched below.

Retain the two useful additions: the test after some finite extension is equivalent to the test over K, and for every prescribed t∈K× one can choose H,J,p,q for which the common-image equation has exactly the image s_t. These additions have short proofs in the same argument; they are not extra main papers.

Source: `E:LM6_POINTS_AS_SECTIONS:st:F.45`. Complete source proof checked. Independent statement-first same-model reproof succeeded; its explicitly carried inputs are open Hom, marked Belyi, packet injectivity, and Kummer functoriality. The independent record did not claim to re-prove those literature results.

### B. The finite étale restriction over Q selects exactly ±16

In A over Q, require p and q to be injective. The selected section classes are exactly s₁₆ and s₋₁₆. Over a general number field K, every selected parameter belongs to 16μ(K). The inclusion in 16μ(K) remains true if the two inertia indices are any unequal positive integers d,e. Over Q the union of all these unequal-index tests still selects precisely the same two classes.

Do not strengthen the number-field inclusion to equality without another argument. Do not omit d≠e. Do not replace the given local parameter at zero without transforming the number 16 accordingly: the normalization is the standard coordinate z on P¹ minus {0,1,∞}.

Injectivity of the two group homomorphisms is equivalent here to the reconstructed maps of curves being finite étale. The proof must include this equivalence; it is not part of the definition of an open homomorphism.

Source: `E:LM6_POINTS_AS_SECTIONS:st:F.46`. Complete source proof checked. Explicit rational maps were independently recomputed. **Independent statement-first reproof of the full theorem is still pending.** The Fermat auditor has been asked to preserve proof blindness and take it after paper 1 handover, subject to the integrator's scheduling.

### C. Global normal vectors are not invariant under the unmarked relative diagram

Take S=G_m/Q and the constant tripod U=S×(P¹ minus {0,1,∞}), with cusp zero, actual inertia I, its actual normalizer N, a constant normal basis b₀, and the rational base section t=1. The diagram

\[
I\subset N\subset\pi_1(U)\longrightarrow\pi_1(S)\longrightarrow G_{\mathbf Q}
\]

with the constant tangent splitting and base section admits an automorphism fixing I and G_Q pointwise but sending the class of the global vector t b₀ to a class represented by no global nowhere-zero normal vector. The automorphism may act on π₁(S). This permission is indispensable.

Source: `E:K17:prop:archive-unmarked-curve`, with `E:K17:cor:archive-no-unmarking`. Complete source proof checked and independent statement-first same-model reproof succeeded. The latter preserves the **actual** normalizer because it fixes I pointwise; no replacement of that normalizer by a guessed direct factor is needed.

### D. The fully marked generic diagram determines the geometric subset

Keep the relative smooth curve hypotheses and the injective geometric homotopy sequence specified in K17. Let S be normal and integral, with K=K(S) finitely generated over Q. A splitting of the normal-line extension comes from a global nowhere-zero normal vector if and only if its pullback to G_K comes from a K-rational nonzero vector; the global vector is unique. No finite-generation hypothesis on Pic(S) is needed for this equivalence.

If the input further retains π₁(U)→π₁(S)←G_K→G_k, where k is an identified number field, K/k is regular and finitely generated, and the final map is the actual restriction, the geometric tangent subset is functorially determined within the stated class of realizable diagrams. This follows from established field and curve Hom reconstruction together with the generic-to-global lemma. It is neither recognition of arbitrary profinite groups as realizable diagrams nor an effective finite-quotient decision algorithm.

Sources: `E:K17:thm:archive-generic` and `E:K17:prop:archive-marked-recognition`. Source proofs checked; the deep Hom inputs remain credited literature. Present D as a comparison proposition/corollary after C, with full proof and exact inherited hypotheses, rather than suggesting a new general field reconstruction theorem.

## Suggested section order and proof obligations

1. **Introduction and exact data.** State A–C, explain D, and give a short paraphrase of the cote149 question. The original transcript's scan85, manuscript page42, distinguishes geometric splittings from completed ones. Its ambiguous edited notation must not be reproduced as a settled formula. No manuscript quotation is needed.
2. **Cusp packets and rational tangent coordinates.** Fix the normal-vector convention once. For a parameter z and tangent v with z(v)=a, the tangent coordinate is +κ(a); a conormal frame az produces the inverse sign. State packet injectivity and the normalizer identity with precise known citations. Prove the local map formula κ(a)+dβ. Include the elementary torsion statement for the power completion of K×.
3. **Two-map recognition.** Give the whole proof of A: realization of the maps, local coefficient comparison, construction on a suitable open P¹, the marked Belyi embedding into an actual finite étale cover, uniqueness for a chosen t, and finite-extension descent. The source section σ is quantified over its whole cusp packet; it is never assumed geometric at the start.
4. **Finite étale correspondences.** Prove B. Include the Euler-characteristic argument, uniformization, the complete elementary commensurator calculation, the local coefficient identity, and the torsion argument without division by e−d in the power completion. Give the explicit witnesses for ±16 and the unrestricted witness for2.
5. **Relative normal lines and the role of the generic marking.** Establish the relative normalizer identification under the explicit left-injectivity hypothesis. Use C as the main negative result, then prove the generic-to-global lemma and D. The normal-line Chern class, the splitting obstruction, and geometric recognition must remain separate statements.
6. **Local arithmetic of the geometric subset.** Prove the number-field unit defect and the rational completed-idele gluing formula. Integrate the two failed stronger claims as counterexamples immediately after their corrected formulas. This section can become an appendix if the core paper grows; its precise conclusions remain in the paper.

Every proof needed for these new conclusions should be in the manuscript. A source-run identifier, an inherited check flag, or a pointer to this audit is not a proof substitute.

## Source-item merger map

| Canonical source item | Proposed destination and treatment |
|---|---|
| LM6 `st:F.45` | Main Theorem A, including unique prescribed image and extension descent. |
| LM6 `st:F.46` | Main Theorem B and explicit strictness of the finite étale restriction. |
| LM6 `st:F.17` | Packet and normal-line supporting propositions; separate field and base-scheme hypotheses. |
| LM6 `st:F.18` | Short isolated-extension counterexample, merged with K17 bare-extension. |
| LM6 `st:F.19` | Exact local arithmetic proposition: L_K=K×·widehat(O_K×), quotient widehat(O_K×)/O_K×. |
| LM6 `st:F.20` | Counterexample to a single fixed unit exhausting the defect, plus the stated idele-component observation. |
| LM6 `st:F.21` | Rational gluing proposition with real sign and restricted valuation condition. |
| LM6 `st:F.22` | Explicit infinite-support counterexample; merge immediately after F.21. |
| K17 `F149-KUM` | Known Kummer/continuous-cohomology background, with inverse-limit hypotheses stated. |
| K17 `F149-SPLIT`, `F149-FULLINJ`, `F149-UNIT`, `F149-TORSOR` | Consolidate with F.17; retain distinctions between units, their completion, and splitting classes. |
| K17 `F149-CHERN-LOCAL` | One normal-line Chern-class lemma; state conormal sign as a convention. |
| K17 `thm:archive-relative` | Relative comparison proposition used by C–D; retain full homotopy injection. |
| K17 `thm:archive-generic` | Generic-to-global supporting theorem with full proof. |
| K17 `prop:archive-marked-recognition` | Comparison D; credit established field/curve reconstruction. |
| K17 `prop:archive-bare-extension` | Merge into F.18, not a second independent theorem. |
| K17 `prop:archive-unmarked-curve` | Main negative Theorem C. |
| K17 `cor:archive-no-unmarking` | Immediate scope corollary of C. |
| LM6 `st:A.14` | Known peripheral recognition, credited to Nakamura/Stix. |
| LM6 `st:F.23` | Only the local specialization formula needed here; distinguish any broader valuation theorem from this use. |

The canonical LM6 prefix is `E:LM6_POINTS_AS_SECTIONS:`; the K17 prefix is `E:K17:`. The full K17 and LM6 blocks are not duplicate main results merely because they discuss the same historical scan.

## Primary-source gates and exact current status

| Input | Exact source and locus | Current status / remaining action |
|---|---|---|
| Open Hom for curves; full profinite version | Mochizuki (1999), *The local pro-p anabelian geometry of curves*, Theorem A p.3; Theorem16.5 and following profinite remark p.86 | Original author PDF opened and matched. Full profinite and geometric-inner conventions verified. Deep proof remains carried background. |
| Marked function-field reconstruction | Same, Theorem B p.4 and Theorem17.1 p.87 | Statement and surrounding full profinite argument opened and matched. Regularity over the identified base field must remain explicit. |
| Cusp packet and normalizers | Stix (2012 author version dated24Feb), Proposition11 p.7; Proposition16, Theorem17 and Remark18 p.8 | Opened and matched. Number-field hypotheses checked. Use this version's numbering consistently. |
| Intrinsic peripheral recognition | Same, Theorem30 and Corollary31 pp.11–12; Corollary32 p.12 | Full short argument read. The LM6 citation to Theorem20 belongs to an earlier version and must be updated. |
| Marked Belyi map | Scherr & Zieve (2014), *Separated Belyi maps*, Theorem1.1; arXiv:1310.2555 source | Source theorem and construction opened. A finite Galois-stable set of geometric points is permitted; no rationality assumption on the roots of z²=t is needed. |
| Modular-lambda normalization | Calegari, Dimitrov, & Tang, *The unbounded denominators conjecture*, §1 equation(1.0.2), author PDF p.2 | Opened and matched. Fix q=e^(πiτ), λ=16q+… . Journal pagination cited in the source differs; use theorem/equation plus an identified version. |
| Relative tangent specialization | Deligne (1989), *Le groupe fondamental de la droite projective moins trois points*, §15.19 p.239 and §15.26 p.242 | Original IAS-hosted PDF opened and matched. Covers are tame; the construction is relative. |
| Relative right exactness | SGA1, ExposéXIII Proposition4.1 and second example4.4 | Complete argument and example read in the attached English reader. Original reedition page matching should be finalized in bibliography assembly; do not promote right exactness to left injection. |
| Normal-crossing tame local covers | SGA1, ExposéXIII §§5.2–5.6 | Source located. Exact final formulation and original-page match remain to be recorded if the paper uses this generality. |
| Product group for C | Riemann existence plus topological π₁ product, or SGA1 Künneth in characteristic0 | The independent negative proof carries this standard input. Final source locator remains to be matched; only the actual product used in C is needed. |
| Normal extension across codimension one | EGAIV₂ Theorem5.10.5, or Stacks `algebra.tex`, `lemma-normal-domain-intersection-localizations-height-1` | Stacks label located. Read and attach the final exact tag/source locus before claiming a fresh external check. |
| Continuous Kummer limits | Finite Kummer sequence and the continuous-cohomology lim¹ exact sequence | Source proofs in K17 checked. Cite a matched Jannsen/Stacks source if this general background is retained; bounded Picard torsion removes the relevant lim¹ term. |
| Finite generation of Pic(S) in F.17 | Smooth proper compactification; Mordell–Weil and Néron–Severi; quotient by boundary divisors | Mathematical deduction checked. Exact primary locators remain for manuscript assembly. Alternatively state the relative splitting equivalence under explicit finitely generated Picard hypothesis. |

Primary URLs already opened:

- Mochizuki: https://www.kurims.kyoto-u.ac.jp/~motizuki/The%20Local%20Pro-p%20Anabelian%20Geometry%20of%20Curves.pdf
- Stix: https://www.math.uni-frankfurt.de/~stix/research/preprints/STIXcuspsec20120802homepage.pdf
- Scherr–Zieve: https://arxiv.org/abs/1310.2555
- Lambda normalization: https://www.math.toronto.edu/dimitrov/UDC.pdf
- Deligne: https://publications.ias.edu/sites/default/files/61_LeGroupeFondamentalDroite.pdf

## Remaining publication gates

The whole source proofs of the selected statements have been read, and the two existing independent reproof records must accompany the eventual manuscript. The finite étale theorem still needs a successful independent proof attempt before main-theorem certification. Its explicit witnesses alone do not certify the uniformization argument. Final source-version matching is needed for the rows identified above; it should be completed during manuscript assembly.

The independent calculation files are `code/VOL_I_B_SECTIONS_verify_tangent_witnesses.py` and its JSON output. They verify the explicit rational functions, boundary fibres, ramification, and local coefficients for2 and±16. They prove no general Hom, Künneth, or uniformization theorem.

A targeted literature search has found the named background but has not established exclusive priority for every recognition formulation. The paper should credit the precise historical question, the known inputs, and the new combination without an unsupported absolute first-priority claim.

No finished paper, typesetting, or PDF QA has been started by this worker. Those steps remain sequenced by the integrator after the current paper is complete.

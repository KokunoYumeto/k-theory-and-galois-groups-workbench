# Final mathematical integration addendum: solvable surface groups

**Latest accepted source:** `f1083df83c4a6e06eb85324444483bad0dd1390efd5dc72e7de727a46ac807ff`. Section 6 records and accepts its exact three changes from the fully read 3fdd candidate, including the displayed differential's summation brackets. The prior stages below are preserved as dated review history.

**Reviewer:** GPT-6 Astra Pro. **Effort:** inherited from the coordinating session; the exact effort setting is not exposed by the runtime. **Date:** 7 December 2026. **Run:** `/root/recover_archive`, manuscript-nonauthor referee. No mathematical manuscript edits were made by this worker.

**Candidate read in full:** `posting_ready/AUDIT_GEOMETRY_PAPERS_20261206_07.tex`, SHA-256 `3fdd1590612048deeca94de70bcf38746ffa4551ab9ae454faf7b5c38b534150`. This candidate has **22 numbered statements**. The abstract has **185 whitespace-delimited words**, within the required 150–200 range. All text, including the new statements, every proof, the revised comparisons and scope, and the bibliography, was read literally in this candidate. Its hash was rechecked after the reading.

**Prior frozen report:** `REFEREE_solvable_surface.md`, 40,909 bytes, SHA-256 `82a4cac0837a55ccf3dfea96a52f3e6b310925df48915f4a5ebf0ddd1436cc18`, applies to the earlier c54 candidate. That historical report is preserved unchanged; this addendum records its point-by-point resolution and the new mathematical work separately.

## Decision

**ACCEPT the mathematics and integrated exposition of the stated candidate.** Every original referee point is met. The new separating-curve theorem and its cover lemma pass a separate targeted proof check, including the mixed-prime exponent case, and the required finite geometric test and both executable replays have now actually passed. No unresolved mathematical or computational blocker remains at this source hash.

The final PDF compilation and visual-inspection gates belong to the coordinating team and are not represented as personally performed by this referee. A subsequent source change needs its own literal check; acceptance is not silently transferred to an unspecified later hash. This review is a full manuscript read and targeted proof check, not a statement-only re-proof. The separate worker's previously frozen statement-only proof is independent evidence and is not appropriated here.

## 1. Response to every point in the c54 report

| Referee point and place | Literal response in the reviewed candidate | Outcome |
|---|---|---|
| Universal transporter range, former Corollary 5.6 | The corollary now gives transporter = normalizer = element centralizer for every exponent, explicitly including zero. Computed values remain restricted to the proved ranges. The proof includes all three curve types and the centralizer/normalizer/transporter inclusions. | Accepted. The added normalizer equality follows from the same inclusions, including for nonregular powers. |
| Unused surface/free restriction, Lemma 2.3 | Gamma is any discrete group; normality and finite Sigma-group quotient remain. The subsequent surface/free application is stated separately. | Accepted. The finite-core proof uses exactly the retained assumptions. |
| Unused commutativity/pro-Sigma restriction on B, Lemma 3.1 | B is any profinite direct factor, with the same independent cyclic coordinate. | Accepted. Central-coordinate translation and the coefficient-fiber proof remain valid; no commutativity of B is used. |
| Exact scope of split-embedding obstruction, Proposition 6.1 | Any profinite G with finite d = dim_(F_ell) H^1(G,F_ell) is allowed, and the existence of a failed finite split problem is explicit. | Accepted. Pullback of coordinate functionals proves the F_ell^(d+1) obstruction. The surface application is preserved. |
| Unused genus-two restriction, Proposition 6.2 | The hypothesis is g at least one. | Accepted. The same nonzero crossed-homomorphism relation works on a torus, while the centralizer theorem still correctly requires g at least two. |
| Dimension-one case of residual orientation, Proposition 6.3 | The hypothesis is d at least one; degree-zero lifting is noted to be automatic, and d=1 uses Hom_cont(H,Z_p) directly. | Accepted. It does not misuse the positive-degree lifting equivalence. |
| Abstract integer-threshold credit | Yamaguchi's free theorem is explicitly integer-power; the once-punctured threshold is described as his known integer result extended to larger ranges. | Accepted. Boggi and Zalesskii's full prosolvable normalizer theorem and Boggi's earlier covering construction are also credited. |
| Mathematical paper register and operational history | Missing-historical-program details are removed from the article and remain in the audit records. The closing section states actual checks and their limits. | Accepted. The absence of the original program is not concealed in the computation record, and the article no longer confuses that limitation with its mathematical content. |

The natural automorphism-invariance remark was separately suggested after this integration read: because the closed derived subgroups are characteristic, the formulas transport to continuous automorphic images of the specified loops. The geometric formulation in the accepted hash is already correct. If the coordinator adds that immediate remark, its exact text and resulting source hash should be recorded in a subsequent short check; it is not pretended to be present in this hash.

## 2. New Theorem 1.3: separating curves

### 2.1 Exact scope checked

Let P be the pro-Sigma completion of a closed oriented genus-g surface with g at least two. Let c be an essential separating simple closed curve, with the stated basepath and orientation. Essentiality gives a cut into genera h and g-h with 1 <= h < g. The proof covers every nonempty Sigma, including a singleton prime, primes two and three, and an infinite prime set.

The theorem proves that X_c is a copy of Z_Sigma in every P_m for m at least two. At metabelian depth its centralizer, the normalizer of the power subgroup, and the normalizer of X_c equal P_2' for **every nonzero** lambda, with X_c proper in P_2'. At depth at least three, the three groups are X_c for regular lambda. The universal transporter/normalizer/centralizer identity is stated separately and holds for all lambda, including zero; it does not assert an unproved cyclicity classification for nonregular higher-depth powers.

### 2.2 Full order and exponent rigidity

The inverse limit of the previously constructed finite class-two targets has central module

\[
W=\bigwedge^2\mathbb Z_\Sigma^{2g}/\mathbb Z_\Sigma\omega,
\qquad \omega=\sum_{i=1}^{g}a_i\wedge b_i.
\]

The image of c is Omega_h = sum_(i<=h) a_i wedge b_i. The difference between the coordinate functional for one inside handle and one outside handle annihilates omega and sends Omega_h to one. This proves primitivity over the entire product ring, including at prime two. It follows directly that the power map Z_Sigma -> X_c is injective already in P_2.

If u c^lambda u^-1=c^a, the image of c is central in this target, so lambda Omega_h=a Omega_h. Applying the explicit functional gives a=lambda. This is stronger than cancellation by lambda: it works when lambda has zero components and when lambda=0. Consequently a transporter into X_c is a centralizer. Since centralizer is contained in normalizer and normalizer in that transporter, the universal identity follows. This argument also verifies the normalizer assertions in the theorem without assuming that X_(c^lambda) is open or that its support is all primes.

### 2.3 The mixed-prime metabelian argument

The word c is represented in the completed cellular module by D_h, the surface column on the first h handle pairs and zero elsewhere. Prefix commutators have zero abelian deck image, so no additional translations are missing. If u has abelian image a and centralizes c^lambda, its module equation is

\[
(a-1)\lambda D_h=fD.
\]

An outside-handle coordinate gives f(1-B_j)=0. Translation in that coordinate is injective, so f=0. Choose **one** p with lambda_p nonzero and pass to

\[
R_p=\mathbb Z_p[[A]],\qquad A=P^{\mathrm{ab}}=\mathbb Z_\Sigma^{2g}.
\]

An inside coordinate gives (a-1)lambda_p(1-B_1)=0. Multiplication by lambda_p is injective because every finite group-ring level is free over Z_p; the inverse limit is consequently Z_p-torsion-free. Multiplication by B_1-1 is injective by the already checked orbit-index argument with exponent one. Hence a-1=0 in R_p.

The critical point is that R_p retains the **full mixed-prime group A**, not only its p-primary quotient. Distinct elements of A have distinct images in some finite quotient of A, and distinct group elements there are distinct Z_p-basis vectors. The map A -> R_p^x is therefore faithful even when the finite quotient has prime-to-p torsion. Thus a=1 in all of A. This specifically handles an exponent whose only nonzero component is lambda_p; no inference from a single primary projection of a was substituted for the full group-ring argument.

The centralizing element lies in P_2', which conversely centralizes c because P_2' is abelian. To prove strictness, an alleged identity a_1 c a_1^-1=c^beta gives (A_1-beta)D_h=fD. The outside coordinate again gives f=0; an inside coordinate gives A_1=beta. Augmentation forces beta=1, contradicting the nontrivial deck element A_1. This is a complete proof that X_c is properly contained in P_2'.

### 2.4 Lemma 4.4 and the higher-depth descent

For the full quotient A/qA, the images of the two cut-piece groups are complementary factors A_h and A_(g-h). Components over the left side are cosets indexed by A_(g-h); components over the right side are indexed by A_h. The boundary monodromy is trivial. Every lift is therefore degree one and is indexed by a pair (s,t), glued between the left component t and right component s. There is exactly one such edge per pair. This proves the claimed complete bipartite graph K_(q^(2h),q^(2(g-h))).

Both vertex parts have at least four elements. Every edge lies in a four-cycle. Deleting its gluing leaves the other pieces connected, so cutting along that chosen lifted curve leaves the covering surface connected. The lifted curve is simple by the covering property and nonseparating by this connectivity argument. This is a proof for the selected full U_q covers; it does not claim the same for arbitrary abelian quotients. The adverse star test below confirms why that distinction matters.

For m at least three, the metabelian calculation first puts a lift of the centralizing element in P', hence in every U_q. The containment P^[m] subset U_q^[m-1] makes the commutation relation visible in the covering group's quotient at depth m-1. The lifted c is nonseparating, the covering genus is 1+q^(2g)(g-1), and the already established nonseparating theorem applies. Thus u belongs to X_c U_q^[m-1] for every q. Compact intersection gives X_c P^[m], proving the desired cyclic centralizer. The same exponent rigidity supplies the normalizer. All index shifts and dependencies are valid; the new proof does not feed back into the earlier nonseparating theorem.

## 3. New source checks and the precise external count correction

The new source comparisons were read independently rather than accepted from the citation worker's report.

* **Boggi (2014), [arXiv:1111.2372v4](https://arxiv.org/abs/1111.2372v4), Lemma 3.10, PDF page 14.** The covering construction is prior work and is correctly credited in the title/abstract/body. The local primary PDF is 418,695 bytes, SHA-256 `3d14b219861dc2b985bab1854468832d1790b36365081b997d2f431f8c6defc6`. Its intermediate assertion of at least two edges per adjacent pair is false for the single separating curve in a full genus-two mod-2 cover: the graph is K(4,4), with one edge per pair. This counterexample does not refute the nonseparating conclusion. The current proof establishes the needed conclusion directly through four-cycles; a separate computation record retains the incorrect-count control. This review does not certify every multicurve case of the external lemma.

* **Boggi and Zalesskii (2019), [arXiv:1408.5419v2](https://arxiv.org/abs/1408.5419v2), Definition 1.1, proof of Theorem 1.5 on PDF page 10, and Proposition 3.6.** The local primary PDF is 336,991 bytes, SHA-256 `bf233af7d4396cca46fe7a3c2667b905e81c6a073c3291ed56ac61896a190b8a`. Their use of Boggi's cover construction is explicit. The class in Definition 1.1 is extension-closed; Proposition 3.6 supplies the full pro-S normalizers for every nonzero profinite exponent, including the prosolvable case. A fixed bound on derived length is not extension-closed. Thus the current attribution is correct and their theorem does not subsume the fixed-depth threshold proved here.

* **Collas, Philip, and Yamaguchi (2026), [arXiv:2605.02577v1](https://arxiv.org/html/2605.02577v1), Propositions 2.21 and 2.23.** The new context paragraph correctly distinguishes full-group slimness and finite-derived centre-freeness. The primary text explicitly gives m(Delta)=0 in the torsion-free case, making the closed-surface threshold m>=2 correct. This exact specialization was reopened and checked, including the proof's use of the fixed-module input.

* **Yamaguchi (2026a), arXiv:2601.07112v4, introduction and Section 1.** The new sentence saying that the current finite-rank proof repairs an earlier gap is supported by the primary text. Its introduction identifies the error in the earlier Proposition 1.1.1 and supplies the corrected Proposition 1.3 before the free centralizer/slimness theorem. The candidate cites the repaired current proof, rather than silently relying on the defective dependency.

In addition to the 27 queries preserved with the frozen c54 report, four new statement-based searches were run for the separating extension, all using the stronger search engine with a 3,650-day recency parameter:

1. `"separating" "centralizer" "metabelian" "surface"`
2. `"separating" "derived" "centralizer" "profinite"`
3. `"Boggi" "Lemma 3.10" "edges"`
4. `"solvable" "separating" "centralizers" surface`

The returned neighboring topics did not supply a prior fixed-derived separating threshold. This is a limited search result, not a theorem asserting absence of prior work. Primary local texts supplied the decisive comparisons. The arXiv 1111.2372 landing page was successfully opened; the attempted 1408.5419 landing open failed, so its local primary PDF was used. Exact query strings, retrieval references and local hashes are also retained in `record/REFEREE_SEPARATING_LITERATURE.json`. No extra author-reported or code-documented theorem was treated as kernel-verified.

## 4. Actual new computation gate

The definition-based package is `deliverables/code/solvable_surface_separating_covers`. Its checker generates the graph from images of the actual handle generators, finite subgroup cosets, boundary-word monodromy, and the containing-piece gluing relation. It does not assume the graph in order to test the graph. Every edge is tested by deletion and every nonbridge has a verified integral cycle certificate.

| Finite case | Actual graph | Edges | Bridges | Retained count control |
|---|---|---:|---:|---|
| Full g=2,h=1,q=2 | K(4,4) | 16 | 0 | All 16 adjacent pairs have exactly one edge |
| Full g=3,h=1,q=2 | K(16,4) | 64 | 0 | All 64 adjacent pairs have exactly one edge |
| Right-side-killing quotient, g=2,h=1,q=2 | K(1,4) | 4 | 4 | Arbitrary-abelian-cover nonbridge claim fails |

All 80 edges in the full covers have recorded length-four cycles with integer incidence boundary zero and coefficient one on the distinguished edge. All four bridge outcomes in the adverse star are retained. The candidate's computation paragraph accurately describes the purpose and the limits of these cases.

Both the checker and its replay driver were executed in genuinely fresh input-only directories; both gates passed with zero exit status, empty stderr, unchanged input hashes, and matching mathematical output bytes. The deterministic output SHA-256 is `ead7e635e39207e572b607a19a9e18c7270673728b5b23b51adbeb0275620aea`. Exact commands, actual temporary paths, UTC start/end times, program/input/output hashes, and all metadata checks are in `COMPUTATION_REVIEW_SEPARATING.md`, `REPLAY.json`, `DRIVER_REPLAY.json`, and `DRIVER_GENERATED_REPLAY.json`. No failed mathematical execution was discarded. Variable timestamp/path metadata are not falsely described as byte-identical across runs.

The earlier six-family program, input, driver, and mathematical-output hashes were rechecked and remain unchanged. The new suite is separate. Neither suite is used to infer arbitrary prime-set behavior, p-adic cancellation in the completed group ring, compact exactness, or every derived depth. Those are accepted from the proofs above and in the frozen whole-paper report.

## 5. Whole-paper consistency and final scope

The newly inserted Theorem 1.3 and Lemma 4.4 bring the formal count from twenty to twenty-two. The other twenty statements were reread in the integrated source; the broader hypotheses and the new dependencies do not invalidate any earlier proof. The all-prime method never divides by two. The theorem on nonseparating metabelian exponent sharpness is now explicitly so named, preventing an accidental reading as a claim about separating curves. The proof outline restricts the separating-cover step to the selected full covers. The future-questions paragraph no longer calls the now-proved separating case unresolved.

The new findings fit the main line: the nonseparating theorem proves slimness, while the separating result completes the classification of regular-power centralizers for essential simple closed curves and identifies the additional metabelian threshold. Prior full-completion results and prior geometric constructions retain their credit. The article does not claim a full classification of nonregular higher-depth centralizers. The residual-orientation correction and counterexample remain correct with the extended dimension scope. The numerical limitations are explicit.

The title states the slimness finding and credits the essential methods. The abstract states the curve-type distinction and prior integer/full-completion results, preserves the required production/effort/no-human statement, and remains within the requested word range. The operational history moved to the records remains available there. No proof essential to the mathematical claims has been moved out of the article.

**All points of the whole-paper referee report are resolved at source hash 3fdd1590612048deeca94de70bcf38746ffa4551ab9ae454faf7b5c38b534150. Mathematical and computation acceptance is complete for that candidate.** Production acceptance is to be combined with the coordinator's actual final build and visual records; this addendum does not invent or replace them.

## 6. Final-source supplement: exact three-change check

**Date:** 7 December 2026. **Model/effort/run:** GPT-6 Astra Pro; inherited effort setting not exposed by the runtime; `/root/recover_archive`, manuscript-nonauthor referee.

The final source SHA-256 is `f1083df83c4a6e06eb85324444483bad0dd1390efd5dc72e7de727a46ac807ff`. I read each changed passage and verified the completeness of the change inventory computationally: reversing exactly the following three replacements in memory reproduces the earlier source SHA-256 `3fdd1590612048deeca94de70bcf38746ffa4551ab9ae454faf7b5c38b534150`. No source file was altered by that verification.

| Change | Targeted check | Outcome |
|---|---|---|
| Automorphic-image paragraph after Theorem 1.3 | A continuous automorphism preserves every closed derived subgroup, induces an automorphism of each quotient, commutes with the continuous power maps, and carries centralizers, normalizers and transporters to their counterparts. This is precisely the corresponding algebraically simple scope in the cited terminology. | Accepted; no further hypothesis or new independent result is needed. |
| Explicit brackets in the displayed d_1 formula in Proposition 3.2 | The final expression is `sum_i ((A_i-1)v_ai + (B_i-1)v_bi)`, with both handle terms under the sum. This agrees with the literal cellular boundary, every subsequent proof, and the delivered checker, whose edge-boundary loop runs over all 2g generators. | Accepted. This corrects an ambiguity in the prior typeset summation scope. No computation changed, so no rerun is required. |
| Small-font group around the table of contents and a following clear-page command | The change is confined to document layout; all mathematical text is unchanged. | Accepted at source level. Its rendered pagination remains subject to the coordinator's new build and actual visual inspection. |

The differential correction was found during the separate newcomer/visual review. The previous full mathematical reviews interpreted the intended sum over both handle terms; their acceptance of the earlier displayed notation is therefore **qualified by this literal correction**. The final formula is the unambiguous one accepted for posting. This supplement does not conceal that the original and intermediate displays lacked those grouping brackets.

The exact reverse-hash check establishes that no additional theorem, proof, hypothesis, attribution, or computation claim changed in this last step. The formal-statement count remains twenty-two and the abstract remains 185 whitespace-delimited words. The previously completed source-level mathematical and computational checks therefore carry to this final hash with the three accepted changes above.

**Final referee outcome: mathematical and computational acceptance of source f1083df83c4a6e06eb85324444483bad0dd1390efd5dc72e7de727a46ac807ff.** The final PDF build and visual evidence are to be supplied by the coordinating team. No other mathematical change or review of a later paper is included in this acceptance.

# Paper 07: newcomer manuscript readability review

## Result and reviewed source

**Result:** Accepted for exposition, notation, and stated scope at the final source hash below. Four wording clarifications and a subsequent summation-scope correction were reported; the coordinator applied them, and their literal text was checked. The final automorphic-image scope sentence was also checked. No unresolved readability issue or proof-blocking issue remains from this review.

**Checker:** GPT-6 Astra Pro; inherited effort setting not exposed.

**Date:** 2026-12-07 UTC.

**Final source:**

posting_ready/AUDIT_GEOMETRY_PAPERS_20261206_07.tex

**Final SHA-256:**

f1083df83c4a6e06eb85324444483bad0dd1390efd5dc72e7de727a46ac807ff

**Final source size:** 64,196 bytes; 1,095 lines.

This is a post-freeze newcomer reading of the manuscript. It is separate from the statement-only independent proofs and from the final mathematical referee's integration review. I did not edit the manuscript.

## Actual coverage and chronology

At 00:35:11 UTC I began access to the integration candidate with SHA-256:

d6c41adfe410a2f06af21053eeb2f9847ea81ef5639b75ee4bc6c0d33098423a

That candidate had 63,232 bytes and 1,078 lines. I read its complete source, including the preamble, title and disclosure footnote, abstract, all statements and proofs, discussion sections, provenance, and entire bibliography. The source was displayed in four complete consecutive ranges: lines 1–240, 241–500, 501–780, and 781–1078. There was no omitted interval. Its SHA-256 was checked again at 00:38:12 UTC and was unchanged.

I then reported the four clarifications listed below. The coordinator supplied the revised source, stated that no mathematical statement had changed, and identified additional earlier covering attribution. At 00:39:59 UTC I checked revision 3fdd1590612048deeca94de70bcf38746ffa4551ab9ae454faf7b5c38b534150, with 63,819 bytes and 1,085 lines, and directly read the changed covering-attribution passages, the four wording corrections, the revised scope paragraph, the provenance attribution, and the added Boggi bibliography entry. The existential wording in Proposition 6.1 was separately displayed and read as well.

During the subsequent visual task, the displayed differential in Proposition 3.2 revealed that the summation needed brackets around both handle terms. I reported this notation issue, together with a table-of-contents pagination issue assigned to the separate visual record. The coordinator corrected both and added a short automorphic-image scope statement. At 00:44:51 UTC I checked the final source hash above and directly read all three final changes: the local small-font table of contents and following page break; the bracketed differential; and the automorphism paragraph.

Thus final coverage consists of a complete reading of the predecessor followed by direct verification of the disclosed editorial changes. A second complete reading of all 1,095 final-source lines is not claimed.

No PDF visual acceptance is claimed in this record. The every-page visual gate is a separate task and record; its discovery of the summation notation issue is documented here because that issue concerns the source formula. No compilation, mathematical code replay, or proof-assistant verification was performed as part of this readability check.

## Findings and closure

| Item | Original concern | Final wording checked | Status |
|---|---|---|---|
| R1: selected cover family | The transition before the separating proof said the nonseparating theorem applied “in every abelian cover.” An arbitrary cover supported on only one side can retain separating lifts. | The text now says “in each of these abelian covers,” referring to the congruence covers in Lemma 4.4. | Closed |
| R2: exponent scope | The final questions paragraph called regularity the exact condition for “the closed metabelian theorem,” which could be read as including separating curves. | It now says “The nonseparating metabelian theorem,” and separately records the all-nonzero-exponent statements for separating curves and one puncture. | Closed |
| R3: existential embedding problem | Proposition 6.1's indefinite phrasing could be mistaken for an assertion about every finite split problem. | “Then there exists a finite split embedding problem … that has no proper solution.” | Closed |
| R4: integral class-two target | The separating proof referred to “the class-two target,” although the earlier construction explicitly introduced finite targets indexed by the modulus. | “In the inverse limit of the class-two targets …” | Closed |
| R5: scope of the cellular sum | The differential was displayed as a sum of the \(a_i\)-term followed by an unbracketed \(b_i\)-term, leaving the latter's index scope ambiguous. | \(d_1(v)=\sum_i\bigl((A_i-1)v_{a_i}+(B_i-1)v_{b_i}\bigr)\). | Closed |

R1 and R2 concerned the scope a reader might infer from prose. Their displayed proofs and theorem statements already used the correct hypotheses. R3 and R4 clarify quantification and the passage to the integral target. R5 is recorded as a correction to mathematical notation, not as a claim that the earlier display was already unambiguous.

The final automorphism paragraph is valid with its stated scope: a continuous automorphism of the original pro-\(\Sigma\) group preserves its closed derived series, induces automorphisms of its derived quotients, commutes with continuous powers, and transports generated subgroups, centralizers, and normalizers. Thus the already proved formulas hold for the corresponding automorphic images. This is a post-exposure verification of the added sentence, not a retroactive extension of the protected statement packet.

## Reading assessment by part

### Title, abstract, and main statements

The title identifies slimness as the principal closed-surface result and gives source credit. The abstract distinguishes nonseparating and separating curves, the metabelian exceptions, the higher-depth regular-exponent conclusions, and the comparison with orientation criteria.

The notation section introduces the closed derived series, the pro-\(\Sigma\) coefficient ring, the power map, regular exponents, centralizers, normalizers, and slimness before the main results. The example of a regular exponent not equal to an integer times a unit explains why the profinite-exponent extension has content for infinite \(\Sigma\).

Theorems 1.1–1.3 keep the ranges distinct:

* Nonseparating closed curves: regular exponents and depth at least two.
* One puncture: every nonzero exponent at depth two; regular exponents from depth three.
* Separating closed curves: the same depth/exponent split as one puncture, with full procyclic order stated separately.

The inverse-peripheral convention in Theorem 1.2 agrees with the displayed surface presentation. The choice of basepath and orientation is explicit for the closed-curve statements.

### Prior work and proof overview

The literature discussion distinguishes full prosolvable completions from a quotient of fixed derived length. It also distinguishes previously known integer-power peripheral results from the larger exponent ranges proved here.

The overview explains the two tasks in a centralizer computation: constrain the abelian image and then remove the derived-subgroup remainder. The subsequent proofs follow that organization. The separate discussion of the exceptional single-boundary homology class prepares the reader for the depth-two answer.

The final source additionally credits Boggi's Lemma 3.10, its later use by Boggi–Zalesskii, and the explicit dual-graph specialization. I checked the placement and bibliographic linkage of these new citations. Their historical source validation remains a source-checking task; I do not claim a new direct read of Boggi's 2014 paper in this readability review.

### Compactness and the completed surface module

The compact-intersection and compact-homology arguments explain their finite-intersection reasoning rather than merely invoking exactness. The topology lemma states the finite-\(\Sigma\) quotient hypothesis needed for the covering group to carry its full pro-\(\Sigma\) topology.

The completed module is derived from finite covering complexes. The proof states how the surface column is computed, why its image is already closed, and how the deck action agrees with conjugation. This makes the integral nature of the module calculation accessible without silently assuming a group ring is a domain.

The regular-translation argument identifies the increasing \(p\)-divisibility of projected orbit sums. It explicitly warns that finite-level invariant vectors need not vanish. This distinction prevents a common misreading of the limiting argument.

### Nonseparating and separating proofs

The class-two construction avoids division by two, and the second-handle coefficient identifies the exact use of \(g\ge2\). The induction then identifies the lifted geometric curve and checks both its degree and nonseparating property before applying the induction hypothesis.

For separating curves, the dual-graph proof gives the actual vertex and edge indexing. The non-bridge criterion is explained in terms of cutting the covering surface, so the topological conclusion does not depend on an unexplained diagram.

The separating module argument visibly uses a handle on the opposite side to eliminate the surface relation. Its mixed-prime step explicitly retains the whole abelian group inside \(\mathbf Z_p[[A]]\); this is essential to understanding why one nonzero primary component suffices at depth two.

The final wording now restricts the cover claim to the selected congruence covers. The higher-depth descent and the full procyclic-order argument are easy to locate separately.

### Peripheral results and transporters

The section labels the imported free-basis integer theorem and separately proves its regular-exponent extension. The at-least-two-punctures argument explains why each peripheral element belongs to a free basis and treats the two-puncture nonconjugacy case separately.

The boundary-cover lemma states the full diagonal relation and the bound of at least four boundary components. The proof of the one-puncture theorem then handles a nonregular scalar by comparing sparse coordinates, rather than cancelling it.

The finite matrix example is clearly presented as a witness to the metabelian exception. The transporter corollary expressly includes zero and assigns the whole ambient group in that case, while leaving the values outside the computed exponent ranges unspecified.

### Orientation comparisons and remaining questions

The split embedding statement now has an unambiguous existential quantifier. The formal Hilbert 90 condition is displayed before use. The surface-orientation proof indicates why passage to an open subgroup and a minimal valuation produce a failed lifting condition.

The general residual-orientation discussion identifies the relevant source conventions, states the corrected residual character conclusion, and gives a concrete counterexample to the unqualified equality. It also says that the pro-\(p\) specialization used earlier is unaffected.

The questions paragraph now distinguishes the exact nonseparating metabelian exponent condition from the all-nonzero separating and peripheral cases. It does not claim a classification of larger centralizers or a resolution of the remaining higher-depth nonregular cases.

### Provenance and bibliography

The source distinguishes statement-only proof attempts, source checks, computation, and whole-manuscript review. It does not claim human, different-model, or formal verification. The computation paragraph limits what finite experiments establish.

The bibliography supplies versioned preprint identifiers and proposition or lemma locators where the discussion depends on a particular version. I read every entry in the complete candidate and checked the newly added Boggi entry in the final revision. This is not a claim that every external source was independently reverified during this task.

## Preservation and limits

The earlier independent report and the separating report remain frozen under their previously communicated hashes. No finding in this post-exposure review is retroactively part of either protected proof attempt.

This review establishes that the manuscript's exposition and stated scope are coherent after the recorded corrections. It does not substitute for the separately assigned mathematical referee, nor for actual inspection of the final rendered PDF.

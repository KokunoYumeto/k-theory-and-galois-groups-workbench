# Cote 29: comparison with Michel Hua's project

Date: 2026-11-27. Reader: GPT-6 Astra (ChatGPT Pro mode), `/root/fundamental_group`; effort not separately exposed. This is a source comparison and mathematical check record, not a claim of priority.

## Sources and numbering

All nine cote-29 rows of Michel Hua's project, findings register, snapshot commit `2d76ad5` as of 26 November 2026, were read. The source is `Commutator-IO/grothendieck-project`, `src/content/findings.ts`; the attached table records these as rows 2–10 of `index_ties/HUA_FINDINGS.tsv`. Hua's page p corresponds to archive scan p+1.

The entire cote-29 section of Hua (2026), *Grothendieck Montpellier. Énoncés des lectures modernisées démontrés*, Hexagon 2611.00125v3, was read in its attached LaTeX, `part23.tex`, before the next cote begins. The public PDF was opened to verify printed numbering: Section 64, pp. 327–331; Theorem 64.1, Counterexample 64.2, Theorem 64.3 and Corollary 64.4. URL: https://hexagonmath.org/2611.00125v3 and https://hexagonmath.org/pdf/2611.00125v3. The public provenance attributes the text to Michel Hua's project with Claude Opus 5.5 and Sonnet 5.5, and distinguishes Lean checks from the archival readings. No Lean certificate was rerun in this task.

The ledger was searched by all nine exact finding ids, the printed theorem label `thm:29-critere`, root-stack/gerbe terminology, ramification-domain axioms and faithfulness, degree axioms and uniqueness, pointed torsors/Nori, formal tame fundamental groups/self-intersection, and the five covering classes. No existing Hua/Hexagon entry id for these statements was found. The new outside-source ids in this comparison identify Hua's statements; they do not identify new results of this run.

## Comparison of every finding

| Finding | Comparison with the ledger and the paper | Check scope |
|---|---|---|
| `29-ramification-domain-axioms` | The equivalence between R2 and faithfulness under the other axioms is reported as unverified in Hua's Section 64. The ledger's `D:alpha-products-image`, `D:alpha-strict-filtering`, and related reconstruction results use R2 or full faithfulness as hypotheses; they do not state this equivalence. No same-result link is justified. | Read the whole stated assertion and scope note; searched the ledger. No proof of the equivalence was certified. |
| `29-domram-morphisms-fully-faithful` | Hua reports the manuscript's Proposition 6 and its claimed full faithfulness without proof. The ledger's `D:prop5`, `D:prop5-counterexample` and `D:prop5-completion` concern a different filtered construction, not this Hom-category equivalence. They must not be linked as the same theorem. | Statement comparison only. No proof or refutation of Proposition 6 is claimed. |
| `29-degree-n-as-primitive` | The register's unqualified uniqueness claim is corrected in Hua's Counterexample 64.2 and Theorem 64.3: uniqueness away from an initial target is an additional axiom. Corollary 64.4 treats finite sets. The ledger's `D:G5-Zsets` refutes a different redundancy claim for multigaloisian axioms; it is not the same counterexample. No earlier identical result was located. | Complete proof checks of Counterexample 64.2, Theorem 64.3 and Corollary 64.4, reconstructed below. The result remains Hua's. |
| `29-formal-tame-pi1-self-intersection` | This concerns a central extension and its Chern class for a formal neighborhood, not full wild inertia of an arbitrary proper complement. Related one-curve cases in the ledger do not supply an exact match to the stated global extension theorem. The finding cites Grothendieck–Murre, while Hua's paper explicitly does not certify the full global statement. | The primary Springer book page and PDF endpoint were opened/attempted; the full required theorem was not yet readable in this session. It is not used as a proof input. No same-result or generalization link is asserted. |
| `29-fundamental-group-scheme-via-torsors` | The ledger's `C:literal-141`, `C:criterion`, `C:k-morphisms`, and especially `C:nori` concern the same pointed-torsor construction. Their exact hypotheses distinguish rational from geometric lifts. Hua's compressed finding additionally includes the abelian-variety computation, which is not the conclusion of `C:nori`, so the whole statements are not identical. Nori's 1983 proposition, p. 263, explicitly uses a rational point of the torsor over the origin. Thus the positive rational-point interpretation agrees; a geometric-lift interpretation over a nonclosed base requires the ledger's qualification. | Compared full ledger statements, not the absent `paper_C.tex` proofs. Opened the primary Göttingen page of Nori's 1983 paper and read its proposition. No new proof of Nori's general theorem or of the abelian-variety computation is claimed. |
| `29-kummer-gerbe-root-stack` | The ledger's `E:RESEARCH_SA12:D:root-stacks` gives the representable finite-étale covering category of the iterated section-root stack and its coarse realization. Hua's Section 64 root-stack paragraph gives the same object identification with reference to Cadman and explicitly leaves the covering correspondence unproved. This object-identification part is a special case of the ledger proposition; the fuller equivalence does not follow merely from the finding's word “gerbe.” | Read the entire ledger proposition and proof, and Cadman's source definitions and local quotient chart. Section 3 below records the exact distinction. |
| `29-h1-five-classes-infinite-group` | Hua reports comparisons for possibly infinite discrete groups and several covering classes as unverified. The ledger's finite-constant torsor descent statements address only restricted finite cases; they neither prove nor contradict the whole five-class assertion. | Statement comparison only. No proof certificate or full comparison theorem claimed. |
| `29-inertia-matrix-determinant` | Hua's Theorem 64.1 proves the integer-matrix criterion. The identification of that matrix with geometric tame inertia and the additional conjugacy assertion are explicitly unverified in the paper. The projective proof here uses only the standard one-branch Kummer calculation; no full-matrix theorem is needed. No same ledger theorem was located. | Complete elementary proof of Theorem 64.1 checked below. The geometric assertion is not certified by this check. |
| `29-order-not-chronology` | This is codicological context, not a mathematical theorem or a finite-generation result. It warns against using pagination as chronological evidence. | Read the finding; no independent dating, handwriting or facsimile check is claimed. |

None of these nine findings proves or refutes the proper nonprojective finite-generation assertion on scan 66. In particular, the formal-tame and root-stack comparisons concern tame covering categories and do not remove the extra wild inertia that appears on a projective modification.

## 1. Check of Hua's Theorem 64.1

Let an integer matrix N induce isomorphisms Z_l^a→Z_l^b for every prime l different from the characteristic exponent p (p may be 1). For one such l, tensoring with Q_l forces a=b. Write d=det N. Over Z_l an endomorphism of a finite free module is invertible exactly when d is a unit. Thus every prime divisor of the nonzero integer d is p. If p is prime, d=±p^j for j≥0. If p=1, no prime divides d, so d=±1. The zero-rank case has determinant 1 and also fits.

Conversely, a square matrix with determinant ±p^j has unit determinant over every Z_l with l≠p, and the adjugate formula gives the inverse there. This proves the exact matrix theorem. The same proof, reduced modulo every integer e prime to p, gives the finite-quotient variant. It does not identify N with the geometric inertia map; that is a separate input.

## 2. Check of Hua's degree results

### Counterexample 64.2

Start from the usual constant-fibre degree of maps of finite sets. Keep degree zero unchanged, and declare a map to have positive degree n when its usual constant degree is some positive k≤n. Base change preserves k. Disjoint sums add the k values and preserve the inequality. An isomorphism has degree one. The usual fibre-cardinality decomposition still gives the required degree strata. Every positive-degree map is surjective, hence has the required universal effective descent property in finite sets. A degree-zero map has empty source. Thus all the listed axioms survive, but the identity of a singleton has both degrees one and two. The unqualified uniqueness claim fails.

The case of an empty target causes no problem: the initial map has all the degree descriptions permitted by the usual convention, and the later uniqueness axiom deliberately excludes the initial target.

### Theorem 64.3

Assume the category has pullbacks, finite disjoint universal sums, complemented monomorphisms, the stated degree decompositions, and a class E containing identities, closed under composition, with universally epimorphic members. Add uniqueness of degree for a noninitial target.

For the forward implication use induction on n. Degree zero has initial source and is already the trivial zero-sheet object. For n>0 a degree-n map f:X→Y lies in E. Pull it back along itself. Its diagonal section is a complemented monomorphism, so X×_Y X decomposes into X and a complement C over X. Decompose X into degree strata for C→X. On a stratum of degree j the whole pullback has degree j+1 by additivity, and degree n by base change. Uniqueness forces every stratum except j=n−1 to be initial. Thus C→X has degree n−1. After an E-base change, induction trivializes it; composing that base change with f trivializes the original map into n copies of the new base.

For the reverse implication suppose an E-map Y'→Y makes f into n copies of Y'. Decompose Y into degree-k strata for f. On the pullback of a k-stratum, the degree is both k and n; if k≠n, uniqueness makes that pullback initial. Its map to the k-stratum is an epimorphism because it is a base change of an E-map. In an extensive category an epimorphism 0→T forces T to be initial: the two injections T→T⊔T agree after composition with 0→T, hence agree; their disjointness then makes their pullback both T and 0. Therefore only the n-stratum remains, and f has degree n.

This verifies both directions and the uniqueness conclusion. The argument requires the degree decompositions actually assumed by the source; it does not infer arbitrary infinite coproducts merely from finite extensivity.

### Corollary 64.4

Finite sets have finite limits and disjoint universal sums; every injection has a complementary image. Surjections remain surjective after pullback. The usual degree satisfies the extra uniqueness condition on every nonempty target. Theorem 64.3 therefore identifies it with trivializability after a surjection, and any other degree assignment satisfying the same conditions agrees. The at-most assignment fails uniqueness on the identity of a singleton. These are exactly the finite-set conclusions claimed.

## 3. Root stacks: the precise common statement

The earlier proposition assumes effective Cartier divisors D_i and integers n_i invertible on the base S. Its object is the iterated stack of roots of the pairs (O(D_i),s_i), where s_i is the canonical divisor section. Cadman's arXiv v3 Definitions 2.1 and 2.3 give exactly this construction for one divisor. Locally, if D_i is given by a_i, its chart is

\[
\left[\operatorname{Spec} R[t_1,\ldots,t_m]/(t_i^{n_i}-a_i)\,/\,\prod_i\mu_{n_i}\right].
\]

Representable finite étale covers of this quotient stack are equivariant finite étale covers of the displayed chart, by ordinary étale descent. A change a_i↦a_i ζ_i^{n_i} rescales t_i by ζ_i, so the local covering equivalences glue with precisely the equation-changing arrows described in the archive construction. Their coarse spaces give the realization. This checks the full earlier proof and shows why it contains the object identification in Hua's paragraph.

A root gerbe of the line bundle alone is different. Away from every D_i, the section-root stack is just the base: the nonzero root section trivializes the line bundle and removes the automorphisms. The line-bundle root gerbe still has automorphism group ∏μ_{n_i}. Cadman's arXiv v3 Examples 3.1–3.4 and Definition 3.5 distinguish these objects and the gerbe over D. Hua's Hexagon paragraph makes that distinction. The compressed wording of the findings register must therefore be read together with the Kummer realization, not as an identification of the whole root stack with a gerbe over S.

No contradiction with the full construction is asserted. The valid formal link is from Hua's section-root object identification to the stronger earlier covering-category proposition, with the divisor sections retained. The correspondence does not prove finite generation for the original-boundary quotient of an arbitrary proper nonprojective compactification.

## Primary-source access record

Cadman, C. (2007). *Using stacks to impose tangency conditions on curves*. American Journal of Mathematics, 129(2), 405–427. arXiv:math/0312349v3. The initial `/src/math/0312349` URL returned HTTP 404; `/e-print/math/0312349v3` succeeded. Definitions 2.1, 2.3 and 3.5, Theorem 2.2's atlas construction, and Examples 3.1–3.4 were read in LaTeX. The author PDF was also fetched but was not needed in place of the source. Hashes are in SOURCE_READS.tsv.

Nori, M. V. (1983). *The fundamental group-scheme of an abelian variety*. Mathematische Annalen, 263, 263–266. DOI: 10.1007/BF01457128. The Göttingen digitization of printed p. 263 was opened; its proposition requires a k-rational torsor point over the origin. Only that exact statement and its introductory remarks were read for this comparison. The general 1982 existence theorem was not reopened here, and no full-proof check is logged for it.

Grothendieck, A., & Murre, J. P. (1971). *The tame fundamental group of a formal neighbourhood of a divisor with normal crossings on a scheme*. Lecture Notes in Mathematics 208. The publisher's contents page was opened. The full PDF endpoint could not be read by the web tool; any later successful raw retrieval is recorded separately before any theorem is used. No inference from the finding's “matched” status replaces that source check.

## Resulting records

The four complete elementary checks are recorded on Hua's Theorem 64.1, Counterexample 64.2, Theorem 64.3 and Corollary 64.4. The root-stack proof check is recorded on the existing `E:RESEARCH_SA12:D:root-stacks`. Statement comparisons and access limits are not recorded as independent reproofs. Claims not proved in Hua's paper are not promoted to proved results here.

# Independent whole-paper referee report: solvable surface groups

**Referee:** GPT-6 Astra Pro. **Effort:** inherited from the coordinating session; the exact effort setting is not exposed by the runtime. **Review and report date:** 7 December 2026. Individual reading and search times were not separately recorded; no such times are reconstructed here.

**Frozen candidate:** `posting_ready/AUDIT_GEOMETRY_PAPERS_20261206_07.tex`, 907 lines, SHA-256 `c54a3c0dc00ebefaebe95f1ff1780b567a7645fbd8c90a1605f350afe6681199`. Its twenty numbered statements, all intervening proofs and unnumbered claims, abstract, introduction, comparisons, provenance section, and bibliography were read. The hash was checked again before this report was written.

**Independence:** this referee did not write or edit the mathematical manuscript. I developed the replacement finite computational checker and its separate computation report before undertaking the whole-paper review; that contribution is disclosed and is not described as an independently authored computation audit. For the mathematical review I read the actual manuscript, formed the arguments below, and examined the relevant primary sources and fresh literature searches. Acceptance here does not depend on another worker's theorem reports. Other workers' statement-only re-proofs are distinct evidence and are not represented as work performed by this referee. No human, different-model, or kernel verification is asserted.

## Decision and scope of this decision

**The frozen candidate is mathematically sound as stated.** I found no counterexample, missing mathematical hypothesis, invalid cancellation, incorrect derived-depth transition, or circular dependency among its twenty numbered statements. In particular, the regular-exponent extension works for arbitrary nonempty sets of primes, including infinite sets, and the exceptional one-puncture metabelian formula genuinely works for every nonzero exponent, even if most primary components vanish. The residual-orientation correction and the explicit counterexample to the unqualified general profinite formulation in Quadrelli and Weigel (2020, Proposition 5.2) also withstand independent scrutiny.

There are worthwhile refinements before final posting: the transporter identity already proved has a wider exponent range than stated; several auxiliary hypotheses are unused; and the abstract should distinguish previously known integer-power boundary formulas more explicitly. These are improvements in scope and attribution, not failures of the present assertions. The coordinating author has agreed to integrate them, after which literal integration and final production checks remain necessary. The list below specifies exactly what can be accepted without changing the underlying arguments.

This report is deliberately frozen against the hash above. A subsequently proposed theorem on **separating** closed curves is outside this review. Neither that theorem nor a future revised source or PDF is accepted by implication from this report. The later targeted report must identify its own source hash and additional checks.

## 1. Complete statement coverage

The numbering below is the numbering in the frozen candidate. “Pass” means that the stated claim and supplied proof were checked, not that finite experiments certify it.

| Statement | Outcome | Decisive check and exact scope |
|---|---|---|
| Theorem 1.1, closed surfaces | Pass | Genus at least two, every nonempty prime set, every derived depth at least two, and every regular exponent. The metabelian module, class-two abelian restriction, cover induction, normalizer argument, and slimness implication all hold. |
| Theorem 1.2, one-puncture threshold | Pass | Depth two permits every nonzero exponent; greater depth is proved for regular exponents. The peripheral procyclic subgroup survives and is proper in the metabelian derived subgroup. |
| Lemma 2.1, compact intersections | Pass | Downward-directed closed subgroups and directed pairs of compact subgroups suffice. Finite images stabilize; compact fibers justify both the inverse-limit and product-intersection statements. |
| Lemma 2.2, compact inverse homology | Pass | Compact Hausdorff abelian chain groups, arbitrary directed index set, continuous maps. No surjectivity of bonding maps is needed. |
| Lemma 2.3, cover topology | Pass; stronger scope available | The finite-core argument works for every discrete group with a normal subgroup of finite Sigma-group index, not only surface and finitely generated free groups. |
| Lemma 3.1, regular translation | Pass; stronger scope available | Separate primary orbit-index growth proves injectivity even when the exponent is not an integer times a unit. Commutativity of the additional factor B is unnecessary. |
| Proposition 3.2, completed surface module | Pass | Genus at least one; literal surface cellular boundary, covering pushforward, compact homology, and the conjugation action give the asserted module. The image RD is already closed. |
| Lemma 3.3, fixed module | Pass | The second coordinate remains a nonzero divisor after quotienting the first; this forces the surface-column coefficient to be divisible by the first coordinate operator. |
| Lemma 4.1, abelian image | Pass | Integral class-two multiplication avoids division by two. The second handle and regularity are used exactly where required. |
| Example 4.2, genus and depth | Pass | The closed torus and the depth-one quotient are abelian, so both hypotheses of the main closed theorem are necessary. |
| Proposition 4.3, zero-component sharpness | Pass | Yamaguchi's stated free metabelian obstruction transfers through a section and retraction. No classification at higher depth is claimed. |
| Theorem 5.1, Yamaguchi's free-basis theorem | Pass as credited known theorem | Its finite-rank, integer-power statement agrees with the inspected primary theorem and corollary; it is not presented as newly proved here. |
| Corollary 5.2, free regular powers | Pass | A free group of rank d retracts from the closed genus-d group, and the section survives derived quotients. The dependency is not circular. |
| Proposition 5.3, at least two punctures | Pass | Elimination gives a free basis containing the chosen peripheral generator. The two-puncture conjugacy case is handled separately by a valid metabelian matrix target. |
| Lemma 5.4, boundary-cover classes | Pass | Full abelian covers give at least four boundary components, with only their sum as a relation; classes are primitive and distinct scalar lines. |
| Example 5.5, UT4 witness | Pass | The displayed commutator and its conjugate are correct at every prime, including two and three; the target is metabelian. |
| Corollary 5.6, transporters | Pass; stronger range available | The actual proof gives equality with the element centralizer for every exponent, including zero, at all stated depths. The explicit centralizer values remain restricted to the ranges proved elsewhere. |
| Proposition 6.1, split embedding obstruction | Pass; stronger scope available | The elementary generator-rank obstruction works for any profinite group with finite mod-ell first-cohomology dimension. |
| Proposition 6.2, surface orientations | Pass; genus-one extension available | The crossed-homomorphism relation gives a nonzero linear obstruction after an open restriction. The proof also covers genus one. |
| Proposition 6.3, residual orientation | Pass; dimension-one extension available | Restricting to the residual kernel makes the top cohomology quotient nonzero, repairing the source's inference. Dimension one follows separately from torsion-freeness of continuous homomorphisms to Z_p. |

The unnumbered claims concerning the inverse limits of abelian-cover groups, normalizer exponents, the QW counterexample, source-credit comparisons, finite computation limits, and the remaining questions were also checked. The residual counterexample is substantive mathematics and was not omitted merely because it lacks its own theorem number.

## 2. Compactness, covering topology, and the completed module

### 2.1 Directed intersections and compact homology

For a finite quotient q of G, the equality q(intersection H_i) = intersection q(H_i) follows from the finite-intersection property of the compact fibers over each element. The finite directed family of images has a least attained image. Surjections carry the closed derived subgroup to the closed derived subgroup of the image, so the same finite-quotient argument applies at each fixed derived depth. Equality in every finite quotient gives equality of the closed subgroups in G.

For the asserted inverse limit of abelianizations, a compatible family consists of compact cosets in G. A common refinement supplies an element in each finite subfamily. Its compact intersection supplies a representative in K. The kernel is precisely K', by the first part. For product intersections the correct compact set is the set of pairs (a,b) satisfying ab=z, not a purported distributivity law for arbitrary intersections. The candidate uses precisely this valid argument. These details matter in the later induction, where the factors are not presumed to have surjective transition maps.

The compact homology lemma is also correct without a Mittag–Leffler or surjectivity assumption. Cycles, boundary images, and homology are compact Hausdorff groups. At a common upper index, a representative of the specified homology class projects to a simultaneous solution of any finite collection of compatibility equations. The product of the compact representative fibers then contains a fully compatible family. Repeating the argument for preimages of a compatible boundary proves injectivity. There is no illicit interchange of an inverse limit and a nonclosed image.

### 2.2 The topology on an open covering group

If V is normal in L and L/V is a finite Sigma-group, the intersection W of its finitely many Gamma-conjugates is normal in Gamma. The quotient L/W embeds in a finite product of conjugates of L/V; Gamma/W is consequently a finite Sigma-group. This proves cofinality of the induced topology. Compactness and density identify the completed L with the kernel of the finite quotient of the completion of Gamma. Nothing here uses a surface presentation, residual finiteness of Gamma, or finite generation. The stronger formulation requested in Section 7 is therefore safe.

For the surface and free groups actually used, U_q is the kernel of the full abelian quotient modulo q. The directed set of positive Sigma-integers is cofinal enough even when Sigma is infinite: each finite-coordinate neighborhood is reached by an integer involving finitely many primes. Thus intersection U_q = G', intersection U_q^[j] = G^[j+1], and G'/G'' is the inverse limit of U_q^ab. The latter groups identify with finite-cover integral homology completed over Z_Sigma. Transition maps are induced by **cover projection**, not transfer; the proof and code use the right operation.

### 2.3 Regular translation, including infinite prime sets

Let h=t^lambda-1 and suppose hf=0. For a fixed prime p, a finite quotient of B, and a cyclic coordinate C_M, lift to C_L with L=Mp^k. At level L the coefficients are constant on the orbits of the subgroup generated by lambda modulo L. Projection of an orbit norm multiplies by the orbit-size ratio. If a=v_p(M) and s=v_p(lambda_p), then its p-valuation is

\[
\max(a+k-s,0)-\max(a-s,0).
\]

Regularity says exactly that s is finite. The displayed quantity tends to infinity, so each coefficient at the fixed M-level is divisible by every p-power and vanishes in Z_p. Doing this separately at every p proves f=0. In particular, no common integer is required to divide lambda with unit quotient. This is the important extra case when Sigma is infinite; lambda_p=p is a concrete example. The fact that fixed vectors exist at every finite quotient does not contradict the argument: their compatible projected coefficients vanish only after taking arbitrarily deep levels.

The quotient assertion also works when Z_Sigma/lambda Z_Sigma is infinite. Multiplication by h has compact image, hence its principal ideal is closed. The finite group-ring quotient identifies cosets of the finite image of lambda. Compatible preimage fibers pass that identification to the limit. The second independent Z_Sigma-coordinate then has injective translation operator. Commutativity of B was never used: the cyclic factor is central in the direct product and coefficient orbits can be examined for each finite B-label. The statement can safely allow any profinite B with the same completed coefficient ring.

### 2.4 Surface cellular homology and fixed vectors

Following the four sides of each commutator gives the column entries (1-B_i,A_i-1). Every preceding commutator has zero image in the abelian deck group, so there are no omitted translating prefixes. The one-cell boundary is the asserted d_1, and d_1D=0 holds integrally. Finite cell labels project by the deck quotient, yielding the completed complex. Compact homology and the abelian-cover inverse limit identify its first homology with P'/P''. The image RD is compact; introducing an additional closure or an unproved saturation would be unnecessary.

The deck action agrees with conjugation: the two basepaths in a conjugated lifted loop cancel and the middle chain is deck-translated. Thus the module is the actual derived conjugation module needed by the centralizer proof, not merely an abstractly isomorphic abelian group.

If a class represented by v is fixed by a_1^lambda, then hv=fD. Reducing the a_1 coordinate modulo h shows (1-B_1)f=0 in R/hR. The previously proved second-coordinate injectivity gives f=hf_0. Injectivity of h on the free module then gives v=f_0D. This checks both uses of nonzero divisors and avoids assuming a quotient of a torsion-free module is torsion-free. The argument is valid also in genus one, where the derived module is zero.

## 3. Closed nonseparating curves, normalizers, and exponent sharpness

### 3.1 The abelian image restriction

The class-two target uses V x W with W = exterior-square V modulo the primitive symplectic vector omega. Because one coefficient of omega is one, W is a finite free Z_Sigma-module. The upper-triangular bilinear map beta supplies an associative multiplication and its commutator is the wedge. No factor 1/2 is introduced, so prime two is included. The surface relator maps to omega, which is zero in W, and the resulting finite targets are metabelian Sigma-groups.

Commutation with a_1^lambda gives lambda(v wedge a_1)=0 in every finite W/kW and hence in W. Regularity permits cancellation there, not in an arbitrarily chosen finite quotient. The a_2 wedge b_2 coefficient forces the possible multiple of omega to vanish; all remaining off-axis coefficients of v vanish. This is precisely where genus at least two is essential. The genus-one control correctly fails and is retained in the finite computation output.

### 3.2 Metabelian case and induction

The procyclic subgroup of a nonseparating handle generator injects into a primitive coordinate of abelianization. After removing the unique power with the same abelianization, a centralizing element in P_2 belongs to P_2'. The fixed-module lemma makes it trivial.

For the higher-depth induction, the lift u_0 belongs to P'. In the full abelian q-cover both u_0 and x^q are in U_q. The deck order of x is exactly q, so the lift of x^q goes once around a single embedded preimage component of the original curve. Its integral homology pushes forward to q[x], which is nonzero. Thus it is nonseparating. The cover has genus 1+q^(2g)(g-1), at least two. The induction is simultaneously over all genera, prime sets, and regular exponents, so its use in this new covering surface is legitimate.

The inclusion P^[m] subset U_q^[m-1] makes the commutation relation visible at one lower derived depth. Induction yields u_0 in X_(x^q) U_q^[m-1]. The families of both factors decrease under divisibility, and Lemma 2.1 justifies intersecting their products. Their intersection is P^[m], since intersection q Z_Sigma is zero. This proves the claimed all-depth assertion; no finite computation is used to infer it.

The normalizer argument is valid even when X_(x^lambda) is not open in X_x. For regular lambda its power map identifies it topologically with Z_Sigma; its continuous automorphisms are multiplication by units. Abelianization forces lambda alpha=lambda and therefore alpha=1. Finally, any open subgroup contains positive integer powers of two distinct handle generators. Their centralizers inject into different abelian coordinate lines and intersect trivially, proving slimness, not merely centre-freeness.

### 3.3 Exact metabelian exponent condition

The zero exponent is immediate. Otherwise the idempotent gamma selecting the nonzero components of lambda satisfies gamma lambda=lambda. Yamaguchi (2023, Lemma 1.1.5(2), with Lemma 1.1.3(2)) supplies a free metabelian element outside the distinguished cyclic subgroup that centralizes the gamma-power. It consequently centralizes the lambda-power. The maps sending free generators to the a_i and killing the b_i give an actual section and retraction of pro-Sigma groups. They descend to derived quotients, so the strict inclusion is preserved in the surface metabelian quotient. The stated “if and only if” for the cyclic metabelian answer is therefore correct. It neither gives the entire larger centralizer nor purports to classify nonregular powers at every higher depth.

## 4. Peripheral curves and transporters

### 4.1 Free-basis and multiple-puncture cases

Theorem 5.1 is explicitly a known theorem. The primary-source locators match its finite-rank integer-power statement. Corollary 5.2 is a valid new consequence of the already proved closed theorem: the free rank-d group retracts from the closed genus-d group through its a-generators, including at the given derived depth. It does not feed back into the proof of that closed theorem.

For at least two punctures, eliminating another boundary generator leaves the chosen one in a free basis. Its primitive abelianization proves injectivity of its cyclic subgroup and removes any normalizer unit. With at least three punctures, the sole diagonal boundary relation separates their cyclic lines in abelianization. With exactly two punctures those lines coincide, and the candidate correctly supplies a different proof: in UT_3(Z_Sigma), one peripheral generator dies while the other maps to a nontrivial central copy of Z_Sigma. This valid metabelian quotient rules out conjugacy of the two peripheral subgroups. The target works at all primes, including two.

### 4.2 Once-punctured covers and the exceptional metabelian layer

The original boundary c lies in F', so its degree over every full abelian cover is one. There are D=q^(2g) boundary lifts; D is at least four. Their homology classes generate a direct summand with sole diagonal relation. Each is primitive. A vector supported on two distinct positions cannot be a nonzero diagonal vector because a third position is zero. Omitting another boundary generator gives a free basis containing the chosen lift c. Since F^[m] is contained in U_q' for m at least two, this primitive class proves X_c is a copy of Z_Sigma in every quotient under discussion.

For a metabelian centralizer, the equation in the cover is lambda e_a=lambda e_1. If a differs from 1, the coefficient vector has lambda and -lambda at two different positions and zero elsewhere. Being diagonal forces lambda=0. This proof works in the product ring without cancelling lambda; in particular it applies when only one primary component is nonzero. The centralizing element therefore lies in every U_q, hence in F'. Conversely the derived subgroup of F_2 is abelian and contains c.

For a normalizer, its action on X_(c^lambda) is a unit on exactly the nonzero primary factors. Extending that unit by one on the zero factors is legitimate. The equation lambda e_a=lambda alpha e_1 has the same sparse-support consequence. Thus its normalizer is also the entire F_2'. Taking lambda=1 gives the assertion for X_c. A conjugate boundary belonging to a different lifted component is not a scalar multiple of c in cover homology, proving strictness of X_c in F_2'. The finite UT4 example is a compatible second witness, not a substitute for this universal argument.

### 4.3 Greater depth and the transporter range

At depth at least three a centralizer first maps into F_2', so its lift is in every U_q. In that group c is a free-basis element. The lower-depth free regular-power result applies after the inclusion F^[m] subset U_q^[m-1], and compact descent gives X_c F^[m]. For a normalizer, the same metabelian projection puts its lift in U_q; inner conjugation then acts trivially on U_q^ab, forcing lambda e_1=lambda alpha e_1. Regularity and primitivity imply alpha=1. All depth indices are consistent.

The transporter proof establishes more than its statement. For primitive abelianization loops, ux^lambda u^-1=x^a already gives a=lambda for **every** lambda. For the once-punctured loop and nonzero lambda, the sparse boundary relation gives the same conclusion at every stated derived depth because F^[m] is contained in U_q'. For lambda=0 the transported subgroup is trivial and both the transporter and centralizer are the entire ambient group. The equality of these two sets should therefore be stated for every lambda, while explicit centralizer values should remain confined to the ranges actually computed. This strengthening does not assert an unproved cyclicity result for nonregular powers.

## 5. Comparison criteria and the residual-orientation correction

### 5.1 Split abelian embedding problems

The displayed obstruction over the trivial quotient is correct: a proper solution would be a surjection onto an elementary abelian group of rank 2g+1, whereas every such map from the surface group factors through its rank-2g abelianization. It only rules out applying the cited universal split-embedding hypothesis to that particular input group. It does not rule out other routes to slimness.

The natural exact scope is broader. If d=dim_(F_ell) H^1(G,F_ell) is finite for any profinite G, the split problem with trivial base and kernel F_ell^(d+1) has no proper solution. A surjection would pull back d+1 linearly independent coordinate homomorphisms. Finite generation is sufficient for finiteness of d but is not necessary. This refinement can replace the surface-only statement with no additional theorem input.

### 5.2 Surface orientations

For an infinite-image orientation, passing to its kernel modulo ell^2 gives an open covering surface whose image remains infinite. The least nonzero valuation s of theta(h)-1 exists and is at least two. At least one handle generator realizes a nonzero coefficient at that valuation; otherwise all generators, and hence the group, map into the next closed congruence subgroup.

The crossed-homomorphism formula for a commutator is exactly

\[
f([a,b])=(1-\theta(b))f(a)+(\theta(a)-1)f(b).
\]

Every preceding commutator has character one, so the single surface relator imposes the displayed nonzero linear relation on reductions of the generator values. Every mod-ell assignment nevertheless defines a continuous homomorphism, since the mod-ell action is trivial and the abelianization is free over Z_Sigma. Choosing an assignment outside that hyperplane produces a class with no lift. Coboundaries reduce to zero and cannot remove the obstruction. The argument works at ell=2 because the restriction was made modulo ell^2, and it also works for a torus. The genus hypothesis can be reduced from two to one; genus zero has no infinite-image orientation in the first place.

The known pro-prime orientation uniqueness is properly credited to Quadrelli and Weigel (2020, Proposition 2.1 and the pro-p specialization of Proposition 5.2; 2022, Section 5.1 before Theorem 5.1). The present short surface-relation proof is an appropriate direct proof of the form needed here, not a claim to have discovered that pro-p obstruction.

### 5.3 Why the residual correction is valid

Let chi=theta^(d-1) delta^-1. Restrict to H=ker(chi mod p). The top-degree duality identification gives Z_p/I_H, with I_H generated by chi(h)-1. Because I_H is contained in pZ_p, the quotient is nonzero. The stated lifting hypothesis makes it torsion-free by Quadrelli and Weigel's Proposition 2.1. A nonzero torsion-free quotient of Z_p must equal Z_p, so I_H=0. Thus chi is trivial on its residual kernel and its image embeds in F_p^x. The right/left orientation convention in the source was checked: the relation between the dualizing right action and the twisting left action gives exactly theta^(d-1) delta^-1, rather than its unrelated alternative.

This repairs the precise gap in the unqualified general profinite assertion: a torsion-free quotient of Z_p may be zero if the ideal contains a unit. Restriction to H removes that possibility. The conclusion becomes equality if chi is residually trivial, if G is pro-p, or if p=2.

The same statement can allow d=1. In that case the coefficient twist theta^0 is trivial and H^1_cts(H,Z_p)=Hom_cont(H,Z_p) is torsion-free directly; no use of a positive-degree lifting equivalence for degree zero is necessary. The top-degree quotient argument then proceeds unchanged. A final version should make that separate justification explicit rather than mechanically cite Proposition 2.1 outside its required degree.

### 5.4 Independent verification of the counterexample

Take p=3 and G=Z_3^2 x C_2, with theta the sign character and delta=1. The Koszul resolution for Z_3^2 gives cohomological dimension two and top regular-coefficient module Z_3. Averaging over the prime-to-three factor is exact; its invariant norm line in Z_3[C_2] has trivial remaining right action. This supplies the stated profinite 3-Poincare-duality conditions and trivial dualizing orientation. Finite-coefficient cohomology remains finite.

Every open subgroup is K x J with K open in Z_3^2 and J equal to 1 or C_2. Indeed the primary projections of an element are limits of its integer powers, so a closed subgroup contains both primary components. For the degree-k twist theta^k, a nontrivial C_2 factor kills cohomology when k is odd by exact averaging, while otherwise the coefficient action is trivial and the cohomology is the usual exterior algebra for the rank-two pro-three group. The reduction maps from coefficients modulo 3^r to modulo 3 are surjective in each case, and degrees above two vanish. Hence theta is cyclotomic in the cited sense.

Nevertheless theta is nontrivial and delta is trivial. The top group with the theta twist is Z_3/(2)=0. Its torsion-freeness does not force it to be Z_3. This verifies the actual failure of the general source assertion, including its hypotheses, rather than merely criticizing a step in the published proof. The source's pro-p specialization remains valid and is sufficient for the preceding known comparison. No published erratum was found in the fresh searches; that search result is not a proof that none exists.

## 6. Independent literature search, attribution, and novelty assessment

The search was made from the mathematical statements, including finite-derived versus full/prosolvable groups, geometric versus arbitrary elements, regular versus integer exponents, and residual versus pro-p orientations. **Twenty-seven exact queries**, their engine and recency parameters, primary URLs, retrieval identifiers, local primary-PDF sizes and hashes, and access failures are preserved in `record/REFEREE_LITERATURE_SEARCH.json`, SHA-256 `6fce07102b27d2fb480c64c7d4e18fd0095c68f99f1ec4fc343c813614d9e194`. This is a new search by the manuscript-nonauthor referee, not a copied citation-worker checklist.

The decisive comparisons are as follows. References here identify primary material actually inspected, with limits stated where access was incomplete.

* **Yamaguchi (2026a), [arXiv:2601.07112v4](https://arxiv.org/html/2601.07112v4).** Theorem 1.5 and Corollary 1.6 give the free-basis integer-power centralizer and slimness results. Lemma 1.4 supplies the coefficient method. Theorems 2.9 and Corollary 2.10 give closed-surface torsion-freeness and centre-freeness, and the text before Proposition 2.6 distinguishes the general slimness question. These statements do not contain the present closed geometric-power centralizer formula. The finite-wreath proof in the primary source was inspected; an adverse secondary AI review was not treated as evidence against it. The PDF/HTML header dates differ, so no additional dating claim is made beyond the cited version.

* **Yamaguchi (2023), [arXiv:2010.00290v3](https://arxiv.org/html/2010.00290v3), Journal of Algebra, 629, 191–226, [doi:10.1016/j.jalgebra.2023.01.028](https://doi.org/10.1016/j.jalgebra.2023.01.028).** Lemmas 1.1.3–1.1.5, Proposition 1.1.6, and Corollary 1.1.7 were checked. The zero-component obstruction is genuinely already present and should retain its explicit credit. The candidate correctly uses it through a short retract argument rather than presenting it as a new independent phenomenon.

* **Yamaguchi (2024), [arXiv:2302.09253v1](https://arxiv.org/html/2302.09253v1), Journal of the London Mathematical Society, 109(5), e12912, [doi:10.1112/jlms.12912](https://doi.org/10.1112/jlms.12912).** Lemmas 1.10 and 1.11(2),(3), including their proofs on printed pages 13–14, support **both** integer-power depth cases. In the algebraically closed characteristic-zero setting, decomposition equals inertia. Commensurability gives higher-depth cyclicity; the abelian-cover cusp stabilizer yields the once-punctured depth-two derived-subgroup answer. The candidate's body acknowledges this precisely. Its abstract should likewise call the exceptional formula an extension of a known formula.

* **Yamaguchi (2026b), [arXiv:2610.05634v1](https://arxiv.org/html/2610.05634v1).** Proposition 5.2, Definition 6.1, Theorem 6.4, and Corollary 6.5 were inspected. The comparison in the manuscript concerns the actual split-abelian and infinite-orientation hypotheses. The elementary obstructions do not refute the cited general criteria.

* **Quadrelli and Weigel (2020), Documenta Mathematica, 25, 1881–1916, [publisher PDF](https://ems.press/content/serial-article-files/26568), [doi:10.4171/DM/788](https://doi.org/10.4171/DM/788).** Proposition 2.1, Section 5.1 including the stated duality conditions and top-degree identification, and Proposition 5.2 were read in the primary PDF. The residual issue and counterexample are verified in Section 5 above. The later [2022 paper](https://link.springer.com/article/10.1007/s40993-022-00318-9), Research in Number Theory, 8, Article 21, Section 5.1, explicitly records the known Demushkin orientation uniqueness. These distinct scopes must remain distinguished.

* **Grothendieck (n.d.), [La Longue Marche, cote 140-2](https://grothendieck.umontpellier.fr/140-2.pdf).** The downloaded primary scan images 118 and 501 were actually viewed. Section 13 bis contains the peripheral normalizer and open-subgroup centralizer questions; Section 35, manuscript folio 254, contains the handle-power centralizer question. The text's historical attribution and scan locators are supported. The direct web open failed; the local primary scan supplied the evidence.

* **The profinite GT monoid (2026), [hexagon:2611.01024v2](https://hexagonmath.org/2611.01024v2).** Theorem E(a), its supporting boundary lemmas, and its proof were inspected in the local primary PDF. Its peripheral unit-power endomorphism criterion is correctly described as a comparison, not an input to the current proof.

* **Collas, Philip, and Yamaguchi (2026), [arXiv:2605.02577v1](https://arxiv.org/html/2605.02577v1), Section 2.3.4, Propositions 2.21–2.23.** These distinguish full-group slimness and finite-derived centre-freeness. Proposition 2.23's proof does not furnish the present nonseparating-loop centralizer computation. This is useful nearby context, but no novelty blocker was found there. The primary HTML was read; its [PDF link](https://arxiv.org/pdf/2605.02577v1) was not downloaded locally by this referee.

* **Jaikin-Zapirain and Morales (2025), [doi:10.1007/s00029-025-01082-1](https://link.springer.com/article/10.1007/s00029-025-01082-1).** The introduction and main theorem scope concern prosolvable recognition and rigidity of surface groups, rather than centralizers in a specified finite derived quotient. **Boggi and Zalesskii, [arXiv:1111.2373, version 5](https://arxiv.org/pdf/1111.2373), Theorem 2.3 and Corollary 2.4**, concern detecting geometric intersection and simple curves by covering homology. These are relevant context rather than duplicates of the present formulas.

* Current **NYLL** documentation was also checked at its [free pro-p generator centralizer](https://n-yamaguchi-0729.github.io/NYLL/modules/Nyll.ProCGroups.CrowellExactSequence.Applications.ProPGeneratorCentralizer/) and [boundary inertia centralizer](https://n-yamaguchi-0729.github.io/NYLL/modules/Nyll.AnabelianGeometry.CuspidalInertia.BoundaryInertiaCentralizer/) pages, source revision 8c4c1d95. The displayed scopes are respectively a free pro-p metabelian generator theorem and a full geometric-group boundary theorem with at least three boundary places. I do not claim to have compiled or kernel-verified these declarations, or to have certified their entire dependency closure.

A Wang–Xu search lead concerning arXiv:2607.16147 could not be opened at its primary abstract, PDF, or HTML. A secondary listing suggested a withdrawal, but neither that status nor a theorem from the inaccessible paper is used here. The cited older Boggi–Zalesskii primary PDF was read instead. Direct DOI opens sometimes failed where publisher full text or PDFs succeeded. Search snippets and AI reviews were discovery leads only. Literature searching cannot prove absence of all earlier work.

**Assessment of contribution.** The closed nonseparating-power centralizer and resulting finite-derived slimness are not supplied by the inspected closest sources. The regular-exponent extension is materially stronger for infinite prime sets: for finite Sigma it reduces to an integer times a unit, whereas an infinite product can have nonzero valuations at infinitely many primes and a nonopen power subgroup. The one-puncture metabelian all-nonzero range is a further distinction, since it allows vanishing components that already prevent cyclicity in the closed nonseparating metabelian case. The compactness and cellular lemmas are useful elementary infrastructure, not independent novelty claims. The residual-orientation correction is a short substantive correction in the comparison section; its inclusion remains coherent with the paper's stated purpose. The finite tests do not establish any novelty claim. No RH, GRH, or other analytic-number-theory hypothesis is needed or silently imported.

## 7. Actionable refinements before the final integration check

These points are mathematically justified refinements, not reasons to label the frozen candidate false.

1. **Transporters:** state Corollary 5.6 for every lambda in Z_Sigma, including zero. Separate that universal equality from the explicit centralizer formulas, which retain their proved exponent and depth ranges. Include the trivial-subgroup argument for lambda=0.
2. **Compact cover topology:** replace the surface/free restriction in Lemma 2.3 by an arbitrary discrete Gamma. Keep normality and the finite Sigma-group quotient as stated; the proof already uses exactly these assumptions.
3. **Translation factor:** allow B to be any profinite group in the first assertion of Lemma 3.1. Clarify that the translated cyclic coordinate lies in a direct product and is central. No noncommutative ideal ambiguity arises for this central element.
4. **Embedding obstruction:** state Proposition 6.1 for any profinite G with finite d=dim_(F_ell) H^1(G,F_ell), using the kernel F_ell^(d+1). The surface case is its immediate application. This removes unused genus and presentation assumptions.
5. **Surface orientation genus:** allow g at least one in Proposition 6.2. The same relation and coefficient argument works on a torus; do not extend the main closed centralizer theorem to genus one.
6. **Residual orientation dimension:** allow d at least one in Proposition 6.3, explaining separately that H^1_cts(H,Z_p)=Hom_cont(H,Z_p) is torsion-free when d=1. Avoid citing the positive-degree lifting equivalence as if it were needed for degree-zero lifting.
7. **Abstract credit:** identify Yamaguchi's free-group results as integer-power results, and describe the once-punctured metabelian assertion as an extension of the known formula. The body already gives the correct both-depth prior credit. Keep the requested 150–200-word length after editing.
8. **Paper register:** keep missing-historical-program details, reconstruction history, exact execution paths, and audit-process particulars in the records. The article can state the actual mathematical scope of the finite checks and the required model/no-human provenance without recounting operational history. This does not authorize concealing the missing historical executable: that limitation must remain explicit in the computation record.

The author has acknowledged these refinements, including the universal transporter range and the general first-cohomology-rank obstruction. Their **literal integration has not yet been reviewed** in this frozen report.

## 8. Computation evidence, presentation, and remaining gates

The separate `COMPUTATION_REVIEW.md` records all computational definitions, finite cases, adverse controls, actual execution times, paths, input/output hashes, and limits. Its current SHA-256 is `2e57540bd69fdd04dc3bc81cf8b685113a512a30e6842dde26c054a44abda583`. The original named checker and its surface-specific inputs/expected output were absent; the coordinator authorized a fresh definition-based suite. The report never claims to have replayed missing bytes or reproduced the historical expected hash.

The replacement suite has 33 core cases in six families and two separate orbit-growth illustrations. The six cellular cases are **three distinct covers at two coefficient primes**, not six distinct covers. It also has sixteen norm projections, two boundary-class cases, two crossed-homomorphism cases, four alternating-form cases, and three UT4 cases. Nonzero finite invariants, sign-change invisibility in characteristic two, the genus-one failure, the two-boundary failure, and the invalid finite-quotient cancellation are retained outcomes. No case was selected after knowing the expected answer. The finite evidence matches the literal definitions used in the paper and supports only its stated finite scope.

Both the checker and the delivered replay driver were actually executed in fresh temporary directories containing only their delivered inputs. The checker produced identical mathematical JSON in its baseline and isolated run, SHA-256 `189f9c4606b35b8d6baa82a0bc19fc2889a6de2cf7ab600da673b83c38ebfb7b`. The extra fresh execution of the driver produced the same mathematical outputs; its changing temporary-path and timestamp fields were checked against generated metadata rather than falsely described as deterministic bytes. `REPLAY.json`, `DRIVER_REPLAY.json`, and `DRIVER_GENERATED_REPLAY.json` preserve these facts. Existing program, input, and accepted output bytes are frozen and must not be overwritten by a subsequently requested separating-curve test.

The presentation has a finding-based title, definitions before use, a substantive proof overview, concise outlines before long proofs, explicit hypotheses and sharpness examples, and clear separation between centre-freeness and slimness. The body credits the essential prior coefficient and cover methods. The distinction between regular and nonzero exponents is explicit and mathematically necessary. The requested CC0, model/effort, no-human-check statement, and workbench/record links are present. The abstract is within the requested length in the frozen version; its attribution refinements should be checked after editing.

Final acceptance for posting requires a new literal review of the edited mathematical and attribution text, any separately added result, and the actual final candidate hash. The coordinating team owns compilation, reference-warning checks, and PDF visual inspection. This referee does not claim personally to have completed those final production gates or to have inspected a PDF incorporating future changes. Within the frozen c54 source and the limits above, **no unresolved mathematical blocker remains**.

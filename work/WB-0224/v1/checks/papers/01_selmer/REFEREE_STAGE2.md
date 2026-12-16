> Historical scope: this complete review applies to the 63-statement source SHA-256 `4646a189ca4e891586fb1fb356d272f0f9cd9043aeb74f2178f7c5f43c4957c` and 86-page PDF SHA-256 `11c1c23aaaf94528a61df3f90d116f441f56392781f9cbaed4f841b7df097c5c`. The later additions have separate checks in `REFEREE_fixed_pair_and_obstructions_stage2.md` and `REFEREE_compact_family_stage2.md`; this record is not a review of those additions.

# Current-stage referee review: Selmer sections

**Reviewer and date:** GPT-6 Astra (OpenAI), ChatGPT Pro mode, 3 December 2026. **Recommendation:** retain all 63 numbered statements at their printed scope. The present revision corrects two citation locators, makes four further source locators more precise, adds two recent literature comparisons, shortens the abstract and records this review. It does not strengthen a mathematical theorem or close the remaining recognition and inverse-limit questions.

The reviewed source is the standalone `VOL_I_B_SECTIONS_papers_selmer.tex`. The exact source/PDF hashes and two-pass build result for this historical 63-statement review are preserved in `BUILD_STAGE2_BEFORE_FIXED_PAIR.json`. `STAGE2_REVIEW.diff` compares this referee revision with the already consolidated same-stage source, whose SHA-256 was `3fba2c5bb2875a3afce274377ec85c6899eccc6382c2eb9edc72f6bcf2192e22`. Historical source consolidation is preserved separately in the build metadata. No external source file is included in this review package.

## 1. Exposure, independence and coverage

The current review began by extracting statements and necessary definitions without reading their manuscript proofs. Three complete reconstructions were recorded in `../../WORKBENCH/STAGE2_SELMER.md` before exposure to those proofs:

- `thm-sel-abelian`, the boundary-density theorem, including the imaginary quadratic case;
- `thm-sel-realization`, realization from one finitely ramified coefficient, with an alternative finite-descent/finite-support route for the recognition conclusion;
- `thm-puncture-finite-character-test`, necessity and sufficiency of the common-character obstruction, including the exponent argument at two and generation of the required ray-class images.

The coordinator separately checked the valuation-completion and affine-counting steps, the dyadic modularity interface, and the exponent/ray-generation arguments. These are separate targeted checks of the reconstructed arguments, not additional blind reproofs by this reviewer. The exact external Stoll and Harari–Stix interfaces needed by the alternative realization route were subsequently opened. The external modularity theorems remain cited inputs; neither this reviewer nor these records certify their complete proofs.

After those reconstructions, the reviewer read the entire current mathematical body line by line, from the definitions through the final inverse-limit corollary and the open-questions section. All 63 numbered statements and their proofs were checked at their actual quantifiers. This is one complete targeted proof pass. `CHECK_EVENTS_STAGE2.tsv` has one scope row per statement so that coverage can be mapped to permanent labels; it is not a claim of 63 independent whole-paper reviews.

For `thm-ordinary-finite-quotient`, the fibre-product/cocycle part was reconstructed before its proof was read, but the prime-selection construction was not completed blindly. That event is therefore covered by the targeted pass, not included among the three independent reproofs. The nilpotent, order-512 and dyadic-recursion proofs were exposed during the targeted reading. No statement-first credit is claimed for them by this instance.

All six existing referee reports were read for comparison only after the current mathematical pass: `REFEREE_selmer.md`, `REFEREE_realization_statement_first.md`, `REFEREE_mason_moving.md`, `REFEREE_selmer_interpolation.md`, `REFEREE_selmer_rank_and_contact.md`, and `REFEREE_universal_moving_twists.md`. Their historical check events have not been relabelled as fresh checks.

## 2. Mathematical findings

### Density, irreducibility and integral realization

The valuation argument must use the **power completion** of the multiplicative group, not its compact profinite completion. If $D$ is the free group of finite-prime divisors and $P\subset D$ the principal divisors, finite class number makes $P$ finite index. For a class exponent $h$, the containment $(hn)D\cap P\subset nP$ shows that the induced power topology agrees with the power topology of $P$. The completion of a free abelian group injects into the product of its coordinate completions, since each element modulo $n$ has finite support. Because the units of the stated bases are finite, the kernel of all valuations is exactly that finite unit group. This justifies the finite-support step without an unstated compactness assumption.

A nonzero ordinary local valuation forces the full translation part in the relevant squarefree Kummer group. The proportion of affine transformations with a fixed point at a prime coefficient $\ell$ is $1-1/\ell$; the product over increasing coefficient sets tends to zero. The manuscript obtains the full affine group by removing finitely many discriminant primes. The independent proof allows a uniformly bounded subgroup index. Both establish the natural-density conclusion.

Stix's density dichotomy and contact-divisibility theorem are used at their exact scope, and Porowski's 2025 Corollary 3.11 removes the boundary-reduction alternative. Ordinary points that specialize to the boundary are included in that alternative. The argument applies on the original number field and after the indicated finite covers.

The irreducibility proof does not silently assume finite ramification. A one-dimensional de Rham constituent is finite order times an integral cyclotomic power: local algebraicity controls inertia at the coefficient prime, and the global abelian character factors through the product of local unit groups. Continuity and the torsion-free pro-coefficient-prime part eliminate the other factors after a fixed power. At primes splitting the finite characters, the resulting trace contradicts the elliptic Hasse bound. At cusps, the arbitrary completed tangent produces an extension of $\mathbf Q_r$ by $\mathbf Q_r(1)$, up to a finite quadratic twist; Berger's exact extension calculation supplies semistability and hence the required de Rham property.

The coefficient ranges are correctly separated: Pan for primes at least five, Zhang for the unrestricted regular case at three, and the October 2026 OpenAI theorem at two. The last theorem has no residual-image condition, so the rational two-torsion marking is allowed. Rational traces on a density-one set determine the rational newform. Integral lattices are recovered using rational isogenies; the ordered four-torsion calculation removes the quadratic ambiguity in the Legendre parameter. Faltings's source states the integral endomorphism comparison, and the Hom version follows by applying it to the product. This is sufficient for the uniqueness argument, including its degree-one conclusion.

### Contact equations, dyadic inertia and recognition

The ordinary potentially multiplicative argument uses all coefficient primes: the ratio of two positive integral Tate valuations is a unit at every coefficient prime, so equals one. Equality of the full Kummer classes then identifies the Tate parameters. Comparing the same ordinary curve gives a scalar automorphism and therefore a square determinant. A statement using only one coefficient prime would not justify this step; the printed theorem uses the full system.

The full Tate unit and its leading factor 256 are retained in all three contact charts. The toric point labels agree with the ordered two-torsion marking, including the twist at infinity and physical prime two. One fixed global integral identification gives a determinant squareclass shared across physical places; the proof does not choose unrelated multipliers place by place.

The dyadic calculations at heights one, two and three correctly distinguish projective inertia $V_4,A_4,A_4$, and hence binary inertia $Q_8,\mathrm{SL}_2(\mathbf F_3),\mathrm{SL}_2(\mathbf F_3)$. The quartic and resolvent valuations, minimal models and label restrictions were checked directly. At height four the normalized good-reduction model and its Frobenius at coefficient seven give the stated square restriction. The exact Freitas and Freitas–Kraus criteria apply only at odd coefficient primes. The paper explicitly leaves the coefficient-two determinant unconstrained by those results.

The simultaneous contact theorem supplies necessary finite tests, and its compactness argument is for a **fixed** branch system. It does not establish a finite cutoff uniform over parameters, all exponents or all rational twists. The good-prime tests add necessary Frobenius information; their formal solutions are not asserted to construct a section.

The rational Tate-line lemma is valid: a proportionality of Kummer classes with nonzero integral valuations forces a rational proportionality factor. Clearing denominators would make the small Tate parameter algebraic. The stated p-adic modular-transcendence theorem excludes that. The normalized prime-power parameters, all two-prime supported triples and the separate $5/14$ calculation follow. The marked cubic map and its nontorsion assertion were checked, including the exceptional harmonic values. The rank-one localization argument uses the finite kernel of the local logarithm and keeps torsion separate. The $25/81$ conclusion remains conditional on its displayed rank and Tate–Shafarevich hypotheses.

### Ordinary interpolation, finite quotients and congruence images

The private-prime construction preserves old local conditions while forcing new support. The radical-field calculation supplies the precise common abelian subfield needed for the prime choices. The exponents tend to zero in every finite power quotient, and the local unit products converge. The Cantor branching is separated by private primes; an arbitrary pointwise choice of local roots is not substituted for the coherent construction.

For one finite geometric quotient joined to the whole abelianization, the proof uses the correct arithmetic fibre product. Pointed compatibility in the common finite abelian quotient is imposed before new primes are chosen. The simultaneous local witnesses are obtained on the required connected components, with sufficient local precision fixed in advance. Compact conjugators handle passage to the limit. The result is quantified as “for each finite test there is a pair,” not as one pair that survives all tests.

The full congruence calculation retains the signed meridian. The mod-16 and mod-32 computations, the mod-three abelianization and the perfectness checks at five and seven were rerun. Mason's original normality hypothesis in the full projective modular group was freshly checked and is retained in the comparison. The examples with fixed rational congruence image fail local matching at infinitely many private primes because the ordinary local parameter has toric inertia while the fixed rational curve has good reduction; cuspidal localizations are separately excluded by the trace comparison.

### Puncture fields, local algorithms and the order-512 obstruction

The dyadic common-field recursion correctly distinguishes whether the preceding common field contains the requisite roots of unity. The negative integral relation in the valuation kernel forces the persistent cyclotomic enlargement; otherwise Smith-normal-form bounds give the stated stabilization. The proof does not infer a uniform bound for all marking exponents.

In the finite-character criterion, every $n$-th power of an affine Galois element fixes a root tuple componentwise. If $a-1$ is a unit the affine map has a fixed point; otherwise the geometric sum vanishes at the required prime-power modulus, including the two-adic cases. Character duality shows that the allowed Frobenius images generate precisely the kernel of the common-field restriction in the ray quotient. Products of distinct fresh primes realize those images; a single prime with an arbitrary desired ray image is not assumed to exist. Reciprocity proves necessity, and Hensel plus the displayed genus/boundary estimate proves sufficiency.

The universal local algorithm compresses outside-support valuations by finitely many rows. Replacing the product for an occupied row by a fresh prime with the same local residue preserves the relevant affine field action and the local decomposition maps. The free coordinates in deep marking discs and the diagonal at infinity are retained. The argument terminates at a fixed exponent and a fixed place for all rational twists; it does not yield an exponent cutoff.

The quartic negative example retains its common quadratic field and the nonzero dyadic norm character. The order-512 construction uses the proper Jacobian two-cover of the genus-three curve, not merely its affine cover. The quaternion is unramified at the additional boundary, every prescribed local sheet was accounted for, and the dyadic invariant has nonzero global sum. Stoll's exact Br[2]/two-descent interface was opened. The finite-group quotient has the claimed dimension, order and nilpotency class. The 611-prime initialization and 1,833 local fourth-power tests were regenerated, but this finite replay is not a substitute for the general compact-family argument.

### Integral lower-central obstructions and inverse limits

The two-successive-grade splitting follows from the tangential action modulo the third lower-central term and the integral involution projectors at coefficient 37. Its use does not impose an unstated small nilpotency-class bound. The selected associative-word coefficient is primitive, so the cup obstruction has its full order. The exact McCallum–Sharifi coefficient is nonzero; their published Magma calculation is a cited input, not one of the four programs rerun here.

The Weibel interfaces and Bernoulli indexing were checked at the printed locators. The base irregular-pair valuation, higher lift and Vandiver witness were recomputed. The K-theory comparison and local duality have the required coefficient and twist ranges. In the all-prime extension, the real higher-cohomology term at coefficient two is retained rather than declared zero. The explicit two-adic quadratic primitive is integral and has the displayed coboundary.

The strict localization quotient uses the actual image of the map $d_r$, not its closure. Termwise inverse systems and the possible derived inverse-limit term are distinguished. The finite-depth Hall/factorial denominators are killed before the local corrections are imposed, and the Magnus congruences survive those corrections.

For later obstruction, the class-three exponent-$M$ group has the stated coordinate size and weighted augmentation bound. The rational conjugator is used only to derive integral cyclic-word identities; the contradiction is then read in the actual finite group algebra. Compatibility of the Chebotarev prescriptions in the joined fields is checked before invoking a prime. These are targeted checks of the manuscript's proof, not an independent reconstruction by this reviewer.

Finally, compactness is valid for one fixed literal abelian cocycle. The higher-weight cocycle modules have fixed ramification and finite type; the finite generated module of polynomial defects has a closed submodule of actual coboundaries, and integral primitives parameterize compact lift fibres. Local conjugacy orbits are compact and hence closed. Levelwise nonemptiness for that same fixed pair gives a compatible tower. The depth-dependent examples do not supply that premise. No uniform infinite-pair result follows merely from the finite-depth construction.

## 3. Source corrections and recent literature

`SOURCE_VERIFICATION_STAGE2.tsv` records 51 current scoped source inspections, with URLs, exact locators, byte counts and hashes where a source file was obtained. It distinguishes a theorem-statement check, a reading of a specified external proof, a historical comparison and the shared SGA 1 check by the characteristic-p reviewer. It does not assert that every cited monograph or modularity proof was reread in full.

Two errors were corrected: Milne's local reciprocity item is **I, Example 3.13**, not Exercise 3.13; Nakamura–Schneps's action formula is **§2, equation (2.1) and the following paragraph**, not subsection 2.1. The KLL and Pop comparisons now name their exact theorem numbers. The earlier tangent paper has an exact version/Theorem A locator, and the Stacks bibliography lists the tags actually used.

Two newer primary sources were opened and compared with the remaining questions. Porowski (2026, Theorems 1.5 and 7.1) identifies sections from equal stable reductions on a sufficiently large set that remains large after every finite extension. An isomorphism of Legendre Tate systems does not provide equality of those reductions, so the new theorem does not close general recognition. Freitas, Kraus and Sánchez-Rodríguez (2025, Theorem 1.3 and §1) still use odd coefficient primes. Their newer criteria therefore do not furnish the missing coefficient-two multiplier condition. Both limitations are now stated where they matter in the paper.

The Macintyre item is a background comparison, not a proof dependency of the terminating local algorithm. Its primary publisher abstract and bibliographic record were freshly opened, but full-text access did not succeed. The HTML access response has not been passed off as a PDF or exact-theorem verification. Hall's primary-article text was read through the transcription exposed by the facsimile viewer after direct PDF access failed; its recorded digest authenticates that returned text, not an unavailable PDF. These limits are explicit in the source table.

## 4. Computations, build and visual review

All four existing checking programs were executed from a clean scratch copy in this stage. Each exited with status zero and exactly reproduced its expected output. `CHECK_OUTPUTS_STAGE2.json` preserves the stdout and hashes. The checks cover Bernoulli valuations and the Vandiver witness; affine fixed points; 1,176 finite elliptic-curve half-pairs and the 21 parameters; the 611-prime local certificate; the $5/14$ and $25/81$ logarithmic values; 471 marked-cubic evaluations; the congruence-group enumerations; and the quartic local menus with negative controls. These are fresh executions of existing implementations, not newly independent implementations or proofs of infinite assertions.

The revised standalone source builds in two pdfLaTeX passes to 86 pages with no overfull boxes and no undefined or duplicate references. The 85-page pre-review build was visually inspected in full, including its two previously changed pages at full size. The revised 86-page PDF was rendered with Poppler and every page was visually inspected, including all 49 pages with changed extracted text. The ten pages containing the revised prose, precise locators, closing note and bibliography were also inspected at larger size. The exact visual event and page list are in `VISUAL_REVIEW_STAGE2.json`. A build result and a visual check are not mathematical proof events.

## 5. Remaining questions and response to earlier reports

The earlier reports' cautions about residual hypotheses, finite cuspidal localizations, exact Tate units, ordered two-torsion, projective normality, componentwise pointed interpolation, rank/Sha assumptions and quantifier order are all respected by the current proof. The current review has checked those points again at the actual proof locations. No inherited report has been silently treated as a fresh independent proof.

The following gates remain open at the stated scope:

- finite ramification of a Legendre representation for an arbitrary noncuspidal Selmer section;
- recognition from a realized marked Tate system in the remaining multiple-label cases;
- a complete coefficient-two multiplier restriction at potentially good dyadic contacts;
- a universal finite contact or exponent cutoff;
- removal of the explicit rank and Tate–Shafarevich hypotheses in the additional marked-cubic applications;
- existence of one infinitely supported pair with compatible ordinary lifts through every finite nonabelian test, or through every lower-central depth at every coefficient prime.

The fixed-pair compactness theorem explains exactly what would suffice for the last passage to a tower. It supplies no witness to its premise. The newer section-separation and symplectic papers do not supply the missing premises either. The useful current progress is a complete scoped proof/source audit and correction of the exact literature interfaces, rather than a claimed resolution of these conjectural gates.

**Closing note, 3 December 2026:** this review and the manuscript remain AI-produced and AI-checked by GPT-6 Astra (OpenAI), ChatGPT Pro mode. No human verification is claimed. All 63 statements are retained at their printed scope; the editorial and citation changes are listed in `CHANGES_STAGE2.md`.

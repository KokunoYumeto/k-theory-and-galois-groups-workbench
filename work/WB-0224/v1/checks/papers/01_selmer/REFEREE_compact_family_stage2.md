# Compact ordinary families and rational-point separation

3 December 2026. **GPT-6 Astra (OpenAI), ChatGPT Pro mode**, author and checker `/root/review_charp`. Additional independent targeted reviewer: `/root/review_s6_45_aut`, the same named model and mode.

## Outcome and exact scope

The current Paper01 adds two complete consequence proofs: Proposition 22.5 (`prop-sel-compact-family-tests`) and Corollary 22.6 (`cor-sel-compact-rational-pairs`). They refine the remaining existence question; they do not construct an infinitely supported ordinary pair passing every finite geometric test. The first is an application of the already printed Harari–Stix fixed-family descent principle, tame ramification and Hermite–Minkowski finiteness. The second applies Faltings's finiteness theorem to explicit diagonal quartics. No novelty is claimed for those imported principles or for their general compactness mechanisms.

All 64 numbered statement environments in the preceding 87-page source remain byte-for-byte unchanged. The two additions bring the total to 66. The original reviewer’s 63-statement, 86-page whole-paper review, the subsequent 64-statement, 87-page fixed-family follow-up, and this 66-statement, 90-page addition are distinct scopes. The last of these has source SHA-256 `a3b4ac05c22431231786621a1c57bbd8e9e32033a9b721a9686b772f16b2ba1d` and PDF SHA-256 `b263dc66973137cbf9a4c796d47553ef5f36c292bed1f60fa0a0df78313ca9c6`. `COMPACT_FAMILY_STAGE2.diff` compares only the 87-page and 90-page versions; `STATEMENT_PRESERVATION_COMPACT_FAMILY_STAGE2.json` records exact preservation and current locators.

## Closed finite-quotient feasible loci

The topology is the inverse limit of the **discrete** groups Q×/(Q×)^n, not the full compact profinite topology on an abstract rational multiplicative group. The countable cofinal sequence n! makes the completion metrizable. Compact subsets have finite image in each of these discrete quotients.

On the ordinary locus, a completed pair determines a unique local point at every finite place. The proof establishes continuity of that point, rather than assuming it. A converging sequence of ordinary pairs has local centres in the compact projective line. A subsequential boundary limit at 0, 1, or infinity would force respectively B, A, or −A/B to be one in the limiting local completion. Each equality contradicts the limiting pair being ordinary. Every remaining subsequential limit is the unique ordinary centre, by injectivity of the local Kummer map. The two signs determine the real component. This is relative continuity on the ordinary locus; the proof does not claim that the entire ordinary locus is closed in the ambient completion.

For a fixed finite geometric quotient Q, the local section class is locally constant in the centre. It is the evaluation class of a finite étale torsor; Hensel neighbourhoods of a split fibre preserve its finite Galois permutation data. This yields continuity into a discrete set of local section classes.

The decisive uniformity is established on one exponent-e cylinder, where e is the exponent of Q. Its two global power classes have rational representatives. Outside their finite supports, every local contact valuation is divisible by e. The finite torsor, its finite arithmetic action and the torsor identities spread after finitely many denominators are inverted. The ambient projective line is regular and the three boundary sections are disjoint smooth divisors. No global smooth model of the covering curve is assumed.

At every remaining prime p, the arithmetic action is unramified and p does not divide e. Cauchy's theorem then implies p does not divide |Q|. Evaluation at an integral interior point is unramified. At a boundary point with parameter z and contact multiplicity m, e divides m. The Kummer form of Abhyankar's lemma makes the cover étale after adjoining z^(1/e). The strict henselian valuation ring contains this root along the chosen point: m/e is integral and the unit root exists by Hensel's lemma. Therefore evaluation is unramified at these boundary points as well. Centres may be nonintegral at infinitely many primes; only their contact valuations modulo e enter this argument.

Fixing the reference point 3 writes the arithmetic quotient as Q semidirect G_Q. Geometric conjugacy to an unramified local section preserves literal triviality of a cocycle on inertia, because the action itself is unramified. Every matching global cocycle consequently defines a homomorphism to one fixed finite group Q semidirect F, unramified outside one fixed finite set. Its kernel field has bounded degree. Hermite finiteness for bounded degree and fixed ramification gives finitely many such fields, and each finite Galois group has finitely many literal maps into that fixed target. Thus there are finitely many literal global cocycles on the chosen cylinder.

For each candidate cocycle, matching at all places is an intersection of closed local fibres. A finite union remains closed. The exponent cylinders form a clopen partition, so the feasible locus O_N is closed in the full ordinary locus O. The already printed fixed-family corollary identifies the full ordinary-section locus with the intersection of these O_N, proving its relative closedness.

For compact K contained in O, nonempty K∩O_N have the finite-intersection property: finitely many quotient tests admit a common refinement. Compactness supplies one pair satisfying every finite test, and the fixed-family corollary supplies its full section with those same local point classes. No transition-surjectivity hypothesis is used. Conversely, a full section passes every test. A compact family containing no such pair therefore has one finite quotient excluding its every member. A pair outside the full-section locus also has a power-class neighbourhood excluded by one quotient.

## Separation from rational-point pairs

Each fixed pair of fourth-power classes has nonzero rational representatives a and b. Rational parameters in those classes lift to rational points on aX^4+bY^4=Z^4 with XYZ nonzero. This is a smooth geometrically integral plane quartic of genus three. Faltings therefore makes each fourth-power fibre of rational-point pairs finite.

Each fourth-power cylinder is open. Because the ambient completion is Hausdorff, removing the finitely many points in such a fibre proves that the rational-point-pair locus is closed and discrete. A compact K has finite fourth-power image, leaving only finitely many possible rational-point candidates whose fourth-power pairs occur in K. If K is disjoint from rational-point pairs, each candidate has a basic power-class neighbourhood avoiding K. A common multiple of the corresponding exponents and four gives one exponent n separating the entire K from every rational-point pair.

The finite abelian geometric quotient (Z/nZ(1))² records those two global Kummer classes. Equality with all local point classes would force equality of the global classes: valuations give the rational nth power up to sign, and the real place supplies the remaining sign when n is even. Therefore a compact family disjoint from rational-point pairs cannot pass all finite tests using rational-point section images, even when both the chosen member and the rational point vary with the test. This does **not** exclude arbitrary global sections of finite abelian quotients. Every global completed pair already supplies its abelian sections. Nor does Faltings give an effective bound on n here.

## Adverse controls and remaining question

- A single local Kummer coordinate is insufficient for the centre-continuity argument. For example, p^(j!) approaches one in the multiplicative completion while its ordinary p-adic values approach the missing point zero. The second coordinate would approach one, preventing an ordinary limiting pair. The two-coordinate argument is essential.
- The trivial geometric quotient has every ordinary pair feasible. Finite abelian quotients likewise have their global Kummer sections. The rational-point separation statement concerns images of point sections specifically.
- Omitting a uniform ramification condition while testing only finitely many places would allow new ramification at uncontrolled primes and would not give the finite global candidate set used here. The proof obtains its uniform ramification condition from the exponent cylinder and all-place ordinary matching.
- An exponent-e cylinder need not be compact; compactness is used only for the stated K and the final finite-intersection step.
- No assertion is made that every infinite-support ordinary pair survives all tests, or that the quotient-dependent constructions can be placed in one compact family passing them all. That existence problem remains open. The rational-point consequence identifies a precise limitation of trying to obtain such a family entirely from varying rational-point components.

## Primary-source verification

The author freshly opened the following exact primary interfaces. The additional targeted reviewer separately reported checking the same passages and their proofs. These are source verifications, not independent reproving of the external theorems.

| Source | Exact opened scope | Representation and SHA-256 |
|---|---|---|
| Grothendieck and Raynaud (2003), SGA1 | Exposé XIII, Proposition 5.2 and Corollary 5.3; original pp.428–430. Supplied primary TeX lines 25272–25410, with surrounding statements/proofs at 25225–25550. | Corrected-edition primary TeX; `754e9fd6bc04ba52359d0cf4102aa01d2805a00b0e3e298ccd7396564cc7702d` |
| Milne (2020), Algebraic Number Theory, Version 3.08 | Proposition 7.64 and Remark 7.65, printed p.133; Theorem 8.42 and its proof, printed p.151. | Primary PDF; `24b83c789a89f25aebffb3cbe4ae5ca29edd0075acc072de093d140770630847` |
| Faltings (1986), Finiteness theorems for abelian varieties over number fields | Section 6, Theorem 7 and its deduction, printed pp.25–26. Printed p.25 also visually inspected. | Primary English translation PDF; `2ba4feaa1484ad531e7929fd5a0324a312a3b66bb09dbf424ebaccd47c448cf6` |

Harari–Stix's Propositions 1.1–1.2, Lemmas 1.3–1.4 and Theorem 2.1 were opened for the preceding fixed-family consequence; that source check is recorded in `REFEREE_fixed_pair_and_obstructions_stage2.md` and `SOURCE_VERIFICATION_STAGE2.tsv`. Further comparison with Stix's proper section-space compactness statement (2010 preprint, Proposition 8, pp.6–7, and Deligne's appendix, pp.32–33) supports attributing the compactness and ramification method as known. No priority claim is based on failure to find an identical formulation.

Primary online locators are <https://arxiv.org/abs/math/0206203>, <https://www.jmilne.org/math/CourseNotes/ANT.pdf>, and <https://www-fourier.univ-grenoble-alpes.fr/~lefourns/contenu/Zywina/Faltings.pdf>. Source copies stay outside the deliverable. The exact existing representations, fresh opened scopes and earlier hashes are distinguished in `LITERATURE.tsv` and `SOURCE_VERIFICATION_STAGE2.tsv`.

## Independent targeted review and build

Reviewer `/root/review_s6_45_aut` read both complete scratch proofs and returned PASS without a mathematical correction. Its reviewed hashes were `72a766472f3bb3d472cdb6ad81e95d9d34bc395e4221fbdab3d144d8ee7f896c` for the compact-family V2 proof and `8b624df431ae495e7761a534313cca906c670e6b4569ec14243749e6ccc66b75` for the rational-pair proof. The first remains frozen in scratch. The sole subsequent explanatory addition states explicitly that p not dividing exp(Q) implies p not dividing |Q|, exactly the reviewer’s suggested clarification. The rational-pair proof was inserted unchanged. This check is an additional independent targeted review after proof exposure; it is not statement-first and does not certify external theorem proofs independently.

The parent coordinator was notified of both candidate additions before integration. At the original 11:04 UTC completion, no separate parent literal-proof check was claimed; the later acceptance is recorded in the dated closeout addendum below. A different worker also froze an additional statement-first reconstruction of the earlier fixed-family corollary; its independent file and exposure record are referenced by event `P01-S2-FIXED-PAIR-ADDITIONAL-BLIND`, without being read or assimilated as this author's work.

Two pdfLaTeX passes from the actual paper directory produced 90 pages; the final pass has no warnings, overfull boxes, undefined references or duplicate labels. The first pass had the expected new-reference warnings, resolved by the second pass. All eight changed pages 83–90 were rendered with Poppler and individually visually inspected; page 82 was rechecked as well. Those actual renderings also match the individually inspected preview images. Pages 1–82 have identical extracted text to the preceding 87-page version. The build, image scope and preservation facts are recorded separately; successful compilation is not treated as mathematical proof verification.

## Coordinator acceptance at final closeout

**Check performed 3 December 2026 at 14:03 UTC; recorded at 14:08 UTC.** GPT-6 Astra (OpenAI), ChatGPT Pro mode, coordinator `/root`, read the literal final inserted statements and complete proofs, main-source lines 4680–5030, and returned **PASS** for both `prop-sel-compact-family-tests` and `cor-sel-compact-rational-pairs`. This is a new targeted reading of the final 90-page version, separate from the earlier reviewer02 checks and from the original application proofs.

The coordinator checked the local ordinary-centre topology, finite images in discrete power quotients, arithmetic spreading and the unramified action outside the fixed exceptional set, exponent-divisible contact and tame elimination, finite semidirect homomorphisms via Hermite finiteness, closed feasible loci and compactness. The arithmetic-action condition is already explicit in the final proof. The coordinator also checked the fourth-power Faltings fibres and the Hausdorff/compact separation argument, with the conclusion restricted to rational-point section images. No manuscript change was requested.

The accepted source SHA-256 is `a3b4ac05c22431231786621a1c57bbd8e9e32033a9b721a9686b772f16b2ba1d`; the PDF SHA-256 is `b263dc66973137cbf9a4c796d47553ef5f36c292bed1f60fa0a0df78313ca9c6`. Both were reverified at closeout and match the build and visual records. The remaining compact-family existence premise is not asserted.

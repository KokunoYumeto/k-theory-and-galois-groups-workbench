# Review — E_IA_00_GT2

Model: GPT-6 Astra Pro (OpenAI); separate mode and effort setting not exposed by the runtime. 2 December 2026.

**Post the complete corrected text in next_version/.** All three main theorems and all six corollaries survive the full review. Two assertions in the final remark required correction: the Soulé-character formula uses exponential coefficients b rather than raw Magnus coefficients B, and the cited literature does not prove the blanket statement about every irregular prime. The revision gives the exact coordinate formula and restricts the odd-prime comment to the documented weight12 congruence at691. Its14-page PDF has been compiled and every page visually inspected.

## Main mathematical decisions

Theorem A's free pro-2 product presentation, for every multiplier5 modulo8, is correct. The integral Hall-basis induction, weighted Magnus injection for the convergent infinite basis, and abstract commutator-kernel calculation pass. The invariant-character proof handles the split free quotient without assuming infinite-rank Hopficity. The pro-2 property is now established before its first use, citing the exact Frattini-automorphism theorem.

Theorem B correctly identifies the group with Gal(Q(2)/Q). Good reduction supplies an unramified outer pro-2 action; the proved injection into Out is exactly what permits the arithmetic factorization. The two independent quadratic characters give the arithmetic generators. The known Markshaitis presentation is credited at its original theorem, while the new identification with this particular action is retained.

Theorem C's saturated integral lattice, free generators and exact coefficient ideal are correct in all weights. Every even factorial-weighted moment has valuation1. The multiplier recursion then gives exactly2r−2−v2(r), and proper brackets have zero depth one, proving the whole image ideal. Mahler's known theorem now supplies the measure construction through a short continuous-duality specialization.

The stronger full-multiplier tower and arbitrary-target pronilpotent corollaries are retained with their qualifications. The former uses both A and B for the abelian intersection field; the latter needs its stated factorization through the pronilpotent action. The abelian-variety proof imports the known heavenly criterion and retains its field-tower specialization. Genuine shadows remain distinct from arbitrary charming shadows.

## Corrected proofs and source scope

Falk–Randell supplies lower-central splitting and torsion-freeness, not the extra completed augmentation-algebra assertion. A separately checked Magnus-normal-form/PBW specialization now proves that assertion, and an exact primary locator supplies the cyclic/four-strand pentagon conversion.

The Soulé normalization is derived from the original Ihara and IKY conventions at the prime2. The inverse-series ending-letter decomposition gives psi^ab=1+T B_g(S) moduloT². In exponential coordinates this yields kappa_m=(2^(m−1)−1)(m−1)! b_(g,m−1); on the mth filtration step b_(g,m−1)=d_m. IKY's sign convention gives beta_m=−(m−1)!d_m. These formulas prove the claimed dyadic factorial ideal and the free basis for every choice of Soulé elements.

The B/b correction is substantive: raw coefficients mix weights. For example B4=kappa5/360+11kappa3/72 for a multiplier-one Galois element. Exact symbolic substitution checks the conversion through degree7. The universal irregular-prime assertion is narrowed because the opened general Sharifi result invokes Greenberg; the specific691 congruence is documented. Neither correction changes A, B, C or any corollary.

Complete step-by-step arguments are in math/AUDIT.md, root_checks/LOCAL_PROOF_AUDIT.md and computations_review/TARGETED_LEADING_DEPTH_CHECK.md. Every new proof and correction received a separate-instance check before insertion, with exact proposal hashes. All proof checks are accurately labelled targeted checks after reading the proofs.

## Reproduced computations

The exact degree7 series suite checks the symbolic degree-two hexagon and degree-three parity identities,320 complete monomial-pair leading-bracket cases,27 free-group-word parity fixtures and1176 jet-basis cases. Formal tangential-automorphism fixtures are not represented as constructed GT elements.

The Lie computation includes all four defining equations, including cabling. It reproduces primitive depth coefficients1,2,−16,144 in weights3,5,7,9 and the characteristic-two dimensions1,0,1,0,1,1,1,1,2 through weight11, with recursive/bracket spanning witnesses. The elementary degree-one pentagon is checked directly; the matrix implementation starts at degree2.

The bracket-lattice indices in weights8,10,12 are1,1,691. In weight12 the integral Lyndon ambient space has dimension335. The18,190-row retained exact matrix has rank333 modulo1,000,003. Two independent bracket witnesses satisfy every coefficient of the full pentagon exactly, so their rational span is the full two-dimensional kernel. Their Smith factors are1 and691; the gcd of all maximal minors is691. Thus the index is proved in the saturated integral kernel.

The implementation received a separate full code read, a rederivation of its evaluator/rank/index logic and a separate full execution. Every mathematical output and uncompressed matrix payload hash matches, excluding execution timings only. The coordinate script also has a separate code read and byte-identical replay. The portable bundle contains all three programs, exact outputs and matrices, dependencies, actual receipts, a separately reviewed runner and its manifest. The relocated quick check reruns series/depth only and does not claim a third full Lie run.

## Coverage, provenance and limitations

All four named CHANGES rows and34 verdict rows are decided. All21 numbered items, including the three custom main theorems, all11 proof environments and18 total proof/argument groups are covered. All11 diff hunks are mapped to decisions.

The source ledger has33 resolved rows. Willwacher's strengthened recursion is credited precisely, inspected versions and locators are pinned, and the supplied prior saturation/full-arithmetic-image result is cited by its exact catalogue identifier. No RH/GRH hypothesis is needed for the present argument.

Original Anderson–Ihara and Ihara–Matsumoto full texts remained inaccessible. Their historical credit is retained while opened exact primary formulations carry the operative imports. The partly accessible Ihara1994 chapter has an explicit ICM supplement. Rasmussen's original PDF was read through the web service at the exact theorems; no local-byte hash is invented where download failed.

The historical Claude programs and fixture lists were not identified in the inspected workbench snapshot. Their supplied attribution is preserved as historical reporting, and the current explicit reproductions are distinguished from it under decisionD009. No absent Pro source, original program or formal-checker replay is claimed recovered.

## Build and disposition

Final source SHA256: a12b43f424841b308c087b571752c62381cdce469b62368e9bf983f38e17e301.

Final14-page PDF SHA256: 1fc8a4c2f4b70f49b58501e464b71cd41dae1881a90128c81f2d34c68b80c7f2.

All pages were visually inspected. No citation or reference is unresolved and no text is clipped. Three underfull bibliography paragraphs are benign. The title, CC0 dedication and all ten original URLs are preserved.

post the text in `next_version/`

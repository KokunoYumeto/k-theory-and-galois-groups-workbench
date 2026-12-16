> Historical scope: this report covers the 64-statement, 87-page fixed-family follow-up. The later 66-statement, 90-page additions are reviewed separately in `REFEREE_compact_family_stage2.md`; none of their checks is attributed retrospectively to this report.

# Follow-up referee: obstruction theorem and one fixed family

3 December 2026. GPT-6 Astra (OpenAI), ChatGPT Pro mode; reviewer `/root/review_charp`.

## Scope and exposure

The earlier complete Paper01 referee remains attached to its exact 63-statement source SHA-256 `4646a189ca4e891586fb1fb356d272f0f9cd9043aeb74f2178f7c5f43c4957c` and 86-page PDF SHA-256 `11c1c23aaaf94528a61df3f90d116f441f56392781f9cbaed4f841b7df097c5c`. This follow-up adds one known consequence with a complete proof; it does not retroactively enlarge that earlier review. `BUILD_STAGE2_BEFORE_FIXED_PAIR.json` preserves the old build. All 63 earlier numbered statement environments remain unchanged.

Before opening Paper01 proofs, I read the statement-only packet and required definitions, then reconstructed the Bernoulli-branch obstruction theorem using the published Weibel and McCallum–Sharifi interfaces and Kellner's lifting theorem. The exact frozen record is `../../REVIEWS/SEL01_CHARP_STATEMENT_FIRST/BLIND_ATTEMPT_FROZEN.md`, SHA-256 `241beed5f3c8a24d9392a44ccead2fc8b1ad69eaf71a6f080faf236a21521a64`. It preserves the stopping points for the other assertions: the finite quotient fibre-product and abelian alignment were reconstructed, but not the full pointed-cover matching induction; the infinite-support finite-depth and all-prime constructions were not independently completed before exposure. These are partial blind attempts, not passes of those entire theorems.

## Reconstructed obstruction and exposed comparison

The frozen reconstruction derives a cyclic integral obstruction group of the exact Bernoulli order, lifts the nonzero cyclotomic cup, and identifies a primitive one-Y Hall coordinate. It proves injectivity from the restricted global Galois group into the full group with compact integral coefficients by inertia equivariance, separates the adjacent integral weights, verifies local vanishing and finite-exponent invisibility, and obtains unbounded order from a nonsingular irregular branch. The external arithmetic results remain stated inputs. A fresh finite matrix calculation and Bernoulli controls are preserved in `blind_arithmetic_control.py` and `BLIND_ARITHMETIC_CONTROL.json`; no external Magma computation is claimed to have been rerun.

After freezing that record, I read the complete decisive finite quotient construction and obstruction/finite-depth arguments in the pre-addition main source, approximately lines 2450–2935 and 3780–4686. The review checked the common pointed cover and its distinguished connected component, abelian field intersection, good-reduction point counting, compatible local paths, and passage to the full joined local classes. It checked the integral cup order, adjacent-weight splitting, the variable-exponent shell contraction, the finite-depth induction with integral coefficients, the later finite detector, and the all-prime real/dyadic clauses. No gap was found at these scopes. These later checks are exposed targeted review, not a second statement-first reconstruction.

## Fixed-family consequence

The addition is Corollary 22.4, permanent label `cor-sel-fixed-pair-finite-tests`. For one fixed completed ordinary pair and its same local point sections at every place, a full section exists if and only if every finite geometric quotient admits a section with those local classes; equivalently each joined finite-geometric/full-abelian quotient does. Any cofinal family suffices. No separate compatibility premise is necessary.

This is an application of an established descent principle, explicitly credited to Harari and Stix. I freshly read their Propositions 1.1–1.2, Lemmas 1.3–1.4, and Theorem 2.1 in the primary arXiv:1005.1302v2 source, author pp.4–11. Their local family need not be integral outside finitely many places. The primary supplied TeX representation is hashed in `SOURCE_VERIFICATION_STAGE2.tsv`; no external source text is copied into the deliverable.

The complete application proof fixes a reference rational-point section, twists any finite cocycle by one locally matching cocycle, and makes the twisted finite action trivial over a finite Galois extension. Local triviality kills the resulting homomorphism on every decomposition group; Chebotarev kills it globally. Thus the literal cocycle fibre is finite. Nonempty finite fibres over the directed quotient system have a compatible inverse limit without surjective transition maps. Characteristic finite-index subgroups are cofinal because the geometric group is topologically finitely generated. Compact geometric conjugator sets retain the specified local point classes in the full limit. Finally local-to-global injectivity of the completed rational multiplicative group, including the real sign at even exponent, recovers the prescribed completed pair.

The root instance read the entire inserted statement and proof independently as a targeted reviewer and passed all these steps. It requested the explicit cofinal-characteristic-subgroup sentence, which is included. This is recorded as targeted review, not independent discovery of a new theorem.

## Remaining gate and validation

The smaller remaining finite-test gate is the existence of one infinitely supported ordinary completed pair with nonempty locally matching fibres for every finite geometric quotient. The existing constructions choose the pair after the finite test or depth and do not supply that premise. General Legendre finite ramification and recognition remain open at their previously stated scopes.

The final two pdfLaTeX passes produced 87 pages with no warnings, overfull/underfull boxes, undefined references or duplicate labels. All six pages changed relative to the reviewed86-page PDF, pages 82–87, were rendered through Poppler and individually visually inspected. The new statement/proof, open-question paragraph, method note and reflowed bibliography have no observed clipping, overlap or unresolved reference. `FIXED_PAIR_STAGE2.diff`, `BUILD_STAGE2_BEFORE_COMPACT_FAMILY.json`, and `VISUAL_FIXED_PAIR_STAGE2.json` identify that exact historical deliverable.

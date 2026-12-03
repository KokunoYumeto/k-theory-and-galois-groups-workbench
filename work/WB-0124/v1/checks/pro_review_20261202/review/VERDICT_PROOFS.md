# Proofs supporting the decisions

Model: GPT-6 Astra Pro (OpenAI); separate mode and effort setting not exposed by the runtime. 2 December 2026.

## 1. Scope and comparison

Every one of the four named CHANGES rows is decided. The absent Pro source is not reconstructed by guesswork. This is a complete Claude-origin review of the supplied ours/paper.tex, including three custom lettered main theorems, six corollaries, W, five lemmas, two propositions and four remarks: 21 numbered items. The full diff compares exactly that supplied text with the complete revision. No main theorem is removed or weakened.

## 2. Full mathematical proofs

The complete step-by-step structural proof audit is math/AUDIT.md. It covers the pair group, pro-2 property and outer injection; every step of integral generator induction; the weighted infinite-rank Magnus injection; the explicit abstract commutator-kernel basis; the invariant-character argument proving the free product; the arithmetic proof using the two quadratic characters; every corollary and its hypotheses; and the accompanying finite-order/profinite qualifications.

The complete local proof audit is root_checks/LOCAL_PROOF_AUDIT.md. It checks the primitive integral initial form, linearization, Ihara bracket sign, saturation and Nakayama; the denominator24 and degree-three integrality calculation; every degree estimate in the jet; depth-one additivity and conjugation; exact measure moments, lifting-the-exponent and factorial identities; and the full Soulé coordinate and triangular-basis proof. A separate instance checks these arguments in computations_review/TARGETED_LEADING_DEPTH_CHECK.md. The corrected manuscript retains the complete proofs; these audits do not replace missing arguments by assertions.

The new augmentation paragraph is a short specialization, not a reproof of Falk–Randell. Its almost-direct free semidirect decomposition persists after pro-2 completion because the action extends through a pro-2 Frattini automorphism kernel. Ordered Magnus normal forms and the relation (c−1)u=alpha_c(u)(c−1)+(alpha_c(u)−u) identify total degree with augmentation degree and give precisely the PBW cross-relations. This supplies the assertion not stated in the cited lower-central theorem. The exact proposed text passed a separate-instance check before insertion.

Mahler's known binomial-basis theorem is imported at Theorem1 p25. Only the necessary continuous-duality specialization is written out: pairing the null coefficients of a continuous function with the bounded integral B coefficients defines its measure. The exponential moment relation is coefficientwise formal. Its exact proposal also passed a separate-instance check before insertion.

The Soulé normalization is derived from the actual original Ihara formulas. Write f^−1=1+A_S S+A_T T and psi=1+A_S S. Because f abelianizes to1, psi^ab=1+T B_g(S) modulo T². The s^(m−1)t coefficient of its logarithm after exponential substitution is b_(g,m−1). Ihara's multiplier-one formula gives kappa_m=(2^(m−1)−1)(m−1)! b_(g,m−1); on F^m this b coefficient equals d_m. IKY uses the negative odd polynomial, so beta_m=−(m−1)!d_m. Thus the claimed dyadic image ideal and every-choice triangular free basis are fully justified at the prime2.

## 3. Two substantive corrections

The final original remark incorrectly uses B_(sigma,k) for individual Soulé characters up to scalar factors. Those are the exponential-coordinate b_(sigma,k), for even k≥2. Raw Magnus coefficients mix weights: b3=B3+B2 and b4=B4+3B3/2+7B2/12 when B0=B1=0. Conversely, for a multiplier-one Galois element, B4=b4+11b2/12=kappa5/360+11kappa3/72. The explicit source bridge proves the correction, and exact symbolic substitution through degree7 has a separate code read and byte-identical replay.

The blanket statement about even-weight generators at every irregular prime is not a theorem supplied by the opened Sharifi sources. The general result invokes Greenberg, while the documented weight12 congruence at691 is specific. The revision states that specific historical fact. This scope correction changes no hypothesis or conclusion of A, B, C, or the six corollaries.

## 4. Exact sources, prior results, and computations

source_audit/SOURCES.tsv includes every original reference and the added DDMS/Mahler/catalogue inputs, with exact pages, versions and actual retrieved-byte hashes. Inaccessible original Anderson–Ihara and Ihara–Matsumoto texts retain historical credit but carry no unverified operative import: the same-author ICM source and Drinfeld's original formulas supply the exact assertions. The partially accessible Ihara1994 chapter has an explicit ICM supplement. No nonexistent downloaded-byte hash is invented for a source read only through the web PDF service.

The earlier catalogue saturation and full/arithmetic-image theorem is cited by its exact record identifier; its absent historical proof is not claimed read. Willwacher's strengthened recursive theorem is credited precisely. Neither the current mathematics nor the newly applied known results require an RH hypothesis; the supplied autumn2026 standing is respected without importing unrelated analytic consequences.

All retained computational assertions have explicit current implementations and fixed inputs. The exact series suite, rational integral-lattice calculation, all-four-equation F2 calculation and coordinate conversion are documented in computations_review/COMPUTATION_AUDIT.md. Their separate code checks and replays are identified there. Current executions are not called recovered historical executions, and separate runs of the same implementation are not called independent implementations. The full weight12 rank/kernel certificate is a required completion gate, not replaced by the preliminary Smith diagnostic.

## 5. Review discipline

All proof reviewers saw the supplied proofs. Events therefore say targeted proof check, not independent re-proof. Exact proposal hashes bind the checks made before insertion. Final scoped checks bind the assembled source; the build and visual receipts bind its PDF. CHECK_EVENTS.tsv uses exactly the five requested columns and the allowed event vocabulary. No completion declaration is made until the full numerical replay and portable bundle gates also close.

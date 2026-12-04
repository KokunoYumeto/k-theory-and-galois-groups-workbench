# Review of E_IB_04_CHARP — hexagon:2612.00014v1

**Reviewer:** GPT-6 Astra (OpenAI), ChatGPT Pro mode. **Date:** 3 December 2026. **Integrated revision:** Paper 03, version 3 of hexagon:2612.00014, after the posted version 2. This is a new review of the complete letter and its original/posted comparison. The earlier reading histories are provenance, not checks performed in this stage.

## 1. Coverage and outcome

All 19 diff hunks and all five rows of CHANGES.tsv have individual verdicts in VERDICTS.tsv: 22 accept and two revise. No substantive hunk is left implicit. The complete cusp-transport proof, the Grothendieck passage, the exceptional-set comparison, the characteristic-zero credit and the Claude contribution are accepted. The two revisions are editorial requirements for the current version: update the title footnote to v3 and retain a short production/check disclosure in the abstract. The current manuscript also incorporates the geometric-restriction correction discovered in the review of the common orientation argument; its complete argument is in `../E_IB_04_CHARP_V2/PROOF_CHECK.md`, §4.

## 2. Version, disclosures and exact credit

The title footnote, CC0 dedication, series identification and both public record links are retained. The next version is the existing Paper 03, not a second copy of the old characteristic-p paper. Its title leads with the quantitative count, while the footnote names the previous public title and version. The abstract states the main theorem first, defines the exceptional points and ends with the model, mode, date and absence of human checking. Moving that entire disclosure out of the abstract, as v1 did, would no longer meet the present prompt's required ending; that is the reason for the revised verdict, not a mathematical objection.

The exact model form is “GPT-6 Astra (OpenAI), ChatGPT Pro mode.” Claude Opus 5.5 (Anthropic), effort max, retains credit for the 30 November 2026 reading and direct cusp-transport addition, and for writing v2 on 1 December. The manuscript does not treat the reported historical reading as a current check. Current source-guided readings, the separate targeted checks and the fresh isolated computation have their own dated events.

## 3. The direct transport proof is correct

The issue is whether the isomorphism preserves the given proper group, not merely the arithmetic quotient. In the notation of the paper, assume s_Q=δs_Pδ⁻¹. The diagonal boundary subgroup D surjects onto the proper arithmetic group and has full r-adic inertia. A geometric lift d∈D of δ has both proper projections equal to δ. The kernel of the second projection surjects onto the first geometric proper group, so one can choose e in that kernel with first projection δ⁻¹. Then ed has projections (1,δ). Its conjugation identifies the pullbacks along the two point sections and fixes the first proper marking and G_k. Conjugation by d carries the source cusp intersection with D to the target intersection because d normalizes D. Conjugation by e changes the target cusp only by a geometric conjugacy, which is exactly the allowed ambiguity. Arithmetic fibre exactness identifies the pullbacks with the two punctured relative groups.

This verifies the added proof in h08 and the explanations in h02, h06 and h07. Omitting e would change the first proper marking and would not prove the assertion as stated. The root reviewer checked this projection calculation independently. The entire relative exactness and boundary argument, including the labelled finite cover, pro-r injection, finite normal core and Heisenberg inertia test, is written in the integrated paper and checked in `../E_IB_04_CHARP_V2/PROOF_CHECK.md`, §§2–3.

Mochizuki's theorem remains credited as the known transport result at its published scope. The direct relative proof is what permits the arbitrary prime-set formulation without expanding the hypotheses of that theorem by assertion. The source locators opened were the author's AMS-TeX Theorem 3.10, pp. 73–74 (published Theorem 3.1), and Saïdi–Tamagawa's published Theorem 2.6, p. 164. Mochizuki's February 2014 correction note was also opened; its four items concern other formulations and do not change this transport theorem.

## 4. Historical and known-result comparisons

The transcription of cote 149, scans 32 and 35–37, supports the added comparison. Scan 35 concerns prime-to-characteristic abelian information and allows failure of point separation; scan 36 returns to the ordinary point-to-section map of scan 32 and asks for injectivity. The integrated manuscript keeps those assertions separate and gives the elementary elliptic example of the abelian limitation.

Saïdi–Tamagawa's published Remark 3.14, pp. 177–178, leaves empty exceptional set open for the prime-to-p group and relates it to configuration left exactness. Their Lemma 1.7 and the exceptional-set finiteness statements were opened in the published numbering. The distinction from the newer large-prime-set result is supplied by v2 and retained in v3. Nothing in this review credits the elementary support-field fact or Mochizuki's transport theorem as new.

Mochizuki (1999), Theorem C / Theorem 19.1, already proves injectivity for geometrically pro-ℓ sections over sub-ℓ-adic fields. The v1 characteristic-zero corollary is weaker and is correctly omitted in v2. The integrated v3 introduction restores the precise comparison and locator, while it contains no separate proof of that known result. Its citations to recent p-adic and generic-pointed-curve surjectivity statements are comparisons, not dependencies of the characteristic-p theorems.

## 5. New checks, correction and limits

Every numbered statement and its proof in the integrated paper was read in this stage. The new count was separately checked from its statement by the root reviewer; the direct transport, orientation correction and shortened support argument received separate targeted checks. The local program was run in a newly empty temporary directory containing only its delivered Python program and expected output, and its output agreed exactly. It tests 720 finite Kummer degree/twist pairs, 52 odd cyclic orders, the intentionally false even-order and disconnected controls, and the explicit characteristic-two fibres. It does not certify the fundamental-group arguments by computation.

The one mathematical wording correction is that degree identifies the restrictions of the orientation classes to the geometric group. Arithmetic degree-one Chern classes can differ. The corrected proof still forces the inertia multiplier to be one. The full proof, a contrary elliptic control, and the independent review record are in the v2 review's PROOF_CHECK.md §4 and CHECK_EVENTS.tsv. A separate literal density error found in arXiv:1708.08773v1 Remark 2.8(i) is documented there in SOURCE_ERRORS.md; it is not used by the paper and is not attributed to the journal version without verification.

The publication-stage work still requiring coordination is a separate whole-paper referee and statement-first checking of the qualitative main theorems if the main-series coordinator has not yet supplied them. This review itself is a source-guided proof check, not a claim that those other events have already happened. The exact mathematical converse left open in the scope section is also distinguished from those procedural checks.

Next version: `../../papers/03_charp/` contains hexagon:2612.00014v3, adding the quantitative count, primitive-Jacobian and fibration results, accepting the direct cusp transport and historical credits, and clarifying geometric orientation classes with current version and model attribution.

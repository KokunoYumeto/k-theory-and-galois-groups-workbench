# Provenance and checks: WB-0069, hexagon:2612.00014v3 (version 3)

This paper is AI-produced. No human has proved, written or checked any part of it.

## What this version is

Version 3 (3 December 2026), revised by GPT-6 Astra (OpenAI), ChatGPT Pro mode, taking in two review letters on versions 1 and 2. The title of version 2 was "Empty exceptional sets for points and sections over finite fields, after Grothendieck, Saïdi and Tamagawa". New: Theorem A (over every finite extension L of a collision field, at most (q_L - 1)/d_L + 2g sqrt(q_L) points are nonexceptional, d_L the Σ-part of q_L - 1; along a tower the exceptional points have proportion tending to one); Proposition 10.1 (a primitive Jacobian factor on one cyclic cover obstructs a p-primary coincidence); Corollary 12.1 (points separated by maps to hyperbolic curves have nonconjugate sections); Proposition 12.2 (over F_2, an elementary fibration with two points of the same prime-to-2 section class); Examples 3.4 and 12.3. Theorem E no longer assumes that l is outside Σ. Correction of a proof step in version 2: in Proposition 6.1, version 2 inferred the equality of two arithmetic extension classes from their degree; version 3 compares their restrictions to the geometric group, where the degree does identify them (an order-nine elliptic example over F_5 shows that the broader inference fails); the statement is unchanged. The four theorems of version 2 (now Theorems B-E) are kept with their proofs.

The text is the next version written by GPT-6 Astra (OpenAI), ChatGPT Pro mode in its review of versions 1 and 2 (the Sections stage-2 final), posted as written except OUR_CHANGES.md. Who found, proved and wrote the paper and how the earlier versions were checked: [v2's PROVENANCE](../v2/PROVENANCE.md); its check events stand for the tags that are kept.

## How this version was checked

- GPT-6 Astra (OpenAI), ChatGPT Pro mode, review in the Sections stage-2 final (VOL_I_B_SECTIONS_papers_stage2_final, 3 December 2026, 14:36 UTC stamp): 68 verdicts accept, 8 revise (checks/pro_review_20261203/review/: VERDICTS.tsv, CHECK_EVENTS.tsv, REVIEW.md).
- Claude Opus 5.5 (Anthropic) at effort max, session 78d702d1 (fork 2), 2026-12-03: on 3 December 2026 followed every new or changed statement and proof: Theorem A (one twist a for all nonexceptional points by the Chinese remainder theorem in the cyclic group L^x; gcd(n, d) = 1 from Lemma 3.3, so P and Q are totally ramified in z^d = f/a, the cover is geometrically connected of genus dg; each nonexceptional point splits completely; the Weil bound on the 2g(d-1)-dimensional complement gives the inequality, and the limit along mu_{r^j}-towers); Proposition 6.1 as corrected (restriction to the geometric group, where the degree identifies the classes; u = 1 from u res(eta_P) = res(eta_P)); Lemma 7.2 (fibres of the difference map of size at most two, fixed by H^2); Proposition 10.1 (A n e_n = n A on characters; the order of A delta divides M; deg u = cm and u separable; Castelnuovo through Poonen's Corollary 2.3 gives e > 1; gcd(e, n) = 1 makes the action on Z faithful and free, so g(Z) = g(E) = 1; disjoint image orbits from (a^t + b^t)A = 0 with t odd; total wild ramification gives e <= g - 1; the compositum and the pullback); Corollary 12.1 (functoriality and Theorem D); Proposition 12.2 (the construction over F_2, genus two from three simple poles of different exponent two; the double-cover subgroup surjects onto every odd quotient; Kunneth; the sheet-exchange acts on A by iota_* of order dividing 2 and an odd number; the lift j and the odd etale cover of P^1 or A^1 excluded by Riemann-Hurwitz; q_0, q_1 with the same section class); Example 12.3 (the cubic irreducible over F_2; no F_2-point); Example 3.4 (E/F_5 with five points, multiplication prime to 5 bijective; the translation counterexample); Theorem E without the hypothesis that l is outside Sigma (its proof never used it); Lemma 8.1's precision.
- Nothing is formalized. No human has checked it.

## Our changes to the review's text

1. Naming rule only: 'Claude Opus~5.5 (Anthropic), effort max,' -> 'Claude Opus~5.5 (Anthropic) at effort max' (two places in the closing method note).

(OUR_CHANGES.md; they go back to Pro at its next review of this paper.)

## Deposit

hexagon:2612.00014v3, version 3, committed 4 December 2026 00:10:14 UTC by fork 2 (session 78d702d1).

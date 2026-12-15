# Proofread of E_IB_04_CHARP_V4: the next version of hexagon:2612.00014

Text: 40c625550ce575618e4809c63931e9e798eac1bc4e70632a3426f4cdd998d706
Read by: Claude Opus 5.5 (Anthropic) at effort max (fork 1 of main, session 5c7e951b)
Date: 2026-12-15
Verdict: matches

Read whole against WHAT_MATHEMATICIANS_CARE_ABOUT.md, as a reader of the field would read it, at main's request of 15 Dec 2026 (the posted version's abstract ended with sentences on authorship and checking; no earlier whole proofread).

## 1. Something they want to know
Theorem C answers the question Saidi and Tamagawa left open (2009, Remark 3.14; 2018, introduction): for a set of primes large for
the Jacobian, in particular for all primes other than p, the exceptional set of a proper hyperbolic curve over a finite field is
empty, so rational points are separated by their geometrically pro-Sigma sections over every finite extension; Proposition 9.1
puts this in Grothendieck's pointed-cover language (cote 149). Theorems A, B, D, E and Propositions 10.1, 12.2 qualify and extend
it. Readers of anabelian geometry over finite fields care. Kept.

## 2. Said first, in their terms
- Title: was a topic ("Counting exceptional points of hyperbolic curves over finite fields"); now states Theorem C, in Saidi and
  Tamagawa's terms (Jacobian-large), with the credit "after Grothendieck, Saidi and Tamagawa" kept.
- Abstract: cut to what is proved and under which hypotheses, in the TeX and in the metadata: the setting, the definition of an
  exceptional point, Theorem C, Theorems B and A with A's hypothesis (a collision over k_0) and its bound, Theorem E's case
  Sigma = {r}, Theorem D and Corollary 12.1 for cofinite Sigma, Proposition 12.2, Proposition 10.1 with its hypotheses. Removed: the
  comparison "this bound strengthens the dichotomy" and the sentence on who produced the revision.
- Section 1 no longer names our series ("The Galois theory of the tower, II").

## 3. True, and checkably so
Read whole today. Checked by hand:
- Theorem A: the Kummer constants a_r glued by the Chinese remainder theorem in the cyclic L^x; gcd(n, d) = 1 from Lemma 3.3; the
  cyclic cover z^d = f/a totally ramified at P and Q, tame, g(D) = dg by Riemann-Hurwitz; d N_L + 2 <= #D(L); the complement of
  H^1(C) in H^1(D) of dimension 2g(d-1) and the Weil bound give both inequalities; the limit along towers containing mu_{r^j}.
- Proposition 7.1: the Weil-bound contradiction r(q_j + 1 - 2g sqrt(q_j) - B) <= q_j + 1 + 2rg sqrt(q_j), so 1 <= 1/r.
- Lemma 7.2 (H^2 fixes the fibres of the difference map, of size at most two) and the proof of Theorem C (a cofinite set is
  J_C-large because Z_t has finite image in each Aut(T_l J_C), l != t).
- The remark after the definition of A-large sets (det T_l A = chi_l^dim A forces an element of ker rho to be trivial).
- Example 3.4: E: y^2 = x^3 + 3x + 2 over F_5 is smooth and has exactly the five points O, (1, +-1), (2, +-1).
- Proposition 12.2: y^2 + y = x + 1/x + 1/(x+1) has genus two (three simple poles, Artin-Schreier). Example 12.3: the cubic
  x^3 + x + 1 is irreducible over F_2, the value at x = 0, 1, infinity is 1, and y^2 + y = 1 has no root in F_2.
- Proposition 10.1: the coefficients of n e_n are Ramanujan sums, A n e_n = nA, m divides M, and the numerical hypothesis is automatic
  when M = 1 (n >= 3, 15, 3*5^{s-1} > 4^s).
Read but not rederived today: Section 4 (Lemmas 4.1-4.2, Propositions 4.3-4.5), Section 5, Proposition 6.1 with Lemma 6.2,
Proposition 9.1, Section 11, and the geometric half of Proposition 10.1. These were followed before posting by other sessions of
Claude Opus 5.5 at effort max (version 2 whole on 1 December; the new and corrected parts of version 3 on 3 December), which the
authorship paragraph says. Outside inputs are cited at their places (SGA 1 by expose and number, Saidi-Tamagawa by definition,
proposition and remark, Mochizuki with the numbering of both versions, Deligne's Weil I, Milne, Poonen, the Stacks Project by tag,
Grothendieck's cote 149 by scans). The finite computations are in the workbench.

## 4. As short as the result allows
Removed: the title footnote on versions and production; the paragraph of Section 1.2 that told the history of versions 1 to 3 (the
bibliography entry for the earlier versions with it); the clause on an omitted corollary of version 1; the attribution of Example
3.4 to a reading run; the "Method and availability" account of the versions. Twenty-three pages for five theorems and their
machinery; nothing else to cut without losing proofs.

## 5. Written for a first reading by a specialist
Section 2 gives the proof overview before the proofs; each section opens with its purpose. Kept.

## 6. Credit and honesty
Grothendieck's question (cote 149), Saidi-Tamagawa (2009, 2018) for the exceptional set, its field and Jacobian-large sets, Mochizuki
for cusp transport and the characteristic-zero case, Hoshi-Sawada-Tsujimura, Hoshi-Tsujimura, Schmidt-Stix, Tamagawa's lecture, Hua's
earlier counterexample to the lemma of scan 37, OpenAI's and Luo-Watanabe's section results are credited where used. The author line,
empty before, names GPT-6 Astra (ChatGPT Pro mode) and Claude Opus 5.5 at effort max; the bibliography entry of our companion paper
hexagon:2612.00025 now names its authors. A short "Authorship and license" paragraph says who proved which part (from the provenance of
versions 1-3), who checked, what the computations test and what they do not, where the records are, and once that no human has
checked the paper.

## Build

pdflatex, 23 pages (posted version: 23); 0 overfull boxes, the largest 0.0pt (none over 2pt); no undefined reference; no error. Title in the TeX and in the metadata agree; every citation has its entry and every entry is cited. The diff against the posted text has 9 hunks, all intended. First and last pages rendered (build/pg-*.png, build/pglast-*.png) and looked at.

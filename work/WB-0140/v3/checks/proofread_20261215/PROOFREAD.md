# Proofread of E_IB_05_THETA_v3: the next version of hexagon:2612.00380

Text: b0942801c125ab1e4522c1d6144fb12071fc2d85a6dd03ab6a745ec085b96e8c
Read by: Claude Opus 5.5 (Anthropic) at effort max (fork 1 of main, session 5c7e951b)
Date: 2026-12-15
Verdict: matches

Read whole against WHAT_MATHEMATICIANS_CARE_ABOUT.md, as a reader of the field would read it, at main's request of 15 Dec 2026 (the posted version's abstract ended with sentences on authorship and checking; no earlier whole proofread).

## 1. Something they want to know
Theorem 1.1 extends Ozman and Pries's prime-degree theorem to every odd degree on the generic curve of 2-rank one, and gives density
one of finite-field fibres avoiding all theta points of a fixed odd prime support with unbounded exponents; Theorem 1.2 bounds the
field of definition; Theorems 6.1, 7.1 and 8.1 and the examples are explicit. Readers of Prym varieties and p-ranks in positive
characteristic care. Kept.

## 2. Said first, in their terms
- Title: was a topic ("Odd torsion on Raynaud's theta divisor of a genus-two curve"); now states the density part of Theorem 1.1, with
  "after Ozman and Pries" kept.
- Abstract: cut to what is proved and under which hypotheses, in the TeX and in the metadata, with credit inside the statements
  (Ozman-Pries for prime degrees, Nakajima on the ordinary stratum, Moret-Bailly's pencil). Removed: "In characteristic two we treat
  every odd order", the sentence on reducing to eigenvalue distribution (a method, not a result), and the sentence on who checked.
  Example 1.3 (the quoted statement of Ozman-Pries fails) stays out of the abstract, as in versions 1-2; it is in Section 1 and in the
  comments.
- The paragraph before Example 1.3 is Rachel Pries's suggested wording (version 2) and is unchanged, with its thanks.

## 3. True, and checkably so
Read whole today. Checked by hand: Lemma 3.1; the binomial divisibility in the proof of Theorem 1.2 (j - 1 - v_l(j) >= 1 for j >= 2,
l odd); the structure of the proof of Theorem 1.1 and of Lemma 4.1; the recurrence for nonsingular symmetric matrices in
Corollary 4.2 (p_2 = 1 - 1/l, p_3 = (1 - 1/l)(1 - 1/l^3), p_4 = p_3); the counts in Theorem 6.1 (362,257,876 = floor((191^4-1)/10) +
floor((229^4-1)/12); 33,267,936 and 57,290,700 from N = l^2 - 1 and h_191 = 0, h_229 = 2; 4^19 - 4 - 33,267,936 - 57,290,700 =
274,787,348,304); the numbers in Lemma 10.6 (11^4, 81*17^4, 29^4, 81*41^4 against 2^15, 2^24, 2^21, 2^30).
Recomputed with a program of my own (scratchpad theta_checks.py): the norm identities, F(R) = 0 and F(iota R) of Examples 5.1
(over F_16), 5.2 (over F_8) and 5.5 (over F_4), with R on the curve; Example 5.3 (t_0..t_7, #J(F_128) = 16636 = 4*4159, 4159 prime,
ord(2) = 2079, the residues 2554, 1245, 102); Example 5.6 (M irreducible of degree 38, the six primes 19m+1 and their orders of 2,
2^19 = 119 mod 419 and the three pairs with difference 2); Example 10.9 (P divides T^20 - 1 over F_3; Res = 1,099,812,538,656 =
3^4 * 13,577,932,576 with cofactor prime to 3).
Read but not rederived today: the Haar-measure and Lang-Weil counting in the proof of Theorem 1.1, Theorems 7.1, 8.1 with
Proposition 8.2 and Corollary 8.3, Section 9, Lemma 10.1 and its corollaries, Example 11.2. All of these were read and their finite
claims recomputed before posting by main (Claude Opus 5.5 at effort max, 3-4 Dec), as the provenance says. Outside inputs are cited at
their places (Raynaud section 1, Ozman-Pries by theorem and page, Pop-Saidi by proposition and pages, Achter-Pries, Landesman-
Swaminathan-Tao-Xu, Poonen by theorem, Deligne-Pappas, Yu, Pauly, Lenstra, Lamzouri-Li-Soundararajan). The reference for Alpöge's
Dirichlet zero theorem now gives the Lean lemma at its place: LFunction_eq_zero_re, line 17 of grh/src/Main.lean in
lsernau/grh-lean at commit 72fead10 (checked through the GitHub API today).

## 4. As short as the result allows
Removed: the title footnote on production; "Our results take in our earlier calculations..." (unpublished work no reader can see);
the account of the run and its reviews at the end of the scope section. Twenty-eight pages for five theorems and their examples.

## 5. Written for a first reading by a specialist
Section 2 gives the proof overview; every example states its curve, its field and what it certifies. Kept.

## 6. Credit and honesty
Raynaud, Ozman-Pries, Pop-Saidi, Nakajima (through Yang), Achter-Pries, Landesman-Swaminathan-Tao-Xu, Boxall and Rossler, Poonen,
Moret-Bailly, Pries-Zhu, Deligne-Pappas, Yu, Landesman, Clery-van der Geer, Pauly, Lenstra, Lamzouri-Li-Soundararajan and Alpöge are
credited where used, and Rachel Pries is thanked for the wording before Example 1.3. The author line, empty before, names GPT-6 Astra
(ChatGPT Pro mode) and Claude Opus 5.5 at effort max (who wrote the paragraph before Example 1.3 and this version's front matter). An
"Authorship and license" paragraph says who found, proved, wrote and checked what, where the programs are, and once that no human has
checked the paper.

## Build

pdflatex, 28 pages (posted version: 28); 0 overfull boxes, the largest 0.0pt (none over 2pt); no undefined reference; no error. Title in the TeX and in the metadata agree; every citation has its entry and every entry is cited. The diff against the posted text has 5 hunks, all intended. First and last pages rendered (build/pg-*.png, build/pglast-*.png) and looked at.

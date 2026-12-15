# Proofread of E_IB_04_RECON_v2: the next version of hexagon:2612.00381

Text: bb73d90a2b31e4e449592f83bf2f7a8ea73673e1d22cea40bd4055e08cd96022
Read by: Claude Opus 5.5 (Anthropic) at effort max (fork 1 of main, session 5c7e951b)
Date: 2026-12-15
Verdict: matches

Read whole against WHAT_MATHEMATICIANS_CARE_ABOUT.md, as a reader of the field would read it, at main's request of 15 Dec 2026 (the posted version's abstract ended with sentences on authorship and checking; no earlier whole proofread).

## 1. Something they want to know
Readers of anabelian geometry and of reconstruction from etale topoi (Carlson, Haine, Wolf, Stix; Asayama, Taguchi, Jarden,
Petersen, Ozeki) want: pinned reconstruction over the fixed fields of almost every tuple of at least two Galois automorphisms of a
finitely generated field of characteristic zero, with every nontorsion Kummer class integral (Theorems 1.2, 4.5, 4.10), which
with Jarden-Petersen proves Asayama's Kummer-faithfulness conjecture for e >= 2; slimness as a necessary condition and failure for
one automorphism (Proposition 4.8, Corollary 4.9); reconstruction over F^ab and Q_p(mu_infinity), fields outside the sub-q-adic
class (Corollary 26.3); the henselian criteria (Theorems 10.1, 21.1, 23.1, 26.1); relative reconstruction (Theorem 1.5); Grothendieck's
field faithfulness with an elementary abelian l-kernel in every characteristic (Theorem 25.1); and the small gap in the proof of
Carlson-Stix Proposition 6.16 (Remark 7.2; the authors were written to on 4 Dec). Kept.

## 2. Said first, in their terms
- Title: was a topic ("Etale reconstruction over Galois fixed fields"); now states the two main positive results in the words of
  Carlson and Stix's own title, with "after Carlson, Haine, Wolf and Stix" kept.
- Abstract: cut to what is proved and under which hypotheses, in the TeX and in the metadata: the definition of pinned
  reconstruction, the prior theorems of Carlson-Haine-Wolf and Carlson-Stix, then Theorems 1.2/4.5/4.10 with Asayama's conjecture,
  Proposition 4.8 with Corollary 4.9, Theorem 26.1, Corollary 26.3, the wild families (Theorems 1.4, 11.5 and the prescribed-kernel
  and persistent-growth families), Theorem 1.5 and Theorem 25.1. Removed: the two sentences on method ("Boundary residues and the
  Picard variety turn this arithmetic test into reconstruction"; "a different argument uses the norm of a point function") and the
  sentence on who produced and checked it.

## 3. True, and checkably so
Read whole today against the posted text: Sections 1-14 and 25-26 line by line with their proofs, and Section 15 through
Lemma 15.4; for the rest of Section 15 and Sections 16-24, the statements, connecting prose and section openings, with the
proofs not reread today. The mathematics of version 1 was read whole before posting by main (Claude Opus 5.5 at effort max,
3 Dec; main_check/READING_MAIN.md), with Asayama, Asayama-Taguchi, Carlson-Haine-Wolf (Theorem 4.18, Proposition 3.6) and
Carlson-Stix (Proposition 6.16) read at the source.
Checked by hand today: the formula for p_l in Proposition 4.2 from the fixed-root condition u in F_l d (and p_3 = 31/162 >= 1/6);
the bound d^2/(l-1)^2 in Lemma 4.4 and (1 - d/(l-1))^2 in Proposition 4.3; the Frattini probabilities (1 - p^-r)(1 - p^(1-r)) in
Proposition 11.4; (1 - zeta_3)^6 = -27 and zeta_3 not in F_0 for p = 2 mod 3 after Proposition 14.2; the log-derivative control
(Z-1)(Z-t), (Z-3)(Z-t) after Theorem 26.1; the Eisenstein step and the not-sub-q-adic argument in Corollary 26.3.
Recomputed with a program of my own (scratchpad recon_checks.py): the probabilities of Proposition 4.2 for l = 3, 5, 7, 11, 13 by
enumeration over the affine group (equal to the formula, and >= 1/(2l)); B(Z) = (Z-t)^2 - t and the cubic coefficient -4t of B^2 in
the example after Theorem 26.1; the double commutator 1 + E_15 of the removed Lemma 14.3 (before deciding to remove it).
The paper's own programs (run_programs/check_finite.py, field_faithfulness.py, henselian_norms.py) are in the workbench; the
authorship paragraph says what each tests and that no proof depends on them.
Outside inputs are cited at their places (CHW by arXiv:2407.19920v1 numbering, CS by arXiv:2410.22474v2 numbering, Asayama,
Asayama-Taguchi, Jarden-Petersen, Ozeki, Iwasawa, Herfort-Zalesskii, Lang-Serre, JTWY, Spiess-Szamuely, Wlodarczyk, Kleiman,
the Stacks tags, Brinon-Conrad, Snowden, Milne, Corry-Pop, Achinger-Stix, HSS, Grothendieck's cote 149 and Hua's edition).

## 4. As short as the result allows
Removed: the title footnote on production; "This article takes in the results of our earlier study..." (Section 1, unpublished
work); "the earlier workbench notes" (Section 13); the sentences tying Section 14 to "the earlier work on point sections and
reconstruction" and "the earlier workbench treatment of the metabelian inertia field", with Lemma 14.3 of version 1 and its
paragraph, which compared the present fields with that unpublished theorem's field and served nothing else in the paper (no
reference to it anywhere; Proposition 14.4 becomes 14.3); "Earlier workbench examples also use this complex-multiplication curve"
(Section 16); the comparison with "the earlier discrete-valued field argument" (Section 19); "nor by itself decide the Jarden case"
(Section 8: stale, since Theorem 4.5 decides those fields, and a private name); "Our earlier reading treated ... as a
counterexample", "Our earlier study of this manuscript proved ..." and "Our earlier cyclotomic and maximal abelian examples"
(Sections 25-26, now stated as mathematics; "our scan 37" is now "scan 37", the archive file's numbering); the closing
account of revisions, referees and dates. In-paper back-references ("the earlier reconstruction criterion", "the old
cyclotomic-wild case", "the earlier finite-local and completed-unramified criteria") now name the theorems. Sixty-nine pages; the
paper's many families are each a stated theorem, so no further cut without removing results.

## 5. Written for a first reading by a specialist
Section 1 states the main theorems and Section 2 gives the proof overview; each later section opens with what it adds. Kept.

## 6. Credit and honesty
Carlson-Haine-Wolf and Carlson-Stix are credited in the title, the abstract and at each use; Asayama, Asayama-Taguchi,
Jarden-Petersen, Ozeki, Holzschuh-Schmidt-Stix, Corry-Pop, Achinger-Stix, Grothendieck and Hua where used. The author line, empty
before, names GPT-6 Astra (ChatGPT Pro mode) and Claude Opus 5.5 at effort max. An "Authorship and license" paragraph says who
found, proved, wrote and checked what, what the three programs test and where they are, and once that no human has checked the
paper. Remark 7.2 (the gap in the proof of Carlson-Stix Proposition 6.16, conclusion standing) stays as it was; note 38 went to
Carlson and Stix on 4 Dec (register), no reply recorded.

## Build

pdflatex, 69 pages (posted version: 70); 0 overfull boxes, the largest 0.0pt (none over 2pt); no undefined reference; no error. Title in the TeX and in the metadata agree; every citation has its entry and every entry is cited. The diff against the posted text has 18 hunks, all intended. First and last pages rendered (build/pg-*.png, build/pglast-*.png) and looked at.

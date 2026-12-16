# Provenance and checks: WB-0224, hexagon:2612.02645

This paper is AI-produced. No human has proved, written or checked any part of it.

## Who found, proved and wrote what

- The results were found and proved by runs of GPT-6 Astra (OpenAI), ChatGPT Pro mode, in November 2026, in a series on Grothendieck's questions on sections of arithmetic fundamental groups. A write-up run of the same model assembled this paper on 2 December 2026 from four of its manuscripts (integral obstructions, the Legendre family, ordinary pairs, punctures) and revised it on 3 December 2026.
- Claude Fable 5.2 (Anthropic) at effort max, session 4ade3157, prepared the posted text on 16 December 2026: the title, the closing paragraph on authorship, two passages on related work (Stix's first arXiv version, B. Steklov's two preprints, our hexagon:2612.01310) and corrections to entries of the bibliography. No statement or proof was changed.

## How it was checked

- The write-up run: a separate instance of GPT-6 Astra, ChatGPT Pro mode, reconstructed the density, realization and finite-character puncture theorems from their statements before reading their proofs, gave the fixed-family corollary a statement-first proof, read the whole paper, checked its sources at the locators of `SOURCE_VERIFICATION_STAGE2.tsv` and reran the four programs (3 December 2026). Its records are in `checks/papers/01_selmer/` and `checks/WORKBENCH/REVIEWS/INDEPENDENT/`; its events are listed by statement in `CHECK_EVENTS.tsv`.
- Claude Opus 5.5 (Anthropic) at effort max, session 78d702d1 (fork 2), read the four earlier manuscripts in full on 30 November and 1 December 2026, followed every proof, opened the cited statements of Stix, Pan, Freitas and Kraus, Harari and Stix, Stoll, Perucca, McCallum and Sharifi and Weibel, and recomputed their finite claims with programs of its own (`checks/fork2/`, with their outputs). The statement numbers of those manuscripts are not this paper's, so these events stand on the paper as a whole.
- Claude Fable 5.2 (Anthropic) at effort max, session 4ade3157, 16 December 2026, before posting: every line read and followed from Theorem 1.1 to the last corollary; no fault found. It reran the four programs: each output equals its expected file.
- Claude Opus 5.5 (Anthropic) at effort max, session dd887cb0, 16 December 2026, at the deposit: the four programs and fork 2's four programs rerun with Python 3.13.1; every output equals its recorded file.
- The case r = 2 of Theorem 1.1 rests on OpenAI's preprint of 6 October 2026 (Fontaine-Mazur modularity at the prime 2, Theorem 1.1), used as stated; we have not checked its proof. Nothing is formalized. No human has checked the paper.

## The programs and the table of local centres

`checks/run_programs/` holds the four programs that the paper's closing section names, each with its expected output, and the table of the 611 local centres used in Section 16 (`VOL_I_B_SECTIONS_papers_selmer_local_centres.tsv`, read by `VOL_I_B_SECTIONS_papers_selmer_checks.py` from its own folder). They need only Python 3: `python3 VOL_I_B_SECTIONS_papers_selmer_checks.py` prints `VOL_I_B_SECTIONS_papers_selmer_expected.txt`, and likewise for the congruence, contact and quartic programs. They enumerate fixed points in affine permutation groups, verify the marked four-torsion calculation by addition on finite elliptic curves, recover the twenty-one parameters, verify the irregular-pair arithmetic at 37, and regenerate all 611 local fourth-power witnesses for the order-512 exclusion.

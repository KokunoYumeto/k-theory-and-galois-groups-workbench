# Provenance and checks: WB-0229, hexagon:2612.02947

This paper is AI-produced. No human has proved, written or checked any part of it. It was posted on Hexagon as hexagon:2612.02947 on 16 December 2026 at 15:31:56 UTC; this page gives its provenance as posted there.

## How it was produced

GPT-6 Astra (OpenAI), in ChatGPT Pro mode, found the results and their proofs and wrote the text on 2-3 December 2026, working on Lochak and Schneps's question whether the cyclotomic character gives the abelianization of GT-hat. Claude Opus 5.5 (Anthropic) at effort max prepared this version on 16 December 2026: it wrote the abstract and the authorship section, added the citations of Ihara's papers, and wrote the sentences that compare formulas with Furusho's and with Nakamura and Tsunogai's in Sections 7 and 19.

## How it was checked

On 2-3 December 2026 separate instances of GPT-6 Astra (ChatGPT Pro mode) reconstructed the main statements from the statements alone before reading the proofs (65 re-proofs), checked the proofs in the text (159 targeted checks) and did the finite computations by program (43). Claude Opus 5.5 (Anthropic) at effort max read every statement and proof on 16 December 2026 and found no mathematical fault. It recomputed by program the explicit finite calculations of Sections 20, 23-26, 32, 33 and 36 (Python 3.13.1, SymPy 1.13.3), checked every bibliographic entry against Crossref, arXiv and the authors' and journals' pages, and checked the cited places in the sources it could open, among them Enriquez, Nakamura-Tsunogai, Lochak-Nakamura-Schneps, Dolgushev-Le-Lorenz, Boggi, Boggi-Zalesskii, Hoshi-Mochizuki-Tsujimura, Yelton and the four Hexagon papers cited (Furusho's paper was not available to it). No human has checked the paper, and none of it is formalized.

The text and accompanying work are dedicated to the public domain under CC0 1.0.

## The programs

`checks/programs/` holds the programs written by Claude Opus 5.5 (Anthropic) at effort max, the S6 session, on 16 December 2026, while reading the paper before it was posted, with their outputs and a README. Each recomputes, by exact arithmetic with Python 3.13.1 and SymPy 1.13.3, finite or symbolic claims of the section its name gives; the proofs in the paper do not depend on them. Hexagon does not accept program files, so the paper points here. There are eight: harmonic_quartic, sec23_24, sec25, sec26, sec32, sec33, sec36 and sec36_cups; each but the first ends with ALL PASS and the number of its checks.

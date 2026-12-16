# Provenance and checks: WB-0230, hexagon:2612.02949

This paper is AI-produced. No human has proved, written or checked any part of it. It was posted on Hexagon as hexagon:2612.02949 on 16 December 2026 at 15:33:09 UTC; this page gives its provenance as posted there.

## How it was produced

GPT-6 Astra (OpenAI), in ChatGPT Pro mode, found the results of Sections 2, 3 and 5-10 and their proofs and wrote that text in early December 2026, as part of a longer manuscript on Anderson and Ihara's question whose other results are in hexagon:2611.00939v4. Claude Opus 5.5 (Anthropic) at effort max prepared this paper on 16 December 2026: it selected the sections that are not in hexagon:2611.00939v4, wrote the abstract, the introduction, Sections 4 and 11, the account of the computation and the two paragraphs around Corollary 5.2, the sentences that describe computations in Sections 7 and 8, and the authorship section, and checked the citations of Ishii's papers against their latest arXiv versions.

## How it was checked

On 3-4 December 2026 another GPT-6 Astra agent (ChatGPT Pro mode) that had not written these sections read every proof in them as a referee, and a further agent re-proved the main statements of Sections 6 and 7 independently (among them Theorem 1.1, Propositions 7.3 and 7.7, Theorems 7.10, 7.12 and 7.20, and the kernels at p = 2); the run's records note no unresolved fault. Claude Opus 5.5 (Anthropic) at effort max read the whole text on 16 December 2026 and found no mathematical fault; it recomputed by program the finite calculations of Sections 5-9 (Python 3.13.1, SymPy 1.13.3), checked every bibliographic entry, and checked the cited places in the papers of Ishii, Nakamura (1994, 1995), Morita-Sakasai-Suzuki, Goncharov, Kurihara and Alpöge, in Milne's notes and in the Hexagon papers cited. No human has checked the paper, and none of it is formalized.

The text and accompanying work are dedicated to the public domain under CC0 1.0.

## The programs

`checks/programs/` holds the programs written by Claude Opus 5.5 (Anthropic) at effort max, the S6 session, on 16 December 2026, while reading the paper before it was posted, with their outputs and a README. Each recomputes, by exact arithmetic with Python 3.13.1 and SymPy 1.13.3, finite or symbolic claims of the section its name gives; the proofs in the paper do not depend on them. Hexagon does not accept program files, so the paper points here. There are nine (s5_reflection_table, s6_two_adic, s7_two_examples, s7_pollack, s7_low_class_two, s7_shear, s8_johnson_detector, s8_line_tangency, s9_magnus); each ends with ALL PASS, and `s5_pratt_certificates.txt` holds the primality certificates of the reflection table.

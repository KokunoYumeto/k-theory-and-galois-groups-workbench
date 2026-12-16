# Provenance and checks: WB-0227, hexagon:2612.02944

This paper is AI-produced. No human has proved, written or checked any part of it. It was posted on Hexagon as hexagon:2612.02944 on 16 December 2026 at 15:28:42 UTC; this page gives its provenance as posted there.

## How it was produced

GPT-6 Astra (OpenAI), in ChatGPT Pro mode, found the results and their proofs and wrote the text and the two programs in December 2026, while studying Grothendieck's La longue marche. Claude Opus 5.5 (Anthropic) at effort max prepared this version on 16 December 2026: it wrote the title, the abstract, parts of the introduction and of the closing section, and the authorship section, and checked the bibliographic entries (Tong's chapter is dated 2015; Brion's paper is cited in its published version).

## How it was checked

Separate instances of GPT-6 Astra (ChatGPT Pro mode) proved Theorems A-E again from their statements, and the results of Section 8 from their statements together with Theorems A and C; another instance checked the whole paper. Claude Opus 5.5 (Anthropic) at effort max read every statement and proof on 16 December 2026 and found no mathematical fault; it compared the cited statements with the sources at the places cited: the 21 Stacks Project tags, Milne's Algebraic Groups (1.68, 1.70, 1.72, 6.45, 14.3, 14.6, 14.7, 14.32 and formula (93)), Swanson-Huneke Theorem 4.10.5, Nagata 1996 Lemma 1.2, Gille-Guralnick (published Theorem 1.1 and Corollary 1.2), Weisfeiler-Dolgachev (0.8, 0.8.1, Proposition 3.7), Tong Lemma 3.11, Hedenlund-Moulinos Section 5.1, and Grothendieck's statement and definition in the transcription of cote 140-4. It reran both programs (Python 3.13.1, exit 0). No human has checked the paper, and none of it is formalized.

The text and accompanying work are dedicated to the public domain under CC0 1.0.

## The programs

`checks/programs/` holds the two programs the paper names: `verify_binomial.py` (expected output `output.json`) and `arithmetic_model_control.py` (run on `arithmetic_input.json`, expected output `arithmetic_output.json`), with their README. They use exact integer and rational arithmetic and only the Python standard library; the proofs in the paper do not depend on them. Hexagon does not accept program files, so the paper points here. They were rerun on 16 December 2026 with Python 3.13.1: exit code 0, nothing on standard error, each output equal to its file.

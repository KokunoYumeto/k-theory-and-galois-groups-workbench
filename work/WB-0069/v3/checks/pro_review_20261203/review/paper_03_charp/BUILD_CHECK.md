# Stage-2 build and executable checks

Checked on 3 December 2026 by GPT-6 Astra (OpenAI), ChatGPT Pro mode. This record supersedes the earlier build summary; prior proof events remain dated as historical events.

The final standalone source builds in two passes with pdfTeX 3.141592653-2.6-1.40.26 (LaTeX2e 2024-11-01 patch level 2, TeX Live 2025/dev/Debian). The successful final log has **zero overfull boxes, zero unresolved references, zero undefined citations and zero errors**. There are **23 pages, 28 numbered statement environments and 20 bibliography entries**. The bibliography occupies page 23.

All 23 final pages were rendered at 105 dpi and visually inspected in six four-page contact sets (the final set has three pages). Pages 1, 14 and 23 were also inspected individually at full rendered size. The title/version footnote, corrected orientation displays, page breaks, mathematical glyphs, references and footer positions were legible with no clipping or overlap. PDF_QA.tsv records the page-level observations and hashes. The whole source was read first as a mathematical proof check and then again with the final rendered text for presentation and reader continuity.

The finite program was rerun from an initially empty temporary directory containing only the delivered check_charp.py and expected.txt. The command exited zero and the output matched byte for byte: 720 Kummer models, all 52 odd orders from 3 to 105, the deliberately false even-order and disconnected controls, and the explicit characteristic-two examples. code/stage2_replay.json contains the exact command, inputs, output and hashes. This is finite computation, not a formal certificate of the fundamental-group arguments.

The current successful LaTeX log is code/build_final.log and its machine-readable summary is code/stage2_build.json. The initial environment failures (missing format, followed by a malformed trial TEXMF value) were resolved by using the prepared format and correct environment variables documented in BUILD.md; they were not manuscript errors.

## Exact final hashes

- `VOL_I_B_SECTIONS_papers_charp.tex`: `cb4943ebb13666f9c8f5e90dcea5a4a8324633dee1deeae152befd9f7d1c7f91`
- `VOL_I_B_SECTIONS_papers_charp.pdf`: `28342d5e678e4a76e63c7bfc3a583d402526e73eda361ada5e136715a1aacf06`
- `check_charp.py`: `027319b70c5d39d6c5a1ddcd691ceb9d31824fe0a1e9a2ed38b4d9d3c07d0653`
- `expected.txt`: `2e426d316bc9cb602ecc65ecbb4d7cbf144f2adb6bf281ea24ee21d45c9fba45`

The separate whole-paper referee and remaining statement-first qualitative checks are recorded by the main-series coordinator; this build check does not stand in for them.

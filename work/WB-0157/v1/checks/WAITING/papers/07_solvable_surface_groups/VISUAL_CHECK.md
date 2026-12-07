# Paper 07 — final PDF visual inspection

## Decision and identity

**Accepted for visual presentation:** every page of the final 17-page PDF was actually viewed, and no unresolved clipping, overlap, missing mathematical glyph, unwanted blank page, or disruptive page-break defect was found. This is a visual inspection result, not a further independent mathematical proof or a claim of formal verification.

- Checker: GPT-6 Astra Pro, agent `/root/cyclotomic_independent`; inherited effort setting not exposed.
- Date: 7 December 2026 (UTC).
- Final-page inspection completed by the independently read clock time **2026-12-07 00:49:18 UTC**; final source and PDF hashes were rechecked at that stage.
- Source: `posting_ready/AUDIT_GEOMETRY_PAPERS_20261206_07.tex`, 64,196 bytes.
- Source SHA-256: `f1083df83c4a6e06eb85324444483bad0dd1390efd5dc72e7de727a46ac807ff`.
- PDF: `posting_ready/AUDIT_GEOMETRY_PAPERS_20261206_07.pdf`, 430,454 bytes, 17 pages.
- PDF SHA-256: `3baa439cff62d7efb3cfd104b3c4374666f856682f94785bd9e824a6ee63c2ce`.

The associated source readability review is `READABILITY_REVIEW.md`, SHA-256 `d8b730318af498f4d7ad1eb3fab37585c1bf195b42573d2b636f168d9a60b140`. That separate report distinguishes the complete read of the earlier integration source from the targeted checks of subsequently disclosed changes.

## Actual method and coverage

The parent supplied 150-DPI rendered images of the final PDF in `/tmp/audit_geometry_render07_f108/page-01.png` through `page-17.png`. I opened and visually examined **each of these 17 final-page images** with the image-view tool. I checked the page as a whole and read the displays, margins, headings, footnote, page numbers, line wrapping, and transitions. Coverage was established by actual displayed images, not inferred from successful compilation, extracted text, or the absence of TeX warnings.

The final PDF was inspected afresh on all pages; no earlier-version page was substituted for a final-page view. One attempted batch for pages 10–12 returned a truncated tool result without visible images. That attempt was not counted: pages 10, 11, and 12 were subsequently reopened and actually viewed. The final successful view sequence covered pages 1–9, then 10–11, 12–13, 14–15, and 16–17.

For page 7, I also inspected a magnified crop rendered directly from the final PDF, `/tmp/paper07_visual_detail_page7top.png`, to resolve a possible question about the initial proof label. The crop visibly includes “Proof. We extend…”. Text extraction was used only as a locator for that detail; the final assessment of the label rests on the displayed crop.

The parent reported three successful TeX passes at 00:44:39–00:44:51 UTC, with no overfull boxes, undefined references, or rerun warnings. I did not perform those compilation passes. Their reported success is supplementary build evidence and is not the basis of the visual coverage claim.

## Page-by-page observations

| Page | Material actually viewed | Assessment |
|---|---|---|
| 1 | Two-line title, date, abstract, complete contents list, disclosure footnote, footer | The entire contents list, including section 7, now fits on this page. Its smaller type remains legible; dot leaders and page numbers align. The title, abstract, footnote rule, footnote text, and page number are separated cleanly. No clipping or overlap. |
| 2 | Section 1 opening, notation, closed derived-series display, surface presentation, Theorem 1.1, beginning of Theorem 1.2 | Section 1 begins at the top without an orphaned contents entry. Long group presentations fit the text width. Subscripts, powers, and closure notation are clear. Theorem 1.2's case display remains intact; its explanatory continuation on page 3 is readable. |
| 3 | Theorem 1.2 continuation, Theorem 1.3, source credit, automorphic-image paragraph, beginning of the literature discussion | The separating-curve theorem displays fit. The added automorphism-scope paragraph is plainly readable. No missing or colliding mathematical symbols; ordinary prose continues onto page 4. |
| 4 | Literature discussion, orientation comparisons, proof overview | Dense prose and citation links wrap within the margins. Accented names and terminology render correctly. The proof-overview heading is followed by body text. No stranded heading or overlap. |
| 5 | Proof-overview continuation, section 2, compact-intersection lemma and displays, statement of Lemma 2.2 | Intersections and inverse limits are legible. The complete statement of Lemma 2.2, including its closed-image qualification, fits above the footer; its proof begins on page 6. No clipping. |
| 6 | Proof of Lemma 2.2, Lemma 2.3, equation (1), section 3 opening, Lemma 3.1 statement | Equation (1) and its number are well separated. The section heading has following explanatory text and the translation-lemma statement. The statement ends cleanly above the footer; its proof follows on page 7. |
| 7 | Translation-lemma proof, Proposition 3.2 and module calculation | The corrected differential visibly places both handle terms inside `\sum_i` using brackets. The surface column, chain arrows, and quotient display fit. The initial proof label was additionally confirmed in the magnified crop. No unresolved label or glyph defect. |
| 8 | Lemma 3.3, section 4, Lemma 4.1 and class-two construction, start of the nonseparating theorem proof | Exterior powers, the alternating form, group law, and exponents are clear. The longer inverse expression wraps appropriately. The theorem proof starts with adequate body text. No collision or clipping. |
| 9 | Nonseparating induction, normalizers and slimness, Example 4.2, Proposition 4.3, section 4.1 opening | The wide compact-intersection equation fits. End-of-proof squares are placed cleanly. The separating-curves subsection has an explanatory paragraph beneath its heading; the contents page correctly points to page 9. |
| 10 | Lemma 4.4, complete-bipartite cover argument, beginning of the separating theorem proof and metabelian calculation | The graph subscript, class-two notation, and module equation are legible and fit their lines. The source-attribution transition is clear. The proof continues naturally onto page 11 without a split or clipped display. |
| 11 | Completion of the separating theorem, section 5, Theorem 5.1, Corollary 5.2, Proposition 5.3 and proof | The section heading fits the width. The free-basis and peripheral formulas have readable subscripts and exponents. The compact-intersection display and proof-ending squares are separated correctly. No overflow or ambiguity caused by layout. |
| 12 | Lemma 5.4 and proof, exceptional metabelian part of Theorem 1.2, start of the higher-depth argument | The boundary-class map and its diagonal-kernel description are clear. The proof's two-coordinate relation is legible. The final containment display has adequate clearance above the page number, and its explanatory sentence continues on page 13. |
| 13 | Completion of the boundary proof, finite matrix example, one-sided transporter corollary, section 6 opening | Matrix-unit formulas and transporter notation fit. The corollary's three-way equality is clear. Section 6 begins near the bottom with two lines of explanatory text; it is not a stranded heading. No overlap with the footer. |
| 14 | Proposition 6.1, formal Hilbert 90 definition, Proposition 6.2 and proof | The revised existential statement of the split embedding problem is legible. The reduction-map display and numbered equation (2) fit; the equation number does not collide with the formula. Exponents, bars, and orientation symbols render correctly. |
| 15 | Residual-twist subsection, Proposition 6.3, its proof and counterexample, beginning of subsection 6.2 | Cohomology displays and the character quotient are readable. Dense proof text stays inside the margins. The remaining-questions heading has several lines of body text beneath it. No broken glyph, clipping, or overlap. |
| 16 | Remaining-questions continuation, section 7 provenance and checks, beginning of references | The provenance paragraphs, model disclosure, computation limits, and adverse-control discussion are readable. The long workbench URL wraps within the margins. The References heading is followed by the complete first entry, rather than being left alone at the foot of the page. |
| 17 | Remaining bibliography entries | Author names, titles, accented text, volume/page data, and hyperlinks are legible. Long URLs wrap without protruding beyond the text block. The ordinary unused lower area of the final bibliography page is not an extra blank page. No overlap or cut-off final entry. |

## Earlier-version inspection and corrections

Before the final rebuild, I actually viewed pages 1–14 of the earlier PDF with SHA-256 `a826b534679dc86486cd4a7f20f58aec2cbb18c14e1b3f9d239b70fbf0c911d0`, associated with source `3fdd1590612048deeca94de70bcf38746ffa4551ab9ae454faf7b5c38b534150`. I stopped viewing that version when the parent requested a rebuild. I did not view that earlier version's pages 15–17 and make no whole-document acceptance claim for it.

Two findings from that earlier inspection were reported to the parent:

1. The last contents entry appeared alone at the top of page 2. The parent placed the contents in a locally smaller font and added the intended page break. Final pages 1–2 were actually viewed and confirm that the complete contents fits on page 1 and section 1 begins on page 2.
2. The first differential in Proposition 3.2 had an unbracketed sum, leaving the scope of the second handle term unclear. This was reported as a mathematical-notation correction, not merely a cosmetic change. The parent changed it to `d_1(v)=\sum_i\bigl((A_i-1)v_{a_i}+(B_i-1)v_{b_i}\bigr)`. The final source change was checked literally, and final page 7 was actually viewed and confirms the corrected summation scope.

The final source additionally contains the automorphic-image scope sentence checked in the separate readability review. Its placement and rendering were checked on final page 3. I did not edit the manuscript.

## Independence and preservation

This visual check occurred after the protected statement-only attempts and after permitted exposure to the integrated manuscript. It does not alter their historical independence or claim a new protected re-proof. The following original files were rehashed at the completion stage and remain byte-for-byte unchanged:

| Frozen record | SHA-256 |
|---|---|
| `INDEPENDENT_REPROOF.md` | `6173a1b3740523d2792461dc3a5518e70966c5d910e11864f57d554f05818b89` |
| `INDEPENDENT_FREEZE.json` | `c2b7670bdf1b6260e5a7f311eefa92e4daa851ccc0be721e45111f8fe509ab1d` |
| `record/SEPARATING_INDEPENDENT_REPROOF.md` | `6da379a6f81e412b6d246af6bd7e335670130041374022fd0a202a3f2921351b` |
| `record/SEPARATING_INDEPENDENT_FREEZE.json` | `ff66889ae516c0ac59b436cd78a62f3dcaeefa1bcb0c41cdcf15efbcea8ef0ac` |

No mathematical computation program was written or rerun for this visual inspection. Image rendering, viewing, page-count reading, and byte hashing are document-inspection utilities and provide no additional mathematical proof or numerical validation.

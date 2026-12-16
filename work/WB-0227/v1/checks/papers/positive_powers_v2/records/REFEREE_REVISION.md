# Bounded referee literature revision

Worker: GPT-6 Astra (OpenAI), ChatGPT Pro mode, `/root/positive_full_independent_fresh`; separate reasoning-effort setting not exposed; no human or proof-assistant verification. Date: 3 December 2026 UTC.

## Authorization, preserved baseline and exact delta

Root completed the source/proof reading, individual reading of all 32 original PDF pages, all 113 payload hashes, and a fresh two-input standalone build with exact all-page text/pixel equality. Root communicated mathematical PASS at the manuscript's exact scope, and requested two bounded literature comparisons before final acceptance. This revision implements that request. Final root acceptance of this editorial delta remains pending at the revised author freeze.

The immutable baseline remains `audits/positive_powers/generic_v2_author_handoff_20261203/`, frozen at 23:36:12 UTC. Its manifest SHA256 is `c74c97069c131633018a506b842c0d6ec3e3593b932e1760f6d925a63c3fe35f`. Its 32-page PDF SHA256 is `c07e32c82ec04cd3d3c2e0b64a3d24b9a3053aa38902438d5171ca9ec7a4ed51`. No file in that baseline, the v1 paper, or either independent freeze was edited.

Only `introduction.tex`, `references.tex`, and `closing.tex` changed among the twelve modular TeX inputs. `REFEREE_SOURCE_DELTA.diff` records the complete source delta. The introduction adds the final Gille–Guralnick specialization comparison and Tong's checked DVR-model comparison; the bibliography supplies the two exact references; the closing states the bounded primary access. The other nine source files, including every theorem statement and proof, are byte-identical. All six program/input/output files are byte-identical. No new mathematical scope, independent full-A claim, priority claim, or unexecuted test is added.

## New primary access and provenance

Own primary reading occurred after the authoritative start clock 23:47:35 UTC and before the authoritative clock 23:53:43 UTC. The source order was deliberate: machine-readable Gille–Guralnick arXiv v1 TeX first, then the final published PDF, then Tong's author PDF. These bytes had been fetched by root and remained outside `work/`; this worker performed no new web search in the revision phase. Root's complete separate access report was subsequently read at `audits/positive_powers/root_v2_review_20261203/ROOT_LITERATURE_REVIEW.md`.

| Source | Exact bytes and SHA256 | Own reading and allowed use |
|---|---|---|
| Gille–Guralnick arXiv:2211.09876v1 compressed source | 15,224 bytes; `029d20c6510ff49a61cec0279a7399984d6cea74623a7992ed7085284ef0a5a3` | Uncompressed author TeX read first: lines 1–235 and 390–665. This includes the separated v1 main statements and the earlier closure lemma. |
| Uncompressed author TeX | 48,676 bytes; `7243598c19368091db8a26fefa6613d07532e058945659a2dbb37a5751b84d66` | Same source reading; no claim to have read the complete preprint. |
| Gille–Guralnick final published PDF | 363,615 bytes, 16 pages; `352a4e51d02c1dbc03eeeddd45ffdbcb6b83b3197303235f11a88d89c4784943` | Physical pages 1–2 and 6–10 (printed 1154–1158), including final Theorem 1.1/Corollary 1.2 and the complete relevant Sections 3–4. Final scope, not the v1 scope, is cited. |
| Tong author PDF | 735,246 bytes, 52 pages; `8a4f03eebdfb7aa74e0b3c1ce6eb90bc3a2092e45f21819d618f81cd3c7fbdfd` | Complete author §3.4 on physical/printed pages 41–43, including Lemma 3.11 and the surrounding proposition/proof. Only the DVR lemma is used as a comparison. |

Primary URLs are `https://arxiv.org/abs/2211.09876v1`, `https://link.springer.com/content/pdf/10.1007/s00031-023-09802-7.pdf`, and `https://www.math.u-bordeaux.fr/~jtong/Recherche/Unipotent.pdf`. Raw primary files are in `external_source_cache/positive_v2_root_20261203/`, outside the work and stage payload. Root separately verified Tong's publisher bibliographic entry. No full final Tong journal/chapter text was read here.

### What the comparisons establish

Gille–Guralnick, *Unipotent Subgroups of Stabilizers*, Transformation Groups 28 (2023), 1149–1164, DOI `10.1007/s00031-023-09802-7`, final Theorem 1.1 and Corollary 1.2, concern the maximal dimension of smooth connected unipotent subgroups in geometric fibres. Their final theorem applies to all group schemes of finite presentation, without a separatedness or flatness hypothesis. Its upper-semicontinuity implies that, on an irreducible base, existence of such a subgroup of a given dimension at the geometric generic point propagates to the other geometric points. It does not track the prescribed section or extend the specified additive parameter of this paper. It is a literature comparison, not an additional proof dependency.

The final proof explicitly adds flatness in Lemma 3.3, whereas the earlier v1 lemma did not state that hypothesis; the final main theorem also removes the preprint's separation hypothesis. The final relevant argument uses flat closure and a quotient by the closure of the identity. This author record keeps those version distinctions; it neither reads the v1 statement as the final theorem nor infers an error in the final theorem.

Tong, *Unipotent groups over a discrete valuation ring (after Dolgachev–Weisfeiler)*, Panoramas et Synthèses 47 (2016), 173–225, author §3.4 Lemma 3.11, pp.41–42, proves that a smooth connected model of the generic additive group over a DVR is the additive group. This is another whole-model comparison and does not prescribe a section in an arbitrary target. Author Proposition 3.10 is stated for a normal base, but its displayed proof switches to a regular base and uses regularity. The manuscript therefore cites only the checked DVR lemma. It does not rely on the broader normal-base assertion, certify it, refute it, or make any final-journal error claim.

The earlier four-snippet exposure and the later two-snippet retention limitation remain exactly as recorded in the preserved independent and source-comparison freezes. This editorial phase does not erase or relabel either history. The generic reconstruction remained relative to the expressly granted full Theorem A; the manuscript prints its full proof but does not claim a newly independent reconstruction of it.

## Actual builds and page reading

The revised modular build and a new standalone build each completed three passes, producing 33-page PDFs of 526,403 bytes. The standalone directory `records/fresh_standalone_referee/` was observed empty before copying only `paper.tex` and `build.sh`. No network package installation was used. The build logs contain no overfull box and no unresolved reference/citation. `REFEREE_STANDALONE_EQUIVALENCE.json` records exact equality of extracted text and RGB pixels on each of all 33 pages, despite metadata-dependent PDF byte hashes.

Comparison against the 23:36 freeze's rendered pages gives pages 1–4 exactly unchanged. Pages 5–33 were each opened as an individual full-page image and inspected in this revision. The individual scope follows; none is inferred from a montage or a sampled page.

| Revised pages | Individual review |
|---|---|
| 5 | New Tong and Gille–Guralnick comparisons read for exact scope; citations, paragraph flow and start of proof overview clean. |
| 6 | Remaining proof overview; all equations, line endings and following page boundary clean. |
| 7 | Integer interpolation and start of uniqueness proof; displays and references clean. |
| 8 | Uniqueness/descent, finiteness examples and identity kernel; no clipped text. |
| 9 | Torsion compactness and bounded characteristic; formulas and transitions clean. |
| 10 | Finiteness control, field descent and Artinian section start clean. |
| 11 | Restriction of scalars and Artinian lifting; displays and proof endings clean. |
| 12 | Nonflat reduction control and denominator section start clean. |
| 13 | Denominator/module arguments and nonnormal control clean. |
| 14 | Saturated nilpotent filtration and primary local existence clean. |
| 15 | Translated charts, closed patching and Noetherian case clean. |
| 16 | End of Noetherian proof and integer localization; formula numbering clean. |
| 17 | Error correction, constant-term remark and approximation start clean. |
| 18 | Finite witnesses, arbitrary rational base and proof of Theorem A clean. |
| 19 | Generic section, field parameter lemma and DVR proof start clean. |
| 20 | Graph-closure flatness, ZMT and generic specialization; layout clean. |
| 21 | Exact rational extension and pointed domain dilation; layout clean. |
| 22 | Dilation attribution, arithmetic/global-component proofs and companions clean. |
| 23 | Exact arithmetic-power and non-qc binomial models; displays clean. |
| 24 | Remaining obstruction, cyclic and nonflat controls, reduced counterexample start clean. |
| 25 | Glued affine planes and elliptic variant; equations and page continuation clean. |
| 26 | Counterexample controls and filtered binomial construction; layout clean. |
| 27 | Binomial identities and local interpolation; formulas clean. |
| 28 | Gluing, group law and sharp exponent substitution; displays clean. |
| 29 | Optimality, torsion corollary and controls; table and formulas clean. |
| 30 | Residual hypotheses and original-notes discussion; scope unchanged and layout clean. |
| 31 | Original-notes conclusion and proof-provenance discussion; disclosures preserved. |
| 32 | Added primary-reading disclosure, CC0/workbench closing, references start; exact new Gille citation checked. |
| 33 | Remaining bibliography, exact Tong entry and final whitespace; URLs wrap without overflow. |

All affected pages passed this author reading. The mathematical reader/expert passes of the baseline remain applicable because the mathematical inputs are byte-identical; this is a bounded new literature/source check and reflow inspection, not a new whole-paper independent proof.

The two delivered control programs had already been freshly replayed by author and separately by root. They are unchanged, so they were not redundantly rerun in this bounded revision. `REFEREE_REVISION_AUDIT.json` records all six program/input/output hashes and the unchanged proof sources. Final root acceptance of this exact revised PDF and staging are the remaining integration steps.

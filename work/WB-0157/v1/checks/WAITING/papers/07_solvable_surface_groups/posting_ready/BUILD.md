# Reproducible build

Final source SHA-256: `f1083df83c4a6e06eb85324444483bad0dd1390efd5dc72e7de727a46ac807ff`.

Final PDF SHA-256: `3baa439cff62d7efb3cfd104b3c4374666f856682f94785bd9e824a6ee63c2ce`.

The 17-page PDF was built in three successful pdfLaTeX passes on 7 December 2026, 00:44:39–00:44:51 UTC. Final undefined-reference/citation and rerun warnings: **0**. Final overfull boxes: **0**, hence none above 2pt. Full process outputs are `build_pass_1.txt` through `build_pass_3.txt`; `BUILD_CHECK.json` records the exact source/PDF hashes and per-pass start times. Visual inspection is separately documented in `../VISUAL_CHECK.md`.

## Commands used

From this directory, the runtime used these environment variables and commands:

```bash
export TEXMF='{/usr/share/texlive/texmf-dist,/usr/share/texmf,/etc/texmf}'
export TEXMFVAR=/tmp/audit_geometry_tex
export TEXFORMATS=/tmp/audit_geometry_tex:
export TEXFONTMAPS=/tmp/audit_geometry_tex:
pdflatex -interaction=nonstopmode -halt-on-error AUDIT_GEOMETRY_PAPERS_20261206_07.tex
pdflatex -interaction=nonstopmode -halt-on-error AUDIT_GEOMETRY_PAPERS_20261206_07.tex
pdflatex -interaction=nonstopmode -halt-on-error AUDIT_GEOMETRY_PAPERS_20261206_07.tex
```

A normal TeX Live installation with formats and font maps already configured needs only the three pdflatex commands. This runtime had a pre-existing private pdflatex format and a deduplicated Latin Modern/AMS font map prepared during paper01's environment repair; no TeX package installation or network fetch was required for this paper. The article uses an embedded bibliography, so no BibTeX run is required. The source is standalone and has no external figure or input-file dependency.

Final rendering command for actual page inspection:

```bash
pdftoppm -png -r 150 AUDIT_GEOMETRY_PAPERS_20261206_07.pdf /tmp/audit_geometry_render07_f108/page
```

The rendered PNGs are reproducible temporary inspection files and are not part of the mathematical deliverable. No visual acceptance is inferred from a clean log.

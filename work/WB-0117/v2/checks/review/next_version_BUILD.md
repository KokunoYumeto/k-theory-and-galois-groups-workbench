# Build — Paper VIII

Main file: `paper.tex`. Engine: pdfTeX 1.40.26 (current PDF Producer metadata). The inherited record identifies pdfLaTeX; the TeX Live distribution string of that historical build is not retained in its surviving build note.

## Successful delivered build

The inherited page-check record states three successful pdfLaTeX passes, 37 pages, no unresolved references/citations and no overfull boxes, and gives the exact current PDF hash. Its page-inspection statement is inherited evidence, not a new inspection for this metadata task. Inherited 3 December 2026 edition evidence.

Record: [SER_CONNES_PAGE_CHECK.md](../checks/SER_CONNES_PAGE_CHECK.md).

Delivered PDF: `paper.pdf`; **37 pages**, 590,748 bytes.

SHA-256: `243bb599c2f8ce6588838e3dd162fc1075144fb2a3d50903f4c12fcef75fe69e`.

## Command and environment

The following reproduction command is preserved from the inherited BUILD.md; run it three times from this directory. The precise historical process environment is not retained, so no environment or command-line flags are inferred from a successful PDF.

```sh
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
```

Use a standard TeX Live installation with the packages below. The historical environment is unspecified; no new build was run for this metadata sheet.

## Material warnings

The inherited note records no unresolved references/citations and no overfull boxes. It does not retain a general warning inventory.

## Exact local input closure

Use the following sole TeX file. Bibliography entries are embedded in this closure; there is no separate BibTeX step or local figure dependency.

```
paper.tex
```

System TeX packages: `fontenc`, `inputenc`, `lmodern`, `microtype`, `amsmath`, `amssymb`, `amsthm`, `mathtools`, `booktabs`, `geometry`, `natbib`, `hyperref`, `url`.

Full file hashes and the metadata read/verification receipt are in [the 20-paper metadata manifest](../../../records/continuation_34/SER_CONNES_publication_metadata47.json). Input-closure SHA-256: `741e8e4f0e0b94cc0871cf08be1ac734609d49cd9ce1efc77a127d2915b6b657`; convention: source traversal order, project-relative path, tab, file SHA-256, newline.

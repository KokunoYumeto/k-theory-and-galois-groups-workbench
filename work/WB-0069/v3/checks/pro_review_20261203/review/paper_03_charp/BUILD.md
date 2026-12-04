# Rebuilding Paper 03

The manuscript is standalone: it embeds its bibliography and uses no external figures or local TeX inputs. The BibTeX file is a registration index, not an input to the build. The checked engine is pdfTeX 3.141592653-2.6-1.40.26, LaTeX2e 2024-11-01 patch level 2, TeX Live 2025/dev/Debian.

With a normally initialized TeX Live installation, run in this directory:

```sh
pdflatex -halt-on-error -interaction=nonstopmode VOL_I_B_SECTIONS_papers_charp.tex
pdflatex -halt-on-error -interaction=nonstopmode VOL_I_B_SECTIONS_papers_charp.tex
python3 code/check_charp.py > actual.txt
diff -u code/expected.txt actual.txt
```

Python uses only the standard library. The finite computations are not a formal verification of the fundamental-group theorems. `code/stage2_replay.json` records the successful run from a newly empty folder holding only `check_charp.py` and `expected.txt`.

## Format and font-map repair used in this environment

The installed binaries initially lacked a discoverable pdflatex format. The successful build reused the independently initialized format and map under `/tmp/tex_s6review` read-only. The main-series coordinator also prepared the equivalent `/tmp/vol_ib_stage2_tex`. To recreate an isolated root without installing anything, use:

```sh
export CHARP_TEX_ROOT=/tmp/charp_tex
export TEXMF='{/usr/share/texlive/texmf-dist,/usr/share/texmf,/etc/texmf}'
export TEXMFVAR="$CHARP_TEX_ROOT"
export TEXFORMATS="$CHARP_TEX_ROOT:"
export TEXFONTMAPS="$CHARP_TEX_ROOT:"
mkdir -p "$CHARP_TEX_ROOT"
cd "$CHARP_TEX_ROOT"
pdftex -ini -etex -interaction=nonstopmode -halt-on-error -jobname=pdflatex -progname=pdflatex pdflatex.ini
cat /usr/share/texmf/fonts/map/dvips/lm/lm.map /usr/share/texlive/texmf-dist/fonts/map/dvips/amsfonts/*.map | awk 'NF && $0 !~ /^%/ && !seen[$1]++' > pdftex.map
```

Return to this paper directory, keep the same environment variables and run the two pdflatex commands above. To use the prepared root instead, set CHARP_TEX_ROOT to `/tmp/vol_ib_stage2_tex` and export TEXMFVAR, TEXFORMATS and TEXFONTMAPS accordingly.

The PDF was rendered using `pdftoppm -r 105 -png`; all 23 final pages were inspected as raster images, with enlarged first-page and correction-page checks. BUILD_CHECK.md records exact hashes, references, overfull-box measurements and the inspection result. A normal build does not depend on the temporary rendering directory.

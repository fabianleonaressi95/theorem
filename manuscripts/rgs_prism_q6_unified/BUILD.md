# Build

## Requirements

- A LaTeX distribution with: `amsmath amssymb amsthm mathtools booktabs
  array enumitem microtype longtable tikz geometry hyperref url xcolor
  babel fontenc lmodern`
- `bibtex` for bibliography
- Python 3 with `sympy`, `numpy` (only for the audit scripts, not for
  compiling the PDF)

## Compile

```bash
cd manuscripts/rgs_prism_q6_unified
pdflatex main.tex
bibtex main
pdflatex main.tex
pdflatex main.tex
```

The document compiles standalone; all sections, appendices, the TikZ
figure and the bibliography are included from `main.tex`.

## Companion volumes

Each `volumes/tomoN/` is an independent `book` document:

```bash
cd volumes/tomoN
pdflatex main.tex   # repeat until stable (2 passes suffice)
```

Volumes I–VI map onto the article as follows: the article is the
focused research statement (Vesica → Q6 → three-phase EM → response
function); the volumes hold the extended foundations, combinatorial
spectra, gauge/FEEC development, phenomenology, registry of the 311
result cards, the solved/partially-solved open problems, and the
Sangaku/rare-source material.

## Audits / tests

```bash
python3 scripts/audit_unified_maxwell_bochner_tetrad.py
python3 -m unittest tests.test_unified_maxwell_bochner_tetrad
```

Other audits referenced in the traceability matrix live in
`audits/` and `scripts/` at the repository root and correspond to the
merged PRs #1039, #1043, #1044.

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

## Audits / tests

```bash
python3 scripts/audit_unified_maxwell_bochner_tetrad.py
python3 -m unittest tests.test_unified_maxwell_bochner_tetrad
```

Other audits referenced in the traceability matrix live in
`audits/` and `scripts/` at the repository root and correspond to the
merged PRs #1039, #1043, #1044.

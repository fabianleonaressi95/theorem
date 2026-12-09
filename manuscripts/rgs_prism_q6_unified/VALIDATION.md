# Validation report

## Environment

- OS: Linux, TeX Live (minimal install; TikZ stubbed locally for the
  compile check — the real `tikz.sty` is used on Overleaf/CI)
- Python 3.10, `sympy`, `numpy`
- Date: see git log of this branch

## Commands executed

```bash
pdflatex main.tex        # x3 with bibtex between passes
bibtex main
for t in 1 2 3 4 5 6; do (cd volumes/tomo$t && pdflatex main.tex); done
python3 scripts/audit_unified_maxwell_bochner_tetrad.py
python3 -m unittest tests.test_unified_maxwell_bochner_tetrad
```

## Results

- LaTeX: **0 errors, 0 undefined references/citations**, 24 pages PDF.
- Companion volumes `volumes/tomo1`–`tomo6`: all compile with
  **0 errors** — 23, 17, 17, 15, 14, 13 pages respectively.
  Volume VI (`tomo6`) was completed during this merge: its
  `main.tex` previously still pointed at Volume V chapters; it now
  inputs `cap1_sangaku.tex` + `cap2_special.tex` and is labelled
  Volume VI throughout.
  Worst remaining overfull box: 8pt (~3mm); all others <= 1.8pt.
  (The local compile used a minimal TikZ stub because `tikz.sty` is
  absent from the local TeXLive; on a full TeXLive/Overleaf the figure
  renders normally.)
- Audit `audit_unified_maxwell_bochner_tetrad.py`: all checks pass —
  Q2/Q3 cell counts and ranks, symmetric `Delta_1`, vanishing harmonic
  space, Clifford algebra, flat tetrad, covariance, De Aquino
  threshold `|xi*| = sqrt(5)/2`.
- Unit tests: **5/5 pass** (`tests/test_unified_maxwell_bochner_tetrad.py`).

## Tests not executed

- Long computational sweeps (e.g. full Q6 Hodge spectra, RGS-188D
  reductions) — out of scope; results are cited from merged PRs
  #1039/#1043/#1044 and prior certified audits.
- Overleaf compile — pending maintainer check.

## Residual issues

- The six-dimensional operator `L_6` is an *existence* construction;
  its constitutive matrices are not yet derived from discrete Maxwell
  equations (declared OPEN in the manuscript).
- GSR fine-structure-constant formula is NUMERICALLY close to CODATA but
  not derived; De Aquino relations are audited as identities/estimates,
  not physical derivations.
- Krist-All interpretation remains PARTIAL: counts verified, physical
  reading unproved.

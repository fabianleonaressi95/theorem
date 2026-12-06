# Unified RGS–PRISM–Q6 Monograph

A single scientific article formalizing the research programme linking
sacred/polyhedral geometry, quaternionic rotations, tetrad geometry,
discrete Hodge theory on the Q6 complex, and three-phase electromagnetism.

## Contents

- `main.tex` — master document (compiles standalone)
- `sections/` — 16 sections: introduction, Vesica Piscis, Krist-All,
  complex numbers, quaternions/Spin(3), tetrads, polyhedra, Q6,
  FEEC/Hodge, discrete Maxwell, three-phase EM, six-dimensional
  extension, response function, GSR, De Aquino, synthesis, open problems
- `appendices/` — theorem table and traceability matrix
  (result → definition → proof → script → epistemic status)
- `bibliography/references.bib` — verified bibliography
- `figures/phases.tikz` — TikZ figure (three-phase/Vesica diagram)
- `volumes/tomo1`–`tomo6` — the six-volume companion series covering
  the full programme: foundations (π→φ, Q(√5), quaternions/2I,
  spherical space forms, PSU two-sheet), combinatorics and spectra
  (hypercube Q_d, homology, discrete Hodge, exact spectra, spin
  glass), gauge theory and FEEC (lattice gauge, connections,
  Whitney forms, kernel exception, Nielsen–Ninomiia), physics and
  phenomenology (PRISM/RGS-188D, spin geometry, transport,
  Jitterbug, swimmers), registry/numerics/open problems, and
  Volume VI (Sangaku geometry + rare-source bibliography).
  Each volume is a standalone `book` document.
- `BUILD.md` — build instructions
- `VALIDATION.md` — environment, commands, test status

## Epistemic discipline

Every result carries a status tag: \EXACT{} (proved),
\EXACTCERT{} (exact symbolic certificate), \NUM{} (numerically verified),
\COND{} (conditional), \CAND{} (candidate), \OPEN{} (open).
Numerical agreement is never presented as a physical law.
See `appendices/traceability.tex` for the full matrix.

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
- `BUILD.md` — build instructions
- `VALIDATION.md` — environment, commands, test status

## Epistemic discipline

Every result carries a status tag: \EXACT{} (proved),
\EXACTCERT{} (exact symbolic certificate), \NUM{} (numerically verified),
\COND{} (conditional), \CAND{} (candidate), \OPEN{} (open).
Numerical agreement is never presented as a physical law.
See `appendices/traceability.tex` for the full matrix.

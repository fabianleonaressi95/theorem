# Takács model — formalization status

## Primary sources

1. Ferenc Takács, *A Version of Einstein's Equations Valid for the Entire Universe*,
   International Journal of Astronomy and Astrophysics 16 (2026), 235–253.
   DOI: [10.4236/ijaa.2026.163015](https://doi.org/10.4236/ijaa.2026.163015).
2. Ferenc Takács, *ToE; Derivation of Quantum Phenomena from the Theory of
   Spacetime Geometry; Metric Tension in a Subatomic Environment*,
   Journal of Modern Physics 17 (2026), 1245–1281.
   DOI: [10.4236/jmp.2026.1710055](https://doi.org/10.4236/jmp.2026.1710055).

## What is encoded

See `ScalarModel.lean`:

- `takacsLambda`: the IJAA scalar coupling
  `gamma * sqrt(K) + delta * sqrt(C²)`.
- `takacsSubatomicLambda`: the later JMP expression
  `(1/2) * sqrt(K) + sqrt(C²)`.
- `schwarzschildK`: the printed Schwarzschild Kretschmann expression.
- `deSitterK`: the printed de Sitter invariant relation.
- algebraic reductions when the Schwarzschild-vacuum identity `K = C²`
  is supplied as a hypothesis.

These are definitions and elementary algebraic theorems. They do not prove
that either field equation is a correct description of nature.

## Source discrepancy — deliberately unresolved

The IJAA paper gives the variable-coefficient ansatz
`Lambda(K,C²) = gamma sqrt(K) + delta sqrt(C²)` (Eq. 5), with a calibration
reported as approximately `gamma = 0.612` and `delta = 0.944` (Eqs. 7–9).
The later JMP paper's abstract and Eq. (1) instead display the fixed pair
`gamma = 1/2`, `delta = 1`. Its Eq. (3) introduces a further tensor-valued
operator with additional factors and a denominator. These are not treated as
the same model until the authorial relation between the formulations is
established.

## Formalization limitations and next proof obligations

- Lean's `Real.sqrt` is totalized. For a physical real-valued square-root
  interpretation, nonnegativity of both invariants must be explicit. In
  Lorentzian signature, a contracted tensor square is not automatically
  nonnegative in every convention or spacetime; the relevant assumptions
  and conventions must be stated.
- The scalar formulas do not encode units. The dimensional analysis must be
  formalized separately, preferably with quantities carrying dimensions.
- The tensor equation, action variation, Bianchi/conservation constraints,
  and the claimed trace-free projection are not yet formalized.
- The Schwarzschild identity `K = C²` is currently an input hypothesis to
  the algebraic reduction, not a theorem derived from a Schwarzschild metric.
- The numerical calibrations are source-reported estimates, not exact
  constants proved by Lean.

## Epistemic status

Current status: **definitions + elementary algebraic proofs**.
Not yet compiled with a pinned Lean/Mathlib toolchain in this repository.
No physical prediction or observational claim is certified by this module.

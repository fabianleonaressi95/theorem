# T339 — Robustness of the T338 continuation

## Question

Does the T338 witness-changing local continuation survive controlled changes in predictor step size and finite-difference Jacobian scale?

## Experiment

T339 reruns the complete five-step predictor/corrector audit from the same M_O sample at t=1/4 under five configurations:

| Case | Predictor step | Jacobian finite-difference epsilon |
|---|---:|---:|
| baseline | 1e-4 | 2e-6 |
| half step | 5e-5 | 2e-6 |
| double step | 2e-4 | 2e-6 |
| half Jacobian epsilon | 1e-4 | 1e-6 |
| double Jacobian epsilon | 1e-4 | 4e-6 |

Every run must independently retain 20 bodies, 24 revolute incidences and all 120 scalar constraints; return five corrected steps; retain effective numerical Jacobian rank 113; satisfy the final infinity-norm residual below 2e-9; and increase the T335 witness distance at every step by more than 1e-9, with total change above 1e-7.

The audit reports per-case residuals, minimum step increment, maximum Newton corrections and the observed effective ranks. A failed configuration fails the workflow rather than being silently omitted.

## Interpretation boundary

A PASS supports numerical stability of the T338 phenomenon across this finite parameter grid. It does not certify exact rank, analytic integrability, a global component statement, or a path from M_O to M_T. The rank threshold remains an effective numerical spectral-gap convention.

Epistemic status: NUMERIC_SENSITIVITY_AUDIT.

No Lean. No merge requested.

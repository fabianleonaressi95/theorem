# T338 — Integrated tangent continuation for the T335 witness

## Question

T337 found a nonzero projection of the T335 witness-distance gradient onto the numerical kernel of the full T323 Jacobian at generic sampled points. T338 asks whether one such infinitesimal direction can be integrated, at least locally, into nearby configurations satisfying all 120 nonlinear revolute constraints.

## Method

Starting at the M_O configuration with parameter t=1/4, the audit repeats five small continuation steps:

1. Build the central finite-difference Jacobian of the frozen T323 map F: SE(3)^20 -> R^120.
2. Compute the numerical kernel and project the gradient of the frozen T335 labelled hinge-point distance onto it.
3. Normalize that projected gradient and take a predictor step of size 10^-4.
4. Newton-correct the predicted configuration against all 120 T323 equations, with a pseudo-arclength phase condition along the predictor direction.
5. Check the corrected constraint residual and the actual change in the T335 distance.

The correction uses a minimum-norm least-squares solve. Six global SE(3) gauge directions remain, so this is a numerical local continuation, not a gauge-fixed global parametrization.

## Acceptance criteria

- 20 bodies and 24 revolute incidences;
- numerical Jacobian rank 113 at each tangent evaluation;
- every corrected configuration satisfies the full T323 map to infinity-norm residual below 2e-9;
- the T335 witness distance increases at every corrected step;
- total witness change exceeds 1e-7.

## Interpretation boundary

A PASS would provide a concrete finite sequence of nearby points on the numerically evaluated T323 constraint variety along which the T335 scalar changes. This is stronger than T337's infinitesimal diagnostic, but it remains local and numerical. It does **not** prove an exact analytic curve, global non-constancy on every component, or a path connecting M_O to M_T.

Epistemic status: NUMERIC_LOCAL_PREDICTOR_CORRECTOR_CONTINUATION.

No Lean. No merge.

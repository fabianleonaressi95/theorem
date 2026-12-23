# T329 — Singular-spectrum monitoring and gauge-quotient comparison with M_T

T329 extends T328 with two diagnostics:

1. Record the smallest retained singular value of the gauge-fixed 120×114
   Jacobian, a condition proxy, tangent alignment, and a finite-difference
   curvature proxy at every accepted continuation point.
2. Lift five interior M_T poses into the same frozen T323 variety, align their
   global SE(3) gauge to the M_O chart, and compute product-metric distances to
   every point on the finite bidirectional trace.

## Checks

- 20 accepted pseudo-arclength steps in each direction from M_O;
- residual, numerical rank and nullity at every accepted point;
- retained singular spectrum and tangent variation;
- five independent interior M_T lifts, with frozen-constraint residuals,
  local-frame alignment errors and numerical Jacobian ranks;
- nearest sampled trace point to each M_T lift after global SE(3)-gauge alignment.

The product metric on SE(3)^20 combines translation length and rotation angle
in the panel-side unit scale. A chart-coordinate distance is also reported as
a diagnostic, not as an invariant metric.

## Epistemic boundary

A passing run establishes only a finite numerical continuation and numerical
distances to sampled M_T configurations. Even a very small distance to a
finite trace is not a path certificate. The audit does not prove that the
continuation reaches M_T, that M_O and M_T lie in the same connected component,
or that no singular stratum occurs between sampled points.

Epistemic status: NUMERIC_FINITE_BIDIRECTIONAL_CONTINUATION_AND_SPECTRAL_MONITORING;
NUMERIC_GAUGE_QUOTIENT_M_T_PROXIMITY;
GLOBAL_M_O_TO_M_T_CONNECTIVITY_AND_SINGULAR_STRATA_OPEN.

Run:
python scripts/audits/t329_mt_distance_singular_monitor.py

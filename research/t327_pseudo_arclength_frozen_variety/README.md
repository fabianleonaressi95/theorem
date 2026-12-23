# T327 — Gauge-fixed pseudo-arclength continuation in the frozen variety

## Objective

T326 found no reduced-rank drop at the sampled points of the known (M_O)
and (M_T) families. T327 takes the next methodological step: implement a
predictor/corrector for the full frozen T323 constraint system, rather than
reparameterizing only the known analytic families.

## Method

The model has 120 pose coordinates and 120 scalar revolute constraints.
T327 pins the six world-pose coordinates of one body to remove the global
(SE(3)) gauge. The remaining chart has 114 variables. At the (M_O)
reference seed, the central-difference Jacobian is expected to have rank 113
and a one-dimensional nullspace.

A unit null tangent supplies the predictor. The corrector minimizes the 120
constraint residuals together with one pseudo-arclength phase condition.
Four corrected steps are attempted in each tangent direction. At each point,
the tangent and numerical rank are recomputed.

The implementation uses SciPy's trust-region least-squares solver and
central-difference Jacobians for the tangent/rank diagnostics.

## What a successful run establishes

- the global rigid-motion gauge can be removed by a fixed-body chart;
- the local one-dimensional mechanism tangent is numerically recovered;
- predictor/corrector steps in both directions return to the frozen constraint
  variety with small residual;
- the gauge-fixed Jacobian retains rank 113 at the tested nearby points.

## Epistemic boundary

This is a **local continuation engine test near (M_O)**. It does not show
that the continued curve reaches (M_T), discover a singular stratum, prove
that no singularity occurs between the tested points, or establish global
component connectivity. A future stage must use adaptive step control,
independent seed families, collision/degeneracy monitoring, and a certified
or independently validated corrector before making global claims.

**Epistemic status:** NUMERIC_LOCAL_PSEUDO_ARCLENGTH_CORRECTOR;
GAUGE_FIXED_LOCAL_CURVE_CONTINUATION_ONLY;
GLOBAL_SINGULAR_STRATA_AND_M_O_TO_M_T_CONNECTIVITY_OPEN.

Run:

```sh
python scripts/audits/t327_pseudo_arclength_frozen_variety.py
```

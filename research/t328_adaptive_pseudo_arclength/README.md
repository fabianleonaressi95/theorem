# T328 — Adaptive bidirectional pseudo-arclength continuation

T327 verified a fixed-step predictor/corrector for four steps in each
direction from the (M_O) reference configuration. T328 adds an adaptive
step controller and extends the finite trace to twenty accepted points in
each direction.

## Numerical procedure

- Fix one body's six world-pose coordinates to quotient global (SE(3)).
- Start from the T323 frozen 120-equation linkage at the (M_O) seed.
- Compute the null tangent of the (120\times114) gauge-fixed Jacobian.
- Predict along the tangent and correct with the 120 constraints plus the
  pseudo-arclength phase equation.
- Recompute the Jacobian, numerical rank, nullity and tangent alignment.
- Halve the step after failed correction; grow conservatively after easy,
  nearly straight corrections.
- Run independently in both tangent directions.

## Interpretation

A passing run establishes a finite, numerically corrected local trace in both
directions, with rank 113 and one remaining mechanism direction at all
accepted points. It does **not** show that the trace reaches (M_T), identify
a singularity, or prove global component connectivity. The finite arclength
and the numerical nature of the corrector must remain explicit.

**Epistemic status:** NUMERIC_ADAPTIVE_BIDIRECTIONAL_LOCAL_CONTINUATION;
FINITE_ARCLENGTH_ONLY; M_O_TO_M_T_CONNECTIVITY_AND_GLOBAL_SINGULAR_STRATA_OPEN.

Run:

```sh
python scripts/audits/t328_adaptive_pseudo_arclength.py
```

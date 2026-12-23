# T339 — Reflection symmetry and derivative parity of the T335 witness

**Epistemic status:** `NUMERIC_REFLECTION_SYMMETRY_AND_DERIVATIVE_PARITY_AUDIT`. This is not an exact symmetry theorem and not a global component-separation result.

## Question

T338 independently reproduced the T337 witness differential along the explicit (M_O) branch. T339 tests a complementary prediction: whether the frozen T335 distance is numerically invariant under reflection of the branch parameter,

[
d(t) = d(1-t).
]

If this symmetry holds, its first derivative should be odd,

[
d'(t) = -d'(1-t),
]

and should cancel at the midpoint (t=1/2). The second derivative at the midpoint is recorded as a curvature diagnostic.

## Audit

The script samples 13 points from (1/8) through (7/8), giving seven reflection pairs including the midpoint. At each point it:

1. evaluates the same frozen T335 labelled hinge-point distance directly on the explicit (M_O) configuration curve;
2. compares reflected scalar values;
3. computes signed centered first derivatives at steps (10^{-3}), (5\cdot10^{-4}), and (2.5\cdot10^{-4});
4. checks oddness of the paired derivatives and convergence across steps;
5. records the midpoint second derivative at all three steps.

## Reproducibility

```sh
python scripts/audits/t339_witness_symmetry_parity.py
```

The CI workflow runs the same command with Python 3.11 and NumPy 2.2.6.

## Interpretation and limits

A passing audit supports a numerical reflection symmetry on the sampled interval and the predicted derivative cancellation. It does **not** establish the exact identity (d(t)=d(1-t)), monotonicity on the full interval, overlap/disjointness of the (M_T) and (M_O) witness ranges, intersection of branch images, or a finite path between them. The global continuation/component question remains open.

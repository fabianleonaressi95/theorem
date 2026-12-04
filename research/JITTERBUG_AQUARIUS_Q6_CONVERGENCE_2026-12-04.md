# Jitterbug–Aquarius Q6 coupled RL convergence audit

**Status:** numerical sensitivity audit for a conditional benchmark; not a
physical-device validation.

## Why this audit is split in two

The coupled model contains distinct discretizations that must not be conflated:

1. **Geometry/source discretization:** pseudo-arclength continuation step
   `ds`, polygonal source-filament segment count, and triangle quadrature.
2. **Circuit time integration:** implicit trapezoidal integration of the
   reduced Q6 RL system for a supplied interval-EMF history.

The audit separates these effects. This prevents a change in the geometry
sampling from being mislabeled as convergence of the RL integrator.

## Geometry and source refinement

Run the full sensitivity study with:

```bash
python -m audits.jitterbug_aquarius_q6_convergence --output /tmp/q6-convergence.json
```

Two one-parameter comparisons are made:

- Path step: `ds = 0.16, 0.08, 0.04`, with 256 source segments fixed.
- Source polygon: 128, 256, 512 segments, with `ds = 0.08` fixed.

For each adjacent pair, the eight loop-current histories are linearly
interpolated onto a common absolute-physical-time grid, truncated at the
shorter run duration. The report gives relative L2 and maximum absolute
current differences, frame counts, and run durations. This is a sensitivity
study, not a proof of convergence; a future study should also vary triangle
quadrature order and establish a systematic error estimator.

## Isolated time-integrator refinement

The time-step audit takes one fixed geometry/source run and subdivides each
original interval into 1, 2, 4, 8, 16, 32, and 64 subintervals. The interval
EMF is held piecewise constant on each subdivision. Thus only the trapezoidal
time step changes; the path, source polygon, quadrature, and circuit matrices
are held fixed.

```bash
python -m audits.jitterbug_aquarius_q6_convergence --skip-geometry-refinement \
  --output /tmp/q6-time-convergence.json
```

The finest subdivision is used as a numerical reference for final loop
current. This is not an exact solution, but a controlled refinement
comparison. Energy-balance residuals are reported at each level.

## Circuit benchmark assumptions retained

The eight selected Q6 face boundaries, identity panel-to-loop map, synthetic
positive edge resistances, and reciprocal PSD edge-inductance matrix are
unchanged from the parent coupled audit. The finite circular source current
and constant pseudo-arclength-to-time speed are prescribed. No physical
winding layout, calibrated R/L, source back-action, actuator work, or
experimental voltage/power is inferred.

## Reproducibility and epistemic limits

CI runs the isolated temporal-refinement test and audit, in addition to the
parent coupled tests. The full geometry/source refinement is available as a
manual reproducible audit because it requires several finite-source geometry
runs. Any observed reduction in successive differences is **NUMERICALLY
OBSERVED SENSITIVITY**, not an exact convergence theorem or experimental
validation.

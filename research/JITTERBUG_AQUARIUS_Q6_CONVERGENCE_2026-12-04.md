# Jitterbug–Aquarius Q6 coupled RL convergence audit

**Status:** numerical sensitivity audit for a conditional benchmark; not a
physical-device validation.

## Separate discretization axes

The coupled model contains four distinct numerical controls:

1. **Jitterbug path step** `ds` in pseudo-arclength continuation.
2. **Finite-source polygon** segment count in the Biot–Savart approximation.
3. **Triangle surface quadrature** order (degree-2 rule with 3 points versus
   degree-5 Dunavant rule with 7 points).
4. **Circuit time integration** step in the implicit trapezoidal RL solver.

The audit varies these axes independently. Loop-current histories are
linearly interpolated onto a common absolute-physical-time grid, truncated
at the shorter run duration. Reported relative L2 and maximum absolute
differences are sensitivity diagnostics, not formal error bounds.

## Geometry/source refinement

Run the full study:

```bash
python -m audits.jitterbug_aquarius_q6_convergence --output /tmp/q6-convergence.json
```

- Path step: `ds = 0.16, 0.08, 0.04, 0.02`, with 256 source segments and
  quadrature order 7 fixed.
- Source polygon: 128, 256, 512 segments, with `ds = 0.08` and quadrature
  order 7 fixed.
- Triangle quadrature: order 3 versus 7, with `ds = 0.08` and 256 source
  segments fixed.

The path-step comparison is expected to be the difficult axis: earlier
levels showed large changes in the loop-current history, so no path
convergence claim is made until the finer level is inspected. Source polygon
refinement showed a much smaller successive current difference, but remains
a numerical approximation study. Quadrature order 3 versus 7 is a separate
sensitivity check; it is not a certified quadrature error estimate.

## Isolated time-integrator refinement

The time-step audit takes one fixed geometry/source run and subdivides each
original interval into 1, 2, 4, 8, 16, 32, and 64 subintervals. The interval
EMF is held piecewise constant on each subdivision. Thus only the trapezoidal
time step changes; path, source polygon, quadrature, and circuit matrices
remain fixed.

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

CI runs parent coupled tests, the isolated temporal-refinement test, and the
full path/source/quadrature sensitivity audit. Any observed reduction in
successive differences is **NUMERICALLY OBSERVED SENSITIVITY**, not an exact
convergence theorem or experimental validation. The path-step refinement
must be judged separately from the much smaller source-polygon sensitivity.

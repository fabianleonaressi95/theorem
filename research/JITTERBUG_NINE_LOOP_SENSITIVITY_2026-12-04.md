# Jitterbug nine-loop pitch/core sensitivity audit

**Status:** reproducible numerical sensitivity study; reduced quadrature; no measured-apparatus validation.

## Question

The finite-pitch centreline model declares a 0.1 mm source pitch, a 0.1 mm receiver pitch and a 0.2 mm regularization radius. This audit varies these three lengths independently. It does not identify the regularization radius with a wire radius and does not model finite conductor cross-section.

## Design

A full factorial grid contains 36 cases:

- source turn pitch: 0.05, 0.10 and 0.20 mm;
- receiver turn pitch: 0.05, 0.10 and 0.20 mm;
- numerical core/regularization radius: 0.05, 0.10, 0.20 and 0.40 mm.

Turn counts, nominal geometry, source drive, resistances, continuation step and polygonal quadrature are held fixed. The diagnostic uses 20 source turns, 5 receiver turns per panel, 64 source segments, 3 subdivisions per triangular edge and ds=0.24. This deliberately reduced discretization makes the 36-case grid tractable; it is not a substitute for a full-resolution convergence study.

Because turn counts are fixed, varying either pitch also varies the corresponding winding-pack span. Source and receiver pitches are independent axes, so a change in one does not force a change in the other.

## Recorded outputs

For each case the JSON artifact records source and receiver pack spans; minimum eigenvalue of the assembled 9x9 inductance matrix; source-to-receiver mutual-inductance extrema; peak primary and receiver currents; source electrical work, Joule heat, magnetic energy change and imposed-geometry port work; relative discrete energy-balance residual; and relative changes from the 0.10/0.10/0.20 mm baseline where present.

## Interpretation rules

1. A positive minimum eigenvalue is a numerical check for that discretized case only.
2. Reciprocity follows symmetric assembly and is not an independent quadrature validation.
3. Changes with core radius are regularization sensitivity, not physical wire-radius effects.
4. Changes with pitch include a pack-span change because turn counts are fixed.
5. The coarse grid can identify strong sensitivity and nonpositive cases; it cannot establish continuum convergence or a calibrated winding design.
6. No generator efficiency, net energy gain or experimental performance is inferred.

## Reproduction

\`\`\`bash
python -m unittest tests.test_jitterbug_nine_loop_sensitivity -v
python audits/jitterbug_nine_loop_sensitivity.py --ds 0.24 --source-segments 64 --output jitterbug-nine-loop-sensitivity.json
\`\`\`

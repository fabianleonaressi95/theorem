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

## First CI result (36-case artifact)

The dedicated GitHub Actions run completed successfully. Both regression tests passed, the 36-case grid completed, and the JSON artifact was uploaded. For this reduced discretization, all 36 inductance matrices had positive minimum eigenvalues, spanning 2.7969e-5 to 2.7633e-4 H. The largest relative discrete energy-balance residual was 5.27e-16.

One-factor sweeps through the nominal 0.10/0.10/0.20 mm point give:

| Varied parameter | Sweep | Minimum eigenvalue at endpoints |
|---|---:|---:|
| Source pitch (receiver pitch 0.10 mm, core 0.20 mm) | 0.05 → 0.20 mm | 7.3335e-5 → 7.3335e-5 H |
| Receiver pitch (source pitch 0.10 mm, core 0.20 mm) | 0.05 → 0.20 mm | 8.9443e-5 → 5.1261e-5 H |
| Core radius (both pitches 0.10 mm) | 0.05 → 0.40 mm | 1.9316e-4 → 3.5418e-5 H |

At fixed source/receiver pitches of 0.10 mm, increasing the core radius from 0.05 to 0.40 mm reduces the minimum eigenvalue by about 81.7%. The receiver-pitch sweep reduces it by about 42.7% across the tested endpoints. The source-pitch sweep leaves the reported minimum eigenvalue effectively unchanged in this particular coarse setup, although currents and energy terms do change.

At the nominal reduced-grid point (20 primary turns, 5 receiver turns per panel, 64 source segments, 3 subdivisions per triangle edge, ds=0.24), the report gives a 7.3335e-5 H minimum eigenvalue, 17.114 A peak primary current, 2.214 microA peak receiver current, 123.681 J source work, 123.345 J Joule heat, 0.3362 J magnetic-energy change and 1.585e-12 J imposed-geometry port work.

These are coarse-grid diagnostics, not the full 200/40-turn PR #909 baseline. Their absolute currents and energies must not be compared directly with the full-resolution report. The positive eigenvalues establish only numerical positivity for these 36 discretized cases; they do not prove continuum passivity. The mechanical-port work remains negligible in this prescribed-motion setup, and no generator-performance conclusion follows.


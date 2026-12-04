# Jitterbug finite-pitch inductance quadrature convergence audit

**Status:** planned numerical refinement experiment; finest tested level is a numerical reference, not exact truth.

## Purpose

The independent pitch/core study established sensitivity to the declared regularization radius and winding pitches. The next distinct question is whether the regularized Neumann inductance matrix is adequately resolved by the polygonal midpoint quadrature.

## Controlled experiment

Eleven levels vary source-circle segment count and subdivisions per triangle edge:

| Source segments | Triangle subdivisions per edge | Purpose |
|---:|---:|---|
| 64 | 3 | coarse paired baseline |
| 96 | 3 | source-only refinement |
| 128 | 3 | further source-only refinement |
| 64 | 4 | receiver-only refinement |
| 64 | 6 | further receiver-only refinement |
| 96 | 4 | paired intermediate refinement |
| 128 | 6 | intermediate paired refinement |
| 192 | 6 | source-only high refinement |
| 256 | 6 | further source-only refinement |
| 128 | 8 | receiver-only high refinement |
| 128 | 10 | finest tested reference |

All other parameters are fixed: ds=0.24, 20 primary turns, 5 receiver turns per panel, 0.10 mm source and receiver pitch, and 0.20 mm regularization radius. The path, drive and resistances are identical.

## Diagnostics

For each level the JSON artifact stores the complete frame-by-frame 9x9 inductance matrix sequence long enough to calculate:

- relative Frobenius error of the complete matrix sequence against the finest tested level;
- maximum absolute matrix-entry difference;
- minimum eigenvalue over frames;
- reciprocity residual;
- peak primary and receiver currents;
- source electrical work, Joule heat, magnetic-energy change and imposed-geometry port work;
- relative discrete energy-balance residual.

Source-only and receiver-only refinements help distinguish which polygonal discretization dominates the observed change. The final paired level is a reference only; it is not assumed to be the exact continuum value.

## Scope limits

The diagnostic retains 20 source turns and 5 receiver turns per panel to make the refinement series tractable. It is not the full 200/40-turn PR #909 configuration. The regularization radius is fixed and remains a numerical kernel parameter, not a physical wire radius. The study does not add conductor cross-section, leads, crossovers, wire-derived resistance, actuator dynamics or experimental validation. Positive eigenvalues across these runs would be numerical evidence only, not a continuum passivity proof.

## Reproduction

\`\`\`bash
python -m unittest tests.test_jitterbug_nine_loop_quadrature_convergence -v
python audits/jitterbug_nine_loop_quadrature_convergence.py --ds 0.24 --output jitterbug-nine-loop-quadrature-convergence.json
\`\`\`

## First eleven-level artifact: convergence not established

The expanded CI completed successfully: compilation, both regression tests, all eleven quadrature runs and artifact upload passed. The artifact is attached to GitHub Actions run 47391872810.

The data do **not** support a convergence claim at these levels. In particular:

- The source self-inductance decreases monotonically from 2.295848 mH at 64 source segments to 0.884275 mH at 256 segments. The 192- and 256-segment values differ from the 128-segment value by 22.8% and 33.6%, respectively. Thus 128 segments is not a defensible source-quadrature reference.
- At fixed 128 source segments, receiver self-inductance decreases from 97.214 microH at 3 subdivisions per edge to 30.530 microH at 10 subdivisions, a 68.6% change.
- The minimum eigenvalue over frames falls from 73.334 microH at (64,3) to 21.303 microH at (128,10), a 71.0% change. It remains positive in all tested cases, but is not numerically stable under refinement.
- The source-receiver block is much less sensitive in this grid: its relative Frobenius error against the (128,10) reference falls from 0.1934% at (64,3) to 0.0096% at (128,8). This does not rescue the unresolved self blocks.
- The complete-matrix relative error is nonmonotone in source segments: (128,6) gives 3.99%, while (192,6) and (256,6) give 23.1% and 33.8% against the (128,10) reference. This is a warning against treating one selected finest pair as truth.

| Source segments | Triangle subdivisions | Relative full-matrix error | Source self (L_{00}) (mH) | Receiver self diagonal (microH) | Minimum eigenvalue (microH) |
|---:|---:|---:|---:|---:|---:|
| 64 | 3 | 73.50% | 2.29585 | 97.214 | 73.335 |
| 96 | 3 | 27.55% | 1.64830 | 97.214 | 73.335 |
| 128 | 3 | 14.15% | 1.33265 | 97.214 | 73.335 |
| 64 | 4 | 72.69% | 2.29585 | 73.187 | 53.964 |
| 64 | 6 | 72.23% | 2.29585 | 49.334 | 35.517 |
| 96 | 4 | 25.31% | 1.64830 | 73.187 | 53.964 |
| 128 | 6 | 3.99% | 1.33265 | 49.334 | 35.517 |
| 192 | 6 | 23.13% | 1.02837 | 49.334 | 35.517 |
| 256 | 6 | 33.81% | 0.88428 | 49.334 | 35.517 |
| 128 | 8 | 1.49% | 1.33265 | 37.534 | 26.609 |
| 128 | 10 | 0% (reference) | 1.33265 | 30.530 | 21.303 |

The discrete energy identity remains at floating-point scale (largest relative residual below (5\times10^{-16})); that verifies the time integrator's algebraic energy accounting, not convergence of the inductance quadrature. Peak primary current changes from 17.114 A at 64 source segments to 17.183 A at 256, while magnetic-energy change shifts from 0.3362 J to 0.1305 J. The tiny imposed-geometry port work remains negligible.

## Interpretation and next numerical requirement

The regularized kernel contains a length scale of 0.2 mm, while source and triangle segment lengths at these quadrature levels are orders of magnitude larger. The observed self-term drift is consistent with unresolved near-diagonal contributions in the midpoint Neumann sum. The next step should not be to declare (128,10) converged or to increase both counts blindly. It should be a dedicated near-diagonal quadrature treatment: split self and adjacent-segment contributions, integrate those contributions analytically or with local adaptive quadrature, and retain ordinary midpoint quadrature only for well-separated segment pairs. The regularization radius must remain an independently declared kernel parameter.

**Conclusion:** the nine-loop model is algebraically energy-balanced for each discretization, but its present self-inductance quadrature is not demonstrated to be converged. Passivity positivity is observed in the tested matrices only; quantitative inductance and energy claims remain conditional.


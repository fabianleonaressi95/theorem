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

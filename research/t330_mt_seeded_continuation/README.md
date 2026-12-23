# T330 — Independent M_T-seeded local continuation

T330 complements the M_O-seeded finite trace (T328/T329). For each of five
interior M_T parameters, it aligns the global SE(3) gauge, constructs the
same 120-by-114 frozen-constraint chart, computes the one-dimensional
numerical null tangent, and performs four pseudo-arclength predictor/corrector
steps in each tangent direction.

## Checks
- Five independently lifted M_T seeds: r = 0.05, 0.125, 1/3, 0.375, 0.49.
- Gauge-fixed Jacobian shape 120 x 114 and numerical rank 113 at each seed.
- Seed and corrected-point constraint residuals below 2e-8.
- Eight accepted local steps per seed, split across both tangent directions.

## Epistemic boundary
A passing run establishes local numerical continuation from each sampled
M_T pose. It does not connect these traces to M_O, prove that the two families
belong to the same connected component, establish uniqueness/completeness,
or classify all singular strata.

Epistemic status: NUMERIC_M_T_SEEDED_LOCAL_BIDIRECTIONAL_CONTINUATION;
GLOBAL_M_O_TO_M_T_CONNECTIVITY_AND_SINGULAR_STRATA_OPEN.

Run: `python scripts/audits/t330_mt_seeded_continuation.py`

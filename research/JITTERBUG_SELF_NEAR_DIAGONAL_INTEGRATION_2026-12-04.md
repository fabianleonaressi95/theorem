# Jitterbug self-block near-diagonal integration experiment — 2026-12-04

## Purpose

This experiment addresses the unresolved self-inductance refinement drift reported by the midpoint quadrature audit. It adds an opt-in correction to the nine-loop solver while preserving the original midpoint path as the default baseline.

## Implemented scope

When `accurate_self_quadrature=True`, each filament loop's self block replaces:
- every segment's coincident self-pair midpoint contribution with the closed-form regularized segment integral;
- both ordered contributions for each cyclically adjacent segment pair with the adaptive composite Gauss-Legendre segment-pair integral introduced in PR #934.

All non-neighbouring segment pairs remain on the existing midpoint rule. Mutual blocks and interactions between distinct winding layers also remain on the existing midpoint rule. The correction is applied to the zero-offset filament self interaction in a stacked winding; translated layer-to-layer terms are unchanged.

The default is `False`, so existing reports and baseline results are unchanged. Enable it explicitly through `build_nine_loop_run(..., accurate_self_quadrature=True)`.

## Numerical controls and limitations

The current experimental call uses relative tolerance `1e-5`, absolute tolerance `1e-14`, Gauss order 6, and at most 16 composite panels. Adaptive stopping compares successive grids; it is an a-posteriori criterion, not a rigorous error bound. Failure to meet tolerance raises an exception rather than silently accepting the last estimate.

This is deliberately a first targeted correction, not a claim that the full inductance matrix converges. In particular:
- non-neighbouring near interactions may still be under-resolved;
- interactions between distinct turns/layers remain midpoint-integrated;
- finite conductor cross-section, leads, returns, crossovers and resistance geometry remain unmodelled;
- positivity of a finite matrix is not a continuum passivity proof.

## Validation plan

The tests verify that the opt-in self path is finite, positive and numerically distinct from the midpoint baseline, while retaining the existing regression suite. The next audit must compare baseline and corrected self diagonals, minimum eigenvalues, currents, energy terms and wall-clock runtime across the same quadrature ladder used in the PR #923 audit. No convergence improvement is claimed until that comparison is run and reported.

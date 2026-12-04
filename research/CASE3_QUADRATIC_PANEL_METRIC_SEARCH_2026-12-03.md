# Case-3 quadratic panel-metric search report

**Date:** 3 December 2026  
**Implementation:** PR #771  
**Target:** Issue #768  
**Epistemic status:** no nondegenerate static panel lift found; finite numerical searches are not a nonexistence proof.

## Constraint system

The implementation assembles the 24 x 44 panel-plane incidence matrix, verifies rank 24, and parameterizes its 20-dimensional nullspace by a full SVD. The 24 within-panel squared-edge equations are solved with deterministic SciPy least-squares starts. A zero-centroid gauge removes global translation. Candidate acceptance independently checks:

- max plane-incidence residual <= 1e-8;
- max squared-edge residual <= 1e-7;
- centroid norm <= 1e-7;
- all 12 physical joint centres pairwise distinct by more than 1e-6.

The graph and panel labels are kept in the original eight-panel / twelve-joint physical model.

## Search results

### Fixed-parameter grid

A 5 x 5 grid over theta_C, theta_D in {0.35, 0.8125, 1.275, 1.7375, 2.2}, with 16 deterministic starts per sample (400 starts total), found zero admissible candidates.

The best fixed-grid attempt had max squared-edge residual 4.04e-3 and minimum joint separation 8.74e-4. It does not satisfy the acceptance criteria.

### Joint parameter search without a joint-separation barrier

A 48-start search over theta_C, theta_D and the 44 panel variables found exact roots of the plane and all 24 metric equations at two diagonal parameter values:

| theta_C = theta_D | max plane residual | max squared-edge residual | minimum joint separation |
|---:|---:|---:|---:|
| 1.2446686345053117 | 2.22e-16 | 4.44e-16 | 1.24e-16 |
| 2.0943951023931953 | 3.05e-16 | 4.44e-16 | 1.14e-16 |

These are **degenerate metric roots**, not admissible lifts. In the first root, two pairs of distinct physical joints collapse:
- edge-index pair (2, 6): K123--K236 and K135--K356;
- edge-index pair (4, 7): K124--K246 and K145--K456.

The second root exhibits the same collapse pattern. Therefore the exact metric equations can be met at these diagonal parameter values only in a configuration that violates the twelve-distinct-joint requirement.

### Joint search with anti-collapse search barrier

A further 256-start joint search used a 0.05 distance repulsion term only as an optimization heuristic; final acceptance still uses the explicit 1e-6 distinct-joint threshold. It found no admissible candidate. Its best compromise had:

- theta_C = 2.0289984038624014;
- theta_D = 2.15741325412177;
- max plane residual = 5.45e-5;
- max squared-edge residual = 8.98e-3;
- minimum joint separation = 4.34e-2.

This is not a solution because the plane and metric residuals exceed acceptance tolerances.

## Interpretation

The search repeatedly locates exact metric roots on the diagonal theta_C = theta_D, but those roots collapse distinct physical joints. The non-collapsing search has not located a root. This is evidence of a possible degeneracy obstruction in the Case-3 panel lift, **not a proof** that every non-diagonal parameter pair is infeasible.

No 20-body / 24-revolute closure, mechanical Jacobian, second-order compatibility, or collision/thickness audit is licensed by these results. Those remain blocked until a nondegenerate static panel lift is established.

## Next mathematical task

Derive an exact necessary condition from the eight prescribed panel normals and the shared-joint incidence pattern. In particular, determine whether exact satisfaction of all 24 equilateral-panel equations forces theta_C = theta_D (or another normal coincidence), which would imply physical-joint collapse. A proof must be symbolic/algebraic or use a certified interval method; a larger random-start search is not a substitute.

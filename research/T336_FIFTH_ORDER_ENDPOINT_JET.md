# T336 — Fifth-order endpoint jet witness test

**Epistemic status: EXACT_FIFTH_ORDER_OBSTRUCTION_AT_CANONICAL_SAMPLE.** CI verifies the exact computation; this is not a classification of the complete fourth-order locus.

## Question

Does at least one selected point on the proper T335 fourth-order compatibility locus admit a fifth-order jet at the M_T endpoint, for the real internal tangent \([1:1:1]\)?

## Construction

1. Reconstruct the exact T334 seven-dimensional acceleration plane.
2. Reconstruct the full T335 jerk family and its fourth-order Groebner ideal over \(\mathbb Q\).
3. Select the canonical point obtained by setting the free coordinates of the linear fourth-order locus to zero.
4. Solve the fourth-order linear system for a snap, fixing its free kernel coordinates to zero.
5. Differentiate all 24 hinge incidences once more using exact Taylor-coefficient recurrences for \(u'=\omega\times u\), then project the fifth-order forcing to \(\ker(J^T)\).

## Result

The selected canonical point satisfies the fourth-order equations, and an exact snap solves the fourth-order linear system. Its exact fifth-order left-kernel projection is `(-6, 12, -3, 0, 96, 9, 0, 0, -192)`. This is nonzero. Thus this one canonical point does **not** extend to a fifth-order jet. It does not exclude other points in the 14-dimensional T335 fourth-order locus. The audit reports PASS when the exact calculation and all invariants are verified, while separately labelling the mathematical outcome as `NONZERO_OBSTRUCTION_AT_CANONICAL_SAMPLE`.

Even a fifth-order witness is only a finite jet. It does not prove a convergent formal series, nonlinear integrability, or a finite path \(M_T\to M_O\).

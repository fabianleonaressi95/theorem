# T336 — Fifth-order endpoint jet witness test

**Epistemic status: PENDING_CI.** This is a deliberately bounded witness test, not a classification of the complete fourth-order locus.

## Question

Does at least one selected point on the proper T335 fourth-order compatibility locus admit a fifth-order jet at the M_T endpoint, for the real internal tangent \([1:1:1]\)?

## Construction

1. Reconstruct the exact T334 seven-dimensional acceleration plane.
2. Reconstruct the full T335 jerk family and its fourth-order Groebner ideal over \(\mathbb Q\).
3. Select the canonical point obtained by setting the free coordinates of the linear fourth-order locus to zero.
4. Solve the fourth-order linear system for a snap, fixing its free kernel coordinates to zero.
5. Differentiate all 24 hinge incidences once more using exact Taylor-coefficient recurrences for \(u'=\omega\times u\), then project the fifth-order forcing to \(\ker(J^T)\).

## Interpretation

- **PASS / zero projection:** an exact fifth-order jet witness exists for the selected T335 point.
- **OBSTRUCTION_AT_CANONICAL_SAMPLE:** this selected point fails; the full T335 locus remains unclassified.
- **FAIL:** an invariant or exact algebraic check failed.

Even a fifth-order witness is only a finite jet. It does not prove a convergent formal series, nonlinear integrability, or a finite path \(M_T\to M_O\).

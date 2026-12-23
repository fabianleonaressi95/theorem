# T341 — Independent analytic/finite-difference tangent-kernel cross-check

## Objective

Independently cross-check the T340 closed-form rigid-body twist Jacobian against a central finite-difference Jacobian of the frozen T323 nonlinear residual map.

## Why compare kernels, not raw matrices?

T340 expresses the revolute-axis differential with two orthonormal covectors perpendicular to the common hinge axis. T323 encodes the same axis coincidence with two components of the cross product in a body-attached frame. These are different local equation coordinates. Their Jacobian rows need not coincide, even when they define the same tangent space.

The invariant comparison is therefore the right-kernel projector. For the analytic Jacobian, the reported rank is 113 and the compared kernel dimension is seven. Let (N in R^(120x7)) have orthonormal columns spanning the seven smallest right-singular directions. Compare

P_J = N N^T.

For equal-dimensional subspaces, ||P_A-P_F||_2 is the sine of the largest principal angle.

## Audit design

- 20 bodies, 24 revolute joints, 120 scalar residuals.
- Five regular M_O samples: t = 0.25, 0.375, 0.5, 0.625, 0.75.
- Analytic-form T340 Jacobian versus T323 central finite differences.
- Three finite-difference scales: 1e-5, 2e-6, 5e-7.
- The analytic Jacobian must have thresholded numerical rank 113.
- The finite-difference thresholded rank is recorded as a diagnostic only; it is not a pass/fail condition because truncation can lift zero modes.
- Every kernel-projector spectral gap must be below 2e-5.

## Epistemic status

**NUMERIC_INDEPENDENT_JACOBIAN_CROSSCHECK**. The formula for T340 remains analytic-form, while this independent comparison uses floating-point pose evaluation, finite differences and SVD. Agreement validates the local tangent-space implementation at the tested samples; it is not an exact-rank certificate, a proof of constant rank on a neighborhood, or a global path from M_O to M_T.

## Relation to T340

T340's local decomposition is

ker J ~= se(3)_global direct_sum R_internal

at the tested configurations. T341 tests that the same seven-dimensional tangent kernel is recovered independently from the original T323 residual equations.

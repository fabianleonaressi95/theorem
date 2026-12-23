# T341 — Independent analytic/finite-difference tangent-kernel cross-check

## Objective

Independently cross-check the T340 closed-form rigid-body twist Jacobian against a central finite-difference Jacobian of the frozen T323 nonlinear residual map.

## Why compare kernels, not raw matrices?

T340 expresses the revolute-axis differential with two orthonormal covectors perpendicular to the common hinge axis. T323 encodes the same axis coincidence with two components of the cross product in a body-attached frame. These are different local equation coordinates. Their Jacobian rows need not coincide, even when they define the same tangent space.

The invariant comparison is therefore the right-kernel projector. For a rank-113 matrix (Jin\mathbb R^{120\times120}), let (N\in\mathbb R^{120\times7}) have orthonormal columns spanning its numerical kernel. Compare
[
P_J=NN^T.
]
For equal-dimensional subspaces, (\|P_A-P_F\|_2) is the sine of the largest principal angle.

## Audit design

- 20 bodies, 24 revolute joints, 120 scalar residuals.
- Five regular M_O samples: (t=0.25,0.375,0.5,0.625,0.75).
- Analytic-form T340 Jacobian versus T323 central finite differences.
- Three finite-difference scales: (10^{-5},2\cdot10^{-6},5\cdot10^{-7}).
- Both matrices must have numerical rank 113 and nullity 7.
- Every kernel-projector spectral gap must be below (2\cdot10^{-5}).

## Epistemic status

**NUMERIC_INDEPENDENT_JACOBIAN_CROSSCHECK** if CI passes. The formula for T340 remains analytic-form, while this independent comparison uses floating-point pose evaluation, finite differences and SVD. The rank threshold sensitivity is explicitly reported rather than silently forcing the FD rank to 113. Agreement validates the local tangent-space implementation at the tested samples; it is not an exact-rank certificate, a proof of constant rank on a neighborhood, or a global path from (M_O) to (M_T).

## Relation to T340

T340's local decomposition is
[
\ker J\simeq\mathfrak{se}(3)_{\rm global}\oplus\mathbb R_{\rm internal}
]
at the tested configurations. T341 tests that the same seven-dimensional tangent kernel is recovered independently from the original T323 residual equations.

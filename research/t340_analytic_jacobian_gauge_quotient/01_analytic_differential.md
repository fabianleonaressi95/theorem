# T340 — Analytic-form Jacobian and SE(3) gauge quotient

## Objective

Upgrade the T337–T339 local tangent evidence by differentiating the frozen T323 revolute constraints in rigid-body twist coordinates, rather than finite-differencing the nonlinear residual map to construct the Jacobian.

## Model

- 20 rigid bodies: 8 triangular panel links and 12 DAP links.
- 24 revolute incidences.
- 5 scalar differential constraints per revolute joint: 3 point-velocity coincidence equations and 2 relative-angular-velocity equations.
- 120 body-twist coordinates and a 120 × 120 instantaneous constraint Jacobian.

For a hinge joining bodies (p,d), with hinge point offsets (r_p,r_d), the point rows are
[
v_p- [r_p]_	imesomega_p-v_d+[r_d]_	imesomega_d=0.
]
If (q_1,q_2) span the plane perpendicular to the common hinge axis, the angular rows are
[
q_icdot(omega_p-omega_d)=0,quad i=1,2.
]
These are the standard instantaneous revolute-joint equations. The script evaluates this closed-form differential using the frozen T323 local hinge points and axes.

## Gauge quotient

A free global rigid motion contributes six infinitesimal modes. The audit constructs their 120 × 6 generator matrix (G), verifies (JG) is numerically zero, and compares the six-dimensional gauge subspace with the numerical kernel of (J).

At the tested regular samples, the target decomposition is
[
ker J simeq mathfrak{se}(3)_{mathrm{global}}oplus mathbb R_{mathrm{internal}},
]
i.e. numerical nullity 7 and one non-gauge direction after quotienting global SE(3).

The T321 (M_O) branch tangent is computed by centered differences of the explicit pose family and tested against the one-dimensional quotient direction. Thus the Jacobian is analytic-form, while the pose derivative, SVD rank and alignment remain numerical.

## Acceptance checks

- 20 bodies, 24 joints and 120 scalar rows.
- T323 residual below (2\times10^{-8}) at (t=0.25,0.5,0.75).
- Numerical rank 113 / nullity 7 at all samples.
- Six global SE(3) modes lie in the numerical kernel.
- The non-gauge kernel quotient is one-dimensional.
- The sampled (M_O) branch tangent aligns with that quotient direction and has small Jacobian residual.

## Interpretation boundary

A PASS supports the expected local mobility decomposition on the sampled regular (M_O) branch. It is not an exact algebraic rank certificate, does not prove Frobenius integrability for arbitrary tangent fields, does not classify singular strata, and does not establish a path from (M_O) to (M_T).

Epistemic status: ANALYTIC_FORM_DIFFERENTIAL + NUMERIC_POSE_EVALUATION_AND_SVD; LOCAL_ONLY; GLOBAL_INTEGRABILITY_OPEN.

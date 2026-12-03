# Second-order integrability of the Jitterbug body-and-point-joint model

**Date:** 3 December 2026  
**Status:** numerical second-order check; local theorem applies to the declared idealized model

## 1. Constraint manifold

Represent each of the eight triangular panels by a rigid pose \((c_a,R_a)\in SE(3)\), with its three local vertex coordinates fixed. There are 48 pose coordinates. The twelve shared point joints impose
\[
g_j(c,R)=c_a+R_a r_{aj}-c_b-R_b r_{bj}=0,
\qquad j=1,\ldots,12,
\]
giving 36 smooth scalar constraints.

The velocity Jacobian is the 36-by-48 body-and-pin matrix \(J\). Previous audit PR work measured rank 36 and nullity 12 at five samples along the Gray continuation.

## 2. Second-order condition

For a tangent twist \(z_a=(v_a,\omega_a)\in\ker J\), differentiating the point-coincidence constraint twice gives
\[
a_a+\alpha_a\times r_{aj}
+\omega_a\times(\omega_a\times r_{aj})
=
a_b+\alpha_b\times r_{bj}
+\omega_b\times(\omega_b\times r_{bj}).
\]
The terms linear in the unknown translational/angular accelerations form the same Jacobian \(J\). The known quadratic centripetal terms form \(q(z)\). The second-order compatibility equation is
\[
J\,\dot z=-q(z).
\]
For each of six orthonormal internal tangent directions (the nullspace modulo global \(SE(3)\)), the implementation solves this equation and records its residual.

## 3. Numerical result

GitHub Actions result and per-mode residuals are recorded after CI completes. The audit evaluates five Gray-continuation configurations (start, quarter, midpoint, three-quarter, endpoint), computes an internal nullspace basis, and checks all six directions at each configuration.

## 4. Local integrability theorem

If \(J\) has full row rank 36, zero is a regular value of the 36 constraint functions. By the regular-level-set / implicit-function theorem, the exact constraint set is locally a smooth manifold of dimension
\[
48-36=12.
\]
Six dimensions are global Euclidean motions. After quotienting by global \(SE(3)\), the local internal configuration space has dimension six.

Consequently, at a regular configuration every tangent direction in \(\ker J\) is tangent to a local curve in the exact constraint manifold. There is no second-order obstruction, and indeed no higher-order local integrability obstruction, for the unconstrained idealized body-and-spherical-joint model. The numerical second-order solve is a consistency audit; the full-row-rank theorem is the decisive argument.

## 5. Physical scope

This result does **not** show that a real Jitterbug device has six freely accessible mechanisms. The idealized model imposes only rigid triangular panels and shared point coincidence. Additional actual rod-end hinge axes, sliders, guide constraints, actuators, contacts/collisions, prestress, or dynamics may reduce or select the mobility. Those features must be obtained from the actual mechanism design, not inserted ad hoc.

The result also does not select a physical connection or Cartan curvature. It tells us that point-joint coincidence alone leaves a six-dimensional local internal configuration space, so a physical transport law needs further mechanical structure.


## Numerical validation

GitHub Actions run **47142315978** completed successfully. The new second-order audit ran at five continuation configurations and checked all six internal tangent directions at each configuration (30 mode checks). Across all 30 second-order acceleration solves, the maximum constraint residual was **3.74e-15** (minimum 2.88e-16). Every sample had rank 36, nullity 12, and six internal tangent directions after removing global SE(3) modes. The full targeted Vesica/Jitterbug suite passed: **15 tests**.

This confirms the second-order compatibility equations numerically. The stronger local-integrability statement follows mathematically from full row rank of the smooth 36-constraint map, and is restricted to this idealized body-and-point-joint model.

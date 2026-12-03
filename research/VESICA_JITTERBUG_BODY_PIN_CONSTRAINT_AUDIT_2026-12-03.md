# Infinitesimal body-and-pin constraint audit of the Jitterbug panel assembly

**Date:** 3 December 2026  
**Status:** implementation added; numerical rank and CI result pending

## Question

Do the eight rigid triangular panels and their twelve shared point joints, without imposing tetrahedral symmetry, determine a unique infinitesimal motion up to global rigid motion?

## Model

Treat each of the eight triangular panels as a rigid body with spatial twist
\[
\xi_a=(v_a,\omega_a)\in\mathbb R^6,
\]
where \(v_a\) is the centroid velocity and \(\omega_a\) the spatial angular velocity. This gives 48 scalar unknowns.

Each of the twelve Jitterbug vertices is incident to exactly two panels. At a shared point \(x_j\) between panels \(a,b\), equality of the two rigid-body point velocities gives
\[
v_a+\omega_a\times(x_j-c_a)
=
v_b+\omega_b\times(x_j-c_b).
\]
Each point joint contributes three scalar linear constraints, giving a 36-by-48 body-and-pin Jacobian \(J\).

The implementation assembles this matrix directly from the actual panel/vertex incidence and the numerical Gray continuation configurations. It computes its SVD rank and nullity at five samples along the path, and checks the six global Euclidean rigid-body modes.

## Interpretation of the nullspace

At any regular configuration, the nullity is at least six because global translations and rotations do not change internal constraints. Any additional nullity is a lower bound on internal infinitesimal mechanisms of this idealized rigid-panel/point-joint model.

This is a local, first-order count. It does not by itself establish finite-amplitude mobility, dynamic stability, or which motion an actuator or force law selects. In particular, it does not turn the pseudo-arclength continuation parameter into physical time.

The independently reconstructed Gray-path tangent is also inserted into the body-and-pin constraints. This is a consistency check that the sampled path is admissible for the declared model; it is not evidence that the unconstrained assembly uniquely selects that path.

## Explicit exclusions

- No unreported strut, hinge-axis, gear, spring, actuator, or contact constraint is silently added.
- No mass, inertia, potential, damping, or force balance is assumed.
- No Cartan connection or curvature is inferred from the Jacobian nullspace.
- The model is the idealized eight-rigid-panel/twelve-point-joint assembly, not an experimentally calibrated mechanism.

## Next decision

If the body-and-pin Jacobian has internal null modes, the next model must identify which physical feature removes them: actual rod connectivity and hinge geometry, an actuator/drive constraint, additional contacts, or a variational/dynamic law. Only constraints supported by the actual mechanism specification should be added.


## Numerical validation

GitHub Actions run **47140660213** completed successfully. The exact C6 audit, 3D frame audit, centroid/edge-ray transport refinements, path-derived angular-velocity audit, body-and-pin Jacobian audit, and the full targeted regression suite passed (**13 tests**).

At five continuation samples (indices 0, 9, 19, 28, 37; ds=0.02), the 36-by-48 Jacobian had:
- rank exactly **36** at every sample;
- nullity exactly **12** at every sample;
- six global Euclidean modes, with residual **0**;
- therefore a six-dimensional internal infinitesimal mechanism space after quotienting global rigid motions.

The smallest singular value among the reported samples decreased from 0.55923 to 0.43202 and remained well separated from the numerical rank threshold (about 2.61e-14). The Gray-path tangent satisfies the assembled body-pin constraints with maximum residual **1.2271e-3** at this finite-difference resolution.

## Mechanical conclusion

For this idealized 8-rigid-triangle/12-point-joint model, the actual 24 struts and their triangular rigidity do **not** select a unique one-parameter motion: the unconstrained assembly has six internal infinitesimal mechanisms in addition to global rigid motion. The Gray continuation is one symmetry-reduced admissible branch, not the unique motion of the unconstrained mechanism.

This is the key new obstruction. To select a physical path/connection, we must now identify a real additional constraint or law (for example a specified actuator/drive, additional contact/guide constraints, or a justified energy/dynamic principle). We must not add such constraints merely to force the desired result. The rank count is infinitesimal; finite-mobility and nonlinear constraint analysis remain open.

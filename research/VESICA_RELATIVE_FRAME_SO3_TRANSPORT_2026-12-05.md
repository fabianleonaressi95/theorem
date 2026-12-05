# Path-ordered relative-frame transport on the HEUREKA M_O branch

**Date:** 5 December 2026  
**Status:** numerical integration of relative panel frames on an open branch interval; not holonomy or curvature.

## 1. Relative-frame kinematics

Let R_0(t), R_1(t) in SO(3) be the world orientations of the two panel links incident to one binary DAP sector. Define the relative frame

\[
Q(t)=R_1(t)R_0(t)^T.
\]

For spatial angular velocities omega_i, the frame equations are

\[
\dot R_i=[\omega_i]_\times R_i.
\]

Differentiating Q gives the exact two-sided evolution equation

\[
\boxed{\dot Q=[\omega_1]_\times Q-Q[\omega_0]_\times.}
\]

Its left-trivialized generator is

\[
\boxed{\eta=(\dot Q Q^T)^\vee=\omega_1-Q\omega_0.}
\]

The naive expression omega_1-omega_0 is generally wrong for the relative frame Q=R_1R_0^T: the second angular velocity must first be transported by Q. This is distinct from the hinge-elimination identity

\[
\omega_1-\omega_0=\dot\alpha_1u_1-\dot\alpha_0u_0,
\]

which remains the exact instantaneous difference of the two panel spatial angular velocities.

## 2. Numerical construction

The new audit script integrates the matrix equation with classical RK4 for all 12 DAP sectors over t in [0.25,0.75]. The branch parameter t is not physical time. The endpoint comparison uses the direct relative frames reconstructed from the analytical body poses.

The audit compares 48 and 96 RK4 steps and checks:
- integrated versus direct endpoint relative frames;
- coarse/fine endpoint stability;
- orthogonality and determinant of the integrated matrices;
- the size of the correction between omega_1-Q omega_0 and the naive omega_1-omega_0.

## 3. Recorded run

GitHub Actions run 47548996762 passed the audit and all three regression tests.

Numerical results on the 12 sectors:
- maximum fine integrated/direct endpoint Frobenius error: 3.32032103118416e-8;
- maximum coarse/fine endpoint difference: 4.967658459610576e-7;
- maximum pre-projection orthogonality defect at 96 steps: 2.3800295228207314e-9;
- maximum endpoint transporter orthogonality defect: 9.924405692046287e-16;
- maximum absolute determinant error: 6.661338147750939e-16;
- maximum correction to the naive generator at the initial point: 2.285714285670996.

The final endpoint transporter is
\[
U(t_1,t_0)=Q(t_1)Q(t_0)^T\in SO(3).
\]
It is a finite endpoint transport along the specified open branch segment. The large naive-generator correction confirms that replacing the two-sided relative-frame equation by direct integration of omega_1-omega_0 would not be a harmless convention change.

## 4. What this does not prove

The interval [0.25,0.75] is open and one-dimensional. This calculation establishes a path-ordered endpoint transporter along that interval, not nontrivial holonomy. A genuine holonomy/curvature test requires a closed path in a multidimensional configuration or base space, with the same initial and final base point and a specified gauge/fibre identification. Merely multiplying frame changes that telescope is not curvature.

No physical-time dynamics, actuator law, load model, measured mechanism, finite-CAD tolerance analysis, Q6 connection, or Cartan curvature is asserted.

**Epistemic status:** NUMERICALLY INTEGRATED RELATIVE-FRAME EVOLUTION; CLOSED-LOOP HOLONOMY AND CURVATURE OPEN.

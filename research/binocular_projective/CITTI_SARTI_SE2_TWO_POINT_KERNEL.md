# Citti–Sarti: two-point transition kernel on relative SE(2)

**Epistemic status: NUMERIC.** This is a finite-time numerical approximation, not an exact fundamental solution.

## 1. Group convention

Use
\[
(x,\theta)(u,\phi)=(x+R_\theta u,\theta+\phi),\quad
R_\theta=\begin{pmatrix}\cos\theta&-\sin\theta\\\sin\theta&\cos\theta\end{pmatrix}.
\]
Then
\[
g^{-1}h=(R_{-\theta_g}(x_h-x_g),\theta_h-\theta_g).
\]
For this convention, X1=cos(theta) d_x+sin(theta) d_y and X2=d_theta are left-invariant. The transition density is represented as
\[
\Gamma_t(g,h)=k_t(g^{-1}h).
\]
The group law, inverse, and relative-pose map are implemented explicitly in the audit script.

## 2. Numerical evolution

The solver evolves
\[
\partial_t k=-\cos\theta\,\partial_xk-\sin\theta\,\partial_yk+\partial_{\theta\theta}k.
\]
It uses a regularized delta source at the identity, first-order upwind spatial fluxes, periodic angular diffusion, and cell-centred spatial coordinates with open advective boundaries (zero inflow, outflow allowed). This replaces the previous periodic x,y array shifts, which wrapped mass across the spatial box.

A monotone explicit time-step bound is applied. Mass, minimum density, boundary-cell occupancy, grid, and time-step diagnostics are reported. The finite box and regularized source remain approximations.

## 3. Two-point kernel and symmetrization

For poses g,h, evaluate
\[
\Gamma_t(g,h)=k_t(g^{-1}h),\qquad
\Gamma_t(h,g)=k_t(h^{-1}g),
\]
then construct
\[
K_{V1,t}(g,h)=\Gamma_t(g,h)+\Gamma_t(h,g).
\]
The drifted transition density is not assumed symmetric. Reciprocity of K follows from the explicit sum; it is not evidence that the underlying process is reversible.

## 4. Executable audit

Run:
    python scripts/audits/citti_sarti_se2_two_point_kernel.py --json
    pytest -q tests/test_citti_sarti_se2_two_point_kernel.py

The tests cover the SE(2) inverse, left-translation invariance of relative pose, mass/positivity diagnostics, interpolation outside the spatial box, and reciprocity of the symmetrized two-point kernel.

## 5. Binocular interface

Each eye maps a common scene point and transported tangent direction to its own monocular pose p_e=(x_e,y_e,theta_e). Evaluate cortical association within each eye's own pose space, K_L=K(p_L,q_L) and K_R=K(p_R,q_R). A binocular compatibility factor should be introduced only after these monocular terms have been computed. This module does not choose that factor or identify the two cortical sheets.

## 6. Remaining convention and validation work

The solver currently uses a 2pi-periodic oriented SE(2) angle. If the source model identifies theta with theta+pi, the quotient and drift transformation must be audited rather than silently assumed. Also open: fixed-domain grid refinement, domain enlargement, interpolation-error quantification, exact source-paper normalization, and calibrated cortical parameters.

**Established algebraically:** group law, inverse, relative pose, and left-translation invariance.

**Implemented numerically:** finite-time regularized transition density and two-point evaluation.

**Not established:** exact Green function, convergence theorem, pi-quotient convention, physiological calibration, or binocular matching benefit.

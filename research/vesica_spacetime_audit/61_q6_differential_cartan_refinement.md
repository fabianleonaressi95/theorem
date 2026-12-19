# Q6: separated differential Cartan Bianchi refinement audit

## Purpose

This audit addresses the gap left open by the integrated SE(3) cube product:
it evaluates the two differential Cartan Bianchi identities independently
on a non-periodic refinement family of the unit 3-cube.

## Construction

A controlled constant, non-Abelian \(\mathfrak{so}(3)\) connection
\(\omega_\mu=A_\mu\) and a constant vector-valued coframe
\(e_\mu\in\mathbb R^3\) are used. The generators do not commute, and
both curvature \(\Omega_{\mu\nu}=[A_\mu,A_\nu]\) and torsion
\(T_{\mu\nu}=A_\mu e_\nu-A_\nu e_\mu\) are nonzero.

Covariant derivatives are approximated by symmetric parallel-transport
differences with \(U_\mu(h)=\exp(hA_\mu)\). The two residuals are measured
separately:
\[
R_\Omega=D_\omega\Omega,
\qquad
R_T=D_\omega T-\Omega\wedge e.
\]

## Refinement

The non-periodic grids have \(h=1/n\), with \(n=2,4,8\). The test checks
that each residual decreases with the expected second-order central-difference
rate. This is a genuine non-Abelian consistency check: neither curvature nor
torsion is set to zero.

## Epistemic status

- Nonzero curvature and torsion in the controlled test: EXACT from the
  specified matrices/vectors (up to floating-point evaluation).
- Separate residual decay and observed order: NUMERIC.
- General smooth-field convergence theorem: OPEN.
- Convergence of Hodge/Weitzenbock operators or spectra: OPEN.
- Extension to Lorentzian \(Spin(1,3)\), spacetime, or TEGR: OPEN.

This audit does not claim that a finite lattice identity proves the continuum
Cartan identities. It tests the local differential identities independently
in a controlled refinement experiment.

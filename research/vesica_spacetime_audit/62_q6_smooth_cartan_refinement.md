# Q6 smooth non-Abelian Cartan refinement

## Objective

Extend the constant-field Cartan consistency experiment to one explicit
spatially varying smooth pair \((\omega,e)\) on the non-periodic unit cube.

## Differential definitions

For an \(\mathfrak{so}(3)\)-valued connection and an
\(\mathbb R^3\)-valued coframe:
\[
\Omega_{\mu\nu}=\partial_\mu\omega_\nu-
\partial_\nu\omega_\mu+[\omega_\mu,\omega_\nu],
\]
\[
T_{\mu\nu}=\partial_\mu e_\nu-\partial_\nu e_\mu+
\omega_\mu e_\nu-\omega_\nu e_\mu.
\]
The two identities tested are \(D_\omega\Omega=0\) and
\(D_\omega T=\Omega\wedge e\), evaluated as separate residuals.

## Numerical method

The connection and coframe are smooth trigonometric fields. First derivatives
are approximated by central differences with step \(h\); covariant
derivatives of curvature and torsion use a second central stencil with step
\(0.73h\). Both stencils are second-order. Three fixed interior points are
sampled for \(n=8,16,32,64\), where \(h=1/n\).

The distinct stencil scales prevent a discrete commutation cancellation from
making the curvature residual identically zero at roundoff. This remains a
finite-sample numerical consistency experiment, not a proof.

## Epistemic status

- Smooth field definitions and nonzero curvature/torsion: explicit construction.
- Separate residual decay and observed order: NUMERIC.
- General smooth-field convergence theorem: OPEN.
- Convergence of Hodge/Weitzenbock operators or spectra: OPEN.
- Lorentzian spacetime / Spin(1,3) / TEGR extension: OPEN.

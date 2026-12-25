# T386.15 — Low-energy Ritz audit of the global BGN covariant Dirac

## Objective

T386.14 assembled the self-adjoint sparse operator on the full Q6
2-skeleton, with global dimension 31744. This stage computes a small
low-energy Ritz window for
\[
D_{\nabla,\mu}=D_\nabla+\mu G_T,
\qquad \mu\in\{0,1/2,1\}.
\]
The matrices are assembled by the T386.14 implementation. The eigensolver
uses SciPy/ARPACK with the smallest-magnitude selection and records
eigenpair residuals.

## What is measured

For each parameter, the script returns up to eight eigenvalue Ritz
approximations of smallest absolute value, their residual norms
\[
\|D_{\nabla,\mu}v_j-\lambda_jv_j\|_2,
\]
the ARPACK convergence flag, and a residual acceptance check.

The parameter scan is a finite numerical diagnostic. It does not compute
the full spectrum and does not prove the multiplicity of a zero eigenvalue.
If ARPACK returns only partial convergence, the report preserves that
fact rather than treating it as a complete spectral result.

## Structural relation

T386.14 audits
\[
D_\nabla G_T+G_TD_\nabla=0.
\]
Consequently the finite matrix identity is
\[
(D_\nabla+\mu G_T)^2
=D_\nabla^2+\mu^2G_T^2.
\]
This identity predicts an even dependence of the squared operator on
\(\mu\), but it does not by itself determine the low-energy eigenvalues:
the spectrum depends on the joint global action of curvature and torsion.

## Epistemic status

- **NUMERIC_RITZ_DIAGNOSTICS:** low-energy Ritz values and residuals returned
  by ARPACK for the specified sparse matrices and parameter samples.
- **OPEN:** complete global spectrum, exact kernel and multiplicity,
  convergence of the entire spectral gap, exchange-parity decomposition,
  and smooth Bochner–Weitzenböck limit.
- **Not claimed:** transfer of the flat tensor-product kernel dimensions
  from T386.11 to this curved global operator.

Run:
python scripts/audits/q6_bgn_global_dirac_spectrum.py

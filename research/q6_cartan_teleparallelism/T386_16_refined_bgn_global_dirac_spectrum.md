# T386.16 — Refined low-energy Ritz convergence audit

## Purpose

T386.15 returned complete eight-pair Ritz windows for mu=0 and mu=1/2,
but only partial convergence for mu=1. This stage repeats the same global
operators on the Q6 2-skeleton (dimension 31,744) with a deterministic
initial vector, a larger Krylov subspace, tighter tolerance, and a larger
iteration budget.

## Numerical protocol

For each mu in {0, 1/2, 1}, compute up to eight smallest-magnitude
eigenvalue Ritz approximations of D_mu = D_nabla + mu G_T using
SciPy/ARPACK eigsh(which="SM"), with ncv >= 120 (subject to matrix size),
tol=1e-9, and maxiter=20,000. Record returned pair count, convergence
flag, and residual norms ||D_mu v - lambda v||_2.

A partial ARPACK return is preserved and explicitly marked. The audit
does not reinterpret partial convergence as a complete window.

## Epistemic status

- **REFINED_NUMERIC_RITZ_DIAGNOSTICS:** numerical approximations and residual
  checks for the exact sparse matrices assembled by T386.14.
- **OPEN:** full spectrum, exact kernel and multiplicity, spectral gap,
  global exchange-parity decomposition, and smooth Bochner–Weitzenböck
  limit.
- A successful workflow means the diagnostic completed; it does not mean
  every Ritz window converged. The JSON field
  all_windows_fully_converged reports that distinction.

Run:
python scripts/audits/q6_bgn_global_dirac_spectrum_refined.py

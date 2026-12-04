# RGS-Q6 exact Hodge refinement: codifferential-defect decomposition

## Question

The archive-backed FEEC replay shows increasing whitened exact-sector
eigenvalues while the coexact eigenvalues remain unchanged for n=1..4.
A global scalar rescaling of the prolonged field cannot explain this, because
sector whitening cancels any fixed-level scalar. The next question is whether
the exact-energy increase is the fine-scale codifferential defect already
identified by the finite-dimensional anisotropic FEEC transport theorem.

## Quantity computed

Let I0 and I1 be the coarse-to-fine 0- and 1-cochain maps, with mass
isometries
`I_k^T M_{k,f} I_k = M_{k,c}`, and commuting differential
`d_{0,f} I_0 = I_1 d_{0,c}`. Define the discrete codifferentials

`delta_c = M_{0,c}^{-1} d_{0,c}^T M_{1,c}` and
`delta_f = M_{0,f}^{-1} d_{0,f}^T M_{1,f}`.

For the coarse triplet matrix Y, the audit computes

`R Y = delta_f I_1 Y - I_0 delta_c Y`.

The finite-dimensional splitting predicts

`H_exact,f = H_exact,c + (R Y)^T M_{0,f} (R Y)`

after pullback, provided the remainder is M0f-orthogonal to the lifted
coarse 0-form image. The report measures the mass-isometry, commuting,
orthogonality, and factorization defects explicitly. The defect energy is
positive semidefinite up to numerical tolerance.

## Why this is not an arbitrary renormalization

The term `(R Y)^T M0f (R Y)` is determined by the actual prolongation,
mass matrices, and coboundary operators. It is not selected to flatten a
spectrum and is not a fitted power of n. The audit reports its fraction of
the fine exact trace separately for A and B, as well as coarse, fine, and
defect eigenvalues in the same coarse metric Gram normalization.

A nonzero defect fraction identifies how much of the observed exact energy
comes from the fine codifferential not being the lifted coarse
codifferential. It does not imply that this excess should be subtracted in a
physical model: doing so would define a different operator.

## Reproduction

```bash
python -m scripts.audit_rgs_q6_exact_defect_scaling \
  --rgs-bundle 188D_FINAL_BUNDLE.zip \
  --a13-bundle A13_RGS_PSU_QLG_KAGGLE_BUNDLE.zip \
  --n 1 2 3 4 \
  --output reports/RGS_Q6_EXACT_DEFECT_SCALING_2026-12-04.json
```

## Epistemic status

The unit test verifies the exact algebraic decomposition on a synthetic
mass-isometric commuting pair with a nonzero fine-only defect. The archive
CLI is designed to evaluate the hash-identified RGS/A13 bundles at n=1..4.
Until that replay is executed, no numerical defect fraction is claimed.
Even after replay, four finite levels do not establish an asymptotic
renormalization, continuum convergence, or a physical counterterm.

# RGS-Q6 exact Hodge refinement: codifferential-defect decomposition

## Question

The archive-backed FEEC replay shows increasing whitened exact-sector
eigenvalues while the coexact eigenvalues remain unchanged for n=1..4.
A global scalar rescaling of the prolonged field cannot explain this, because
sector whitening cancels any fixed-level scalar. The question is whether the
exact-energy increase is the fine-scale codifferential defect identified by
the finite-dimensional anisotropic FEEC transport theorem.

## Quantity computed

Let I0 and I1 be the coarse-to-fine 0- and 1-cochain maps, with mass
isometries
`I_k^T M_{k,f} I_k = M_{k,c}`, and commuting differential
`d_{0,f} I_0 = I_1 d_{0,c}`. Define the discrete codifferentials

`delta_c = M_{0,c}^{-1} d_{0,c}^T M_{1,c}` and
`delta_f = M_{0,f}^{-1} d_{0,f}^T M_{1,f}`.

For the coarse triplet matrix Y, compute

`R Y = delta_f I_1 Y - I_0 delta_c Y`.

The exact-energy splitting is

`H_exact,f = H_exact,c + (R Y)^T M_{0,f} (R Y)`,

when the remainder is M0f-orthogonal to the lifted coarse 0-form image.
The audit measures the mass-isometry, commuting, orthogonality, and
factorization defects rather than assuming them.

## Archive replay

The two inputs were replayed at n=1,2,3,4, with edge order checked against
the archived A13 edge list. Their SHA-256 hashes are recorded in
`reports/RGS_Q6_EXACT_DEFECT_SCALING_2026-12-04.json`.

| n | ||R||_F | exact factorization relative defect | joint exact trace in defect |
|---:|---:|---:|---:|
| 1 | 0 | 0 | 0% |
| 2 | 7.8340 | 4.50e-16 | 28.41% |
| 3 | 18.6828 | 7.31e-16 | 51.24% |
| 4 | 29.1055 | 1.18e-15 | 61.55% |

The relative mass-isometry and commuting defects are at or below
2.3e-16. The coarse-image orthogonality defects are below 4.0e-16.
The defect-excess matrix is positive semidefinite at all four levels; its
smallest eigenvalue is zero at n=1 and strictly positive for n=2,3,4.

For the individual triplets, the defect accounts for:

- A: 28.34%, 51.30%, 61.62% of the fine exact trace at n=2,3,4.
- B: 28.48%, 51.18%, 61.48% at n=2,3,4.

The coarse exact spectra are unchanged in the common coarse Gram
normalization. The fine exact spectra equal the coarse spectra plus the
positive defect form, with factorization residuals at floating-point
roundoff. This identifies the source of the observed exact-sector growth
within this discrete transport construction: it is the fine codifferential
remainder, not the explicit scalar 1/n^2 in P1/n^2.

## Why this is not an arbitrary renormalization

The term `(R Y)^T M0f (R Y)` is determined by the actual prolongation,
mass matrices, and coboundary operators. It is not selected to flatten a
spectrum and is not a fitted power of n. The defect fraction is a diagnostic
decomposition, not a renormalization prescription. Subtracting the defect
would define a different coarse operator and is not justified as a physical
correction by this audit.

The unchanged coexact spectra remain consistent with the exact pullback
identity in the finite-dimensional FEEC transport theorem. This report does
not independently establish continuum convergence of the coexact sector.

## Reproduction

```bash
python -m scripts.audit_rgs_q6_exact_defect_scaling \
  --rgs-bundle 188D_FINAL_BUNDLE.zip \
  --a13-bundle A13_RGS_PSU_QLG_KAGGLE_BUNDLE.zip \
  --n 1 2 3 4 \
  --output reports/RGS_Q6_EXACT_DEFECT_SCALING_2026-12-04.json
```

## Epistemic status

**NUMERICALLY_REPLAYED** for the four archive-backed finite levels and the
stated residuals. The inputs are hash-identified; producer provenance is not
certified. No asymptotic renormalization, continuum convergence, or physical
counterterm is claimed.

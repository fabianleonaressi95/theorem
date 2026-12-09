# RGS-Q6 exact/coexact FEEC scaling audit (2026-12-04)

## Scope

This audit separates the exact and coexact Hodge spectra of the two archived
anisotropic triplets A and B. It consumes the finite-level archive replay in
`RGS_Q6_ANISOTROPY_AXIS_TRANSPORT_2026-12-04.json`; it does not silently
reinterpret a four-point fit as a continuum law.

## Method

For each sector and each component (exact, coexact, total), it records the
three ordered eigenvalues, their log-log least-squares slopes against the
refinement parameter n, the spectral Frobenius norm, and the trace. It also
fits the whitened Hodge cross-block norm and its relative coupling. The
metric cross-block norm is retained as a control.

The fitted slope is descriptive:
`log(value) = intercept + p log(n)`.
Only positive values are admitted. The report also records the residual of
the log-log fit and the values divided by n² as a diagnostic, not as a
preferred normalization.

## Reproduction

```bash
python -m scripts.audit_rgs_q6_hodge_scaling \
  --input reports/RGS_Q6_ANISOTROPY_AXIS_TRANSPORT_2026-12-04.json \
  --output reports/RGS_Q6_HODGE_SCALING_2026-12-04.json
```

## Interpretation boundary

The coexact eigenvalues are observed to remain unchanged over n=1..4 in this
specific archived prolongation/assembly. The exact eigenvalues increase.
Empirical exponents summarize those four levels only; they do not prove an
asymptotic exponent or continuum convergence. The normalization and metric
whitening are inherited from the source audit. Any physical interpretation
requires a separately justified continuum scaling and units.


## Global prolongation-scale covariance control

A separate fixed-mesh control now rescales the full prolonged six-column field
as Y -> cY, and recomputes the Gram matrix, exact form, coexact form, and
sector whiteners consistently. The expected transformation is

- G -> c² G,
- H_exact -> c² H_exact,
- H_coexact -> c² H_coexact,
- G^(-1/2) -> |c|^(-1) G^(-1/2).

Consequently each whitened A/B exact, coexact, and total form, as well as the
whitened metric and Hodge cross-blocks and relative coupling, is invariant.
Regression tests exercise c=1, c=1/16 (the explicit n=4 factor in P1/n²),
and c=3.75 on a small exact/coexact chain complex.

This isolates the explicit scalar factor 1/n²: at a fixed mesh it cannot by
itself explain the observed growth of the whitened spectra. It does **not**
prove that the cross-level growth is intrinsic, because the geometric
prolongation image, FEEC mass matrices, and differential operators all change
with n. That remaining question requires a mesh-dependent covariance or
dimensionally consistent renormalization study.

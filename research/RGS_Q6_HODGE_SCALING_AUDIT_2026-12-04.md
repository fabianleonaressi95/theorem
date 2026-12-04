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

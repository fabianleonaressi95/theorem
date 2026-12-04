# Measured Q6 calibration CSV input

This directory contains a deliberately empty CSV template for **real measured**
Q6 anchor coordinates. It is not a calibration dataset.

## Required schema

- `q0` … `q5`: exact binary coordinates (0 or 1) identifying a Q6 vertex.
- `x_m`, `y_m`, `z_m`: measured Cartesian coordinates in metres.

Provide at least seven **unique, affinely independent** Q6 vertices. The affine
design matrix `[1, q0, ..., q5]` must have rank 7. The loader rejects
underdetermined or ill-conditioned data; it does not invent missing anchors.

## Acquisition notes

1. Use one fixed apparatus coordinate frame and document its origin and axis
   directions outside the CSV.
2. Record the physical point corresponding to each selected Q6 vertex using
   the same metrology procedure.
3. Do not mix units. Convert all positions to metres before writing the file.
4. Keep repeated measurements as separate rows only if they correspond to
   genuinely distinct measurement records; this initial loader rejects
   duplicate Q6 vertices, so aggregate replicates with a documented method
   before fitting.
5. Preserve the raw instrument export separately. Do not overwrite raw data
   with corrected or transformed coordinates.

## Validation

Use `audits.q6_calibration_io.load_q6_calibration_csv(path)`. The returned
object contains the fitted affine map, rank, condition number, per-anchor
residuals, source name, and explicit metre-unit metadata. Synthetic tests only
verify the parser and estimator; they are not evidence of an empirical fit.

# Q6 unit-hypercube model projection (not a calibration)

`research/data/q6_unit_hypercube_model_projection.csv` contains 3D
coordinates for the 64 vertices of the unit 6-cube Q6. It is a **model
choice**, not a measurement and not a calibration dataset.

## Definition

With q ∈ {0,1}⁶ and i = 0,…,5 indexing the binary coordinates,

    r(q) = s · ( Σ_i q_i , Σ_i 2^i q_i , Σ_i 4^i q_i ),   s = 1/1365.

The moment-curve weights make the map injective on the cube: r(q) = r(q′)
would force Σε_i 2^i = 0 with ε ∈ {−1,0,1}⁶, and disjoint subset sums of
distinct powers of two are unique, so ε = 0. All 64 images are distinct.

## What this is and is not

- It is one explicit linear projection R⁶ → R³ used when a spatial
  representation is needed (fluxes, orientations, 3D couplings).
- It is **not isometric**: the unit cube edges do not keep unit length.
  Under this projection the 192 edge lengths range from ≈1.27 mm to
  ≈0.75 m, and the 240 face areas from ≈2.0e-6 m² to ≈4.4e-3 m².
- It is **not** evidence of any physical apparatus, and it must not be
  fed to `audits.q6_calibration_io.load_q6_calibration_csv` as if it were
  measured data. The affine calibration fit would return zero residuals
  trivially, which carries no empirical content.
- Exact combinatorial and intrinsic-metric results on Q6 (unit edge
  length, cubical Whitney masses, Hodge spectra) are independent of this
  projection; only quantities that explicitly require an R³ embedding
  depend on it, and that dependence must be declared per result.

## Relation to the measurement field sheet

`research/data/q6_anchor_measurement_plan_64.csv` remains a blank field
sheet for genuine metrology data, per
`research/Q6_PHYSICAL_ANCHOR_ACQUISITION_PROTOCOL_2026-12-04.md`. If real
anchor measurements are ever acquired, they supersede this model
projection; the two files must not be conflated.

**Epistemic status:** MODEL_PROJECTION_DECLARED; not a measurement, not
a calibration fit, not evidence for any physical claim.

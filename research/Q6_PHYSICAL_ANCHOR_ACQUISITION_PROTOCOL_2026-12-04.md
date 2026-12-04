# Q6 physical-anchor acquisition protocol

**Purpose:** acquire real coordinate measurements for the affine calibration
(r(q)=o+Pq), with (q\in\{0,1\}^6) and measured (r\in\mathbb R^3).
This document is a metrology protocol, not a claim that an apparatus has
already been measured.

## 1. Freeze the physical correspondence before measuring

Create and archive a drawing or photograph that identifies which physical
fiducial corresponds to each binary Q6 vertex. The mapping from the six
binary coordinates to physical labels must be fixed before collecting data.
Do not relabel vertices after seeing the fit.

Choose one apparatus-fixed Cartesian frame:
- origin: a named, physically reproducible datum;
- +X, +Y, +Z: explicitly marked directions, right-handed;
- length unit: metre;
- measurement target: the same defined point on every fiducial (for example,
  the centre of a target or the intersection of two marked edges).

Record the instrument, calibration certificate/reference, measurement method,
operator, date/time, ambient conditions, and any fixture changes in the
experiment log. Keep raw instrument exports unchanged.

## 2. Anchor design

The affine model has seven unknown geometric basis components per output
coordinate: one offset and six axis vectors. Therefore:
- **minimum for identifiability:** seven unique, affinely independent Q6
  vertices (the all-zero vertex plus the six unit vectors is a simple
  full-rank design);
- **minimum for a residual check:** more than seven anchors;
- **recommended:** measure all 64 vertices when physically accessible. This
  allows the residuals to test the affine model over the complete finite Q6
  vertex set, rather than only interpolating the seven points used to fit it.

If not all vertices are accessible, select a documented subset with more than
seven vertices and verify rank 7 and a reasonable design condition number
before accepting the fit. Do not select points solely because they produce a
visually attractive projection.

The file
`research/data/q6_anchor_measurement_plan_64.csv` enumerates all 64 binary
vertices. Its position columns are deliberately blank. It is a field sheet,
not a valid input file until actual measurements have been entered.

## 3. Measurement sequence

1. Stabilize the apparatus and metrology setup; document the configuration.
2. Establish the coordinate frame and verify its handedness with a known
   reference.
3. Measure the physical fiducial associated with each planned Q6 vertex.
4. Record (x_m,y_m,z_m) in metres without rounding intermediate values.
5. Record uncertainty estimates and instrument resolution in the separate
   experiment log; do not silently treat instrument resolution as total
   measurement uncertainty.
6. Re-measure a subset, including the origin and several widely separated
   vertices, to assess repeatability. Keep replicate observations in the raw
   log; the current CSV loader expects one aggregated coordinate per Q6
   vertex, so any aggregation must be documented and reproducible.
7. Photograph the setup and retain raw files, calibration certificates, and
   the mapping drawing alongside the dataset.

## 4. Fit and acceptance checks

Run `audits.q6_calibration_io.load_q6_calibration_csv(path)`. The current
loader requires columns `q0..q5,x_m,y_m,z_m`, binary Q6 coordinates, unique
vertices, finite positions, and design rank 7.

Review and archive:
- number of measured anchors and design rank;
- design condition number;
- per-anchor residual vectors and RMS/max residuals;
- all-64 projected vertex positions;
- minimum separation of distinct projected vertices;
- all 192 edge lengths and 240 face areas;
- residual patterns versus vertex and acquisition order.

Do not use a universal numerical residual threshold without reference to the
instrument uncertainty and physical scale. Set acceptance limits before
inspecting the final fit, based on the metrology specification and the
apparatus' intended use. A small residual on exactly seven anchors is not
evidence that the affine model is physically adequate.

## 5. Scope and provenance

The fitted (P:\mathbb R^6\to\mathbb R^3) cannot be injective on the whole
ambient space and is not an isometry. The audit can only establish finite-set
properties for the measured Q6 vertices and specified cells. The calibration
does not by itself validate electromagnetic parameters, conductor routing,
inductance approximations, or the physical interpretation of the model.

Never replace missing measurements with synthetic coordinates. Synthetic
datasets belong in tests and must remain clearly labelled as synthetic.

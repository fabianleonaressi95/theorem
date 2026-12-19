# Measured binocular input for T097 on the soccer ball

This module defines an ingestion path for **actual calibrated stereo observations**.
It does not synthesize camera poses or correspondences.

## Input contract

JSON schema identifier: `soccerball-binocular-landmarks-v1`.

- `camera_projection_matrices.left/right`: calibrated 3x4 pinhole projection matrices, in pixel coordinates.
- `reference_landmarks`: material landmark IDs and their 3-D coordinates in the undeformed/reference ball.
- `observations`: one left/right pixel pair for every reference landmark ID.
- `panels`: ordered boundary landmark IDs and one panel-centre landmark ID per panel.
- Every seam vertex and panel centre used in the fan triangulation must be observed in both views. Missing or unmatched landmarks are rejected rather than imputed.

## Computation

1. DLT triangulation from the two calibrated projection matrices.
2. Reprojection residuals in pixels as a first-line calibration/correspondence diagnostic.
3. Per fan triangle, compute the macroscopic material gradient (F_T) from reference to reconstructed current landmarks.
4. Define (G_f) as the reference-area-weighted mean of (F_T) within panel (f), and (D_T=F_T-G_f).
5. Integrate the piecewise-constant (D_T) along centroid–seam-midpoint–centroid dual paths.

The dual integrals are exported as **3-D vectors**. The module deliberately does not silently rotate/project them into the synthetic adapter's target chart. A measured-ball SE(2) lift must provide an explicit, independently checked frame transport on the measured mesh.

## Reproduction

`python -m unittest tests.test_soccerball_measured_binocular_t097 -v`

The tests use a small synthetic calibrated stereo fixture only to verify DLT, reprojection, decomposition, and validation. They are not empirical evidence.

Status: NUMERIC pipeline validation; real-ball Frank/Burgers charges OPEN until calibrated images, correspondences, reference geometry, and camera matrices are supplied.

# Supplied synthetic stereo fixture for the soccer-ball T097 pipeline

This fixture transcribes the user's five 3-D landmark coordinates and left/right pixel observations, together with the supplied 3x4 pinhole projection matrices.

## Camera model

- Image size: 1920 x 1080 px.
- Intrinsics: fx = fy = 1400 px; principal point (960, 540) px.
- Left camera: P_L = K[I|0].
- Right camera: P_R = K[I|(-0.3452, 0, 0)].
- Baseline: 0.3452 m along world X.

## Landmark data and panel fan

The five supplied points are retained with their IDs: V_01, V_02, P_03, S_12, H_08. The single-panel fan uses these five in cyclic order S_12, P_03, H_08, V_01, V_02. The panel centre C_00 is the arithmetic centroid of the five supplied 3-D points and is explicitly marked as a derived synthetic landmark, not a measured point from the user's table. Its pixel observations are generated using the table-consistent disparity.

## Disparity inconsistency preserved as a test

The supplied right-image coordinates all encode a common disparity of 322.15 px. The supplied matrices and baseline imply

\[
d = f_x B/Z = 1400(0.3452)/1.5 = 322.186666\ldots\;\mathrm{px}.
\]

The fixture does not silently alter either source. It stores the matrices exactly as supplied and stores the table observations exactly as supplied. DLT therefore recovers a depth near 1.5001707 m rather than exactly 1.5 m. This is the expected consequence of the approximately 0.0367 px disparity discrepancy. Reprojection remains essentially exact because DLT fits the supplied image observations; that does not make the camera/table pair mutually consistent with the stated 3-D reference coordinates.

## Interpretation

This is a deterministic synthetic input test for the measured-binocular ingestion code. It is not a real calibration file, not raw camera imagery, and not empirical evidence about the physical soccer ball. Since all supplied points and the derived centre lie in one plane and the table disparity is common, this fixture tests stereo triangulation and the T097 pipeline's planar affine null behaviour; it does not demonstrate nonzero physical Burgers content.

Status: NUMERIC synthetic fixture; empirical stereo calibration and physical Frank/Burgers charges remain OPEN.

# Binocular stereo beyond a single plane: depth layers and homography failure

## Scope

This audit extends the preceding planar conic/Pascal experiment to a calibrated,
rectified pinhole pair with a non-constant scene depth. It is a synthetic
geometric calculation, not a physiological model and not a test on human data.

Let the camera centers be
\[
C_L=(-b/2,0,0),\qquad C_R=(b/2,0,0),
\]
with parallel optical axes along +z. A scene point
\(X=(X,Y,Z)\), with \(Z>0\), projects to
\[
x_L=\left(\frac{X+b/2}{Z},\frac YZ,1\right)^T,\qquad
x_R=\left(\frac{X-b/2}{Z},\frac YZ,1\right)^T.
\]

## 1. Why the plane homography fails off-plane

For the plane \(Z=Z_0\), the exact left-to-right homography is
\[
H_{R\leftarrow L}(Z_0)=
\begin{pmatrix}
1&0&-b/Z_0\\
0&1&0\\
0&0&1
\end{pmatrix}.
\]
For a point at arbitrary depth \(Z\), the true horizontal disparity is
\[
d=u_L-u_R=\frac bZ.
\]
Applying the reference-plane homography predicts disparity \(b/Z_0\).
Thus its horizontal image-coordinate error is exactly
\[
e_u=\left|\frac bZ-\frac b{Z_0}\right|
=b\left|\frac1Z-\frac1{Z_0}\right|.
\]
It vanishes on the reference plane and is nonzero off it (for \(b\ne0\)).
Therefore a single plane-induced homography cannot map a general
multi-depth scene. A collection of depth layers has a different homography
for each layer.

## 2. What survives: epipolar geometry

For the rectified pair, with translation \(t=(b,0,0)^T\), one may take
\[
F=[t]_\times=
\begin{pmatrix}
0&0&0\\
0&0&-b\\
0&b&0
\end{pmatrix},
\qquad x_R^T F x_L=0.
\]
This incidence relation holds for every correctly paired finite 3-D point,
regardless of depth. It constrains a right-image candidate to its epipolar
line; it does not, by itself, select a unique match along that line.

## 3. Depth is encoded by disparity

In this noiseless rectified model,
\[
Z=\frac b{u_L-u_R}.
\]
The audit triangulates depth from disparity and checks recovery against the
synthetic ground truth. This is exact only under the stated calibrated
pinhole assumptions and nonzero disparity; noise, calibration error,
occlusion and correspondence errors change the problem.

## 4. Pascal's theorem: the precise domain

Pascal's theorem is a theorem in a projective plane: six points on one
nondegenerate conic have the three opposite-side intersections collinear.
A conic is planar. Each constant-depth ellipse in this experiment is a
planar conic, and its image in each eye is a conic, so Pascal applies
separately in both images.

A six-point set sampled at varying depths is not, in general, one planar
conic. We therefore do **not** apply Pascal to the mixed-depth six-tuple.
Pascal remains a valid within-conic incidence test, but it is not a
general-purpose binocular matching rule and does not replace epipolar
geometry or depth estimation.

## 5. Relation to Panum and Citti–Sarti

The order of operations remains:
1. establish candidate correspondence using image evidence and calibrated
   epipolar geometry (plus a plane homography only where planarity is justified);
2. estimate disparity/depth;
3. evaluate a Panum tolerance gate using a separately calibrated covariance;
4. only then lift the accepted pair into a binocular cortical/association-field
   model.

The present audit does not calibrate Panum's area, establish a universal
Gaussian law, or prove that a Citti–Sarti kernel performs correspondence.
Those are distinct empirical/modeling tasks.

## Epistemic status

- **PROVED (within the stated camera model):** the plane homography formula,
  its depth-dependent residual, the rectified epipolar constraint, and the
  disparity-depth relation.
- **NUMERIC:** finite-precision checks on two planar conic layers and one
  mixed-depth synthetic scene.
- **OPEN:** robust matching in real images, calibration/noise propagation,
  psychophysical estimation of Panum covariance, and integration/validation
  with binocular cortical data.

## Reproducibility

Run:
\x60\x60\x60bash
python -m scripts.audits.binocular_3d_depth_homography_audit
pytest -q tests/test_binocular_3d_depth_homography_audit.py
\x60\x60\x60

Files:
- \x60scripts/audits/binocular_3d_depth_homography_audit.py\x60
- \x60tests/test_binocular_3d_depth_homography_audit.py\x60

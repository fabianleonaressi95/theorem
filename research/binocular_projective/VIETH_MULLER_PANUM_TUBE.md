# Vieth–Müller horopter and Panum disparity tube

## Geometry and convention

Let the two eye centres be
\[
C_L=(-a,0,0),\qquad C_R=(a,0,0),\qquad b=2a,
\]
and let the symmetric fixation point be \(F=(0,0,f)\), with \(f>0\).
The horizontal Vieth–Müller horopter is the circle through \(C_L,C_R,F\)
in the plane \(y=0\).

Its centre is \(M=(0,0,c)\), where equidistance gives
\[
a^2+c^2=(f-c)^2
\quad\Longrightarrow\quad
\boxed{c=\frac{f^2-a^2}{2f}}.
\]
The radius is
\[
\boxed{R=\sqrt{a^2+c^2}=\frac{f^2+a^2}{2f}}.
\]
Thus
\[
x^2+(z-c)^2=R^2,\qquad y=0,
\]
with parameterization
\[
H(\phi)=(R\sin\phi,0,c+R\cos\phi).
\]
Only the visible front arc \(z>0\) is used for retinal calculations.

## Retinal disparity

For each eye, compute azimuth/elevation of the ray to a scene point and
subtract the corresponding fixation-ray angles. Call these fovea-relative
eccentricities \(e_L(X),e_R(X)\in\mathbb R^2\). Define
\[
\boxed{\delta(X)=e_L(X)-e_R(X)}.
\]
On the visible Vieth–Müller arc, \(\delta(H(\phi))=0\), up to numerical
roundoff. The subtraction is performed after referencing each eye to its
own fixation direction; it is not a subtraction of unreferenced world angles.

## Panum tube and its physical thickness

For a positive-definite covariance \(\Sigma\), use the model gate
\[
W_\Sigma(X)=\exp\!\left(-\frac12\delta(X)^T
\Sigma^{-1}\delta(X)\right).
\]
The confidence region
\[
\delta(X)^T\Sigma^{-1}\delta(X)\leq k^2
\]
pulls back to a three-dimensional disparity tube around the horopter. It
need not have constant Euclidean thickness.

For a unit scene-space direction \(\nu\) transverse to the horopter, set
\[
J_\nu=\left.\frac{d}{ds}\delta(H+s\nu)\right|_{s=0}.
\]
The first-order k-sigma half-width along that direction is
\[
\boxed{w_k(H,\nu)=\frac{k}{\sqrt{J_\nu^T\Sigma^{-1}J_\nu}}}.
\]
The script estimates this derivative by centred finite differences in two
directions: the horizontal radial normal to the circle and the vertical
scene direction. These are directional widths, not a claim that the full
cross-section is circular or isotropic.

At the exact fixation point, the first derivative of vertical disparity
along the vertical scene direction vanishes by symmetry. The code reports
that directional first-order width as null (degenerate at first order);
a higher-order expansion is needed there. This is a geometric degeneracy,
not evidence of an infinite physiological Panum region.

The implementation uses an illustrative isotropic angular covariance with
standard deviation 0.25 degrees. It is not a physiological estimate.
Real Panum tolerance depends on eccentricity, stimulus, observer and
direction; calibration is OPEN.

## Reproducibility and epistemic status

Run:
\x60\x60\x60bash
python -m scripts.audits.binocular_vieth_muller_panum_tube
pytest -q tests/test_binocular_vieth_muller_panum_tube.py
\x60\x60\x60

- **PROVED (geometry):** centre/radius formula for the circle through the
  symmetric eye centres and fixation point.
- **NUMERIC:** zero disparity on the visible arc, nonzero disparity off it,
  and local directional-width estimates in the pinhole model.
- **MODEL CHOICE:** Gaussian Panum gate and covariance.
- **OPEN:** empirical Panum calibration, non-symmetric eye geometry,
  vertical misalignment, eye rotations, optical aberrations and cortical
  validation.

Files:
- \x60scripts/audits/binocular_vieth_muller_panum_tube.py\x60
- \x60tests/test_binocular_vieth_muller_panum_tube.py\x60

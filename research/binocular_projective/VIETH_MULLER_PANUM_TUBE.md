# Vieth–Müller horopter and Panum disparity tube

## Geometry and convention

Let the two eye centres be
\[
C_L=(-a,0,0),\qquad C_R=(a,0,0),\qquad b=2a,
\]
and let the symmetric fixation point be \(F=(0,0,f)\), with \(f>0\).
The horizontal Vieth–Müller horopter is the circle through \(C_L,C_R,F\)
in the plane \(y=0\).

Its centre is \(M=(0,0,c)\), where equidistance from an eye and the fixation
point gives
\[
a^2+c^2=(f-c)^2
\quad\Longrightarrow\quad
\boxed{c=\frac{f^2-a^2}{2f}}.
\]
The radius is
\[
\boxed{R=\sqrt{a^2+c^2}=\frac{f^2+a^2}{2f}}.
\]
Thus the circle equation and a parameterization are
\[
x^2+(z-c)^2=R^2,\qquad y=0,
\]
\[
H(\phi)=(R\sin\phi,0,c+R\cos\phi).
\]
Only the visible front arc \(z>0\) is used for the retinal calculation.

## Retinal disparity convention

For each eye, compute azimuth/elevation of the ray to a scene point and
subtract the corresponding fixation-ray angles. Write these fovea-relative
eccentricities as \(e_L(X),e_R(X)\in\mathbb R^2\). In this symmetric
geometry, corresponding horizontal and vertical retinal eccentricities
are equal, so define the signed disparity residual
\[
\boxed{\delta(X)=e_L(X)-e_R(X)}.
\]
On the visible Vieth–Müller arc, \(\delta(H(\phi))=0\) (up to numerical
roundoff). This is a more precise statement than saying that the two
absolute azimuths are equal: the comparison is made after each eye's own
fixation direction has been subtracted.

## Panum as a tube in disparity space

Given a positive-definite covariance \(\Sigma\), a convenient model gate is
\[
W_\Sigma(X)=\exp\!\left(-\frac12\delta(X)^T
\Sigma^{-1}\delta(X)\right).
\]
A fixed confidence contour
\[
\delta(X)^T\Sigma^{-1}\delta(X)\leq k^2
\]
pulls back from the two-dimensional retinal-disparity plane to a
three-dimensional region around the horopter. It is therefore a
**disparity tube**, not generally a Euclidean tube of constant radius around
the circle. Its physical thickness can vary with horopter position and
with the local Jacobian of the disparity map.

The implementation uses an illustrative isotropic angular covariance
with standard deviation 0.25 degrees. This is solely a numerical example,
not a physiological estimate of Panum's area. Real tolerance depends on
eccentricity, stimulus, observer, and direction; calibration is OPEN.

## Reproducibility and epistemic status

Run:
\x60\x60\x60bash
python -m scripts.audits.binocular_vieth_muller_panum_tube
pytest -q tests/test_binocular_vieth_muller_panum_tube.py
\x60\x60\x60

- **PROVED (geometry):** centre/radius formula for the circle through the
  symmetric eye centres and fixation point.
- **NUMERIC:** zero retinal-disparity residual on the visible arc, nonzero
  residual off the horopter, and finite-difference estimates of local
  physical tube thickness in the chosen pinhole model.
- **MODEL CHOICE:** Gaussian Panum gate and covariance.
- **OPEN:** empirical Panum calibration, non-symmetric eye geometry,
  vertical misalignment, eye rotations, optical aberrations and cortical
  validation.

Files:
- \x60scripts/audits/binocular_vieth_muller_panum_tube.py\x60
- \x60tests/test_binocular_vieth_muller_panum_tube.py\x60

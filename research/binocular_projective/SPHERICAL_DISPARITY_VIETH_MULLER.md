# Binocular S² direction maps, Vieth–Müller horopter and Panum weighting

## Geometry

Use world coordinates (x horizontal, y vertical, z depth). The two ideal eye centres are
\[
C_L=(-b/2,0,0),\qquad C_R=(b/2,0,0),
\]
with fixation point \(F=(0,0,f)\). Each eye maps a scene point \(X\ne C_e\) to a unit direction
\[
d_e(X)=\frac{X-C_e}{\|X-C_e\|}\in S^2.
\]
Thus the two eyes induce two distinct direction spheres. These are spaces of rays, not anatomical spherical retinas.

At fixation, choose a local orthonormal tangent frame \((h_e,v_e)\) and forward direction \(f_e\). The angular chart is
\[
\alpha_e=\operatorname{atan2}(d_e\cdot h_e,d_e\cdot f_e),\quad
\beta_e=\operatorname{atan2}(d_e\cdot v_e,\sqrt{(d_e\cdot f_e)^2+(d_e\cdot h_e)^2}).
\]
The disparity convention is \(\delta=(\alpha_L-\alpha_R,\beta_L-\beta_R)\), with both horizontal axes oriented by the same world-x convention.

## Vieth–Müller circle

For symmetric eyes and a midline fixation point, the ideal Vieth–Müller circle is the circle in the horizontal plane through \(C_L,C_R,F\). If \(c=b/2\), its centre on the depth axis is
\[
z_0=\frac{f^2-c^2}{2f},\qquad R=\sqrt{c^2+z_0^2}.
\]
The visible arc is the part with \(z\ge0\). In this ideal geometry its points have equal horizontal retinal angular coordinates and hence zero horizontal disparity (up to numerical precision). This is an ideal horopter, not the full empirical horopter.

## Panum region

A simple illustrative weighting is
\[
w(\delta)=\exp\left[-\frac12\left(\frac{\delta_h^2}{\sigma_h^2}+\frac{\delta_v^2}{\sigma_v^2}\right)\right].
\]
The parameters \(\sigma_h,\sigma_v\) are not universal constants here: they must be estimated from psychophysical data and depend on stimulus and viewing conditions. The Gaussian is a modelling choice, not Panum's empirical law.

## Numerical audit

The Python audit computes both unit direction maps, the local retinal angular coordinates, disparity on the ideal Vieth–Müller arc, an off-horopter control grid and the illustrative Panum weights. Tests cover unit directions, zero disparity on the visible horopter arc, nonzero disparity off the arc, and kernel bounds.

## Epistemic status

- **PROVED (analytic geometry):** the two direction maps take values in \(S^2\); the circle is uniquely determined by the two symmetric eye centres and midline fixation; the ideal zero-disparity property follows from the inscribed-angle relation.
- **NUMERIC:** finite-sample implementation and off-horopter control.
- **CONDITIONAL:** correspondence between these ideal angular coordinates and measured retinal coordinates requires an optical eye model and calibration.
- **OPEN:** empirical Panum region, asymmetric eyes, eccentric fixation, retinal distortion, and cortical matching.

This is the geometry-to-disparity interface needed before coupling to Citti–Sarti association fields. It does not yet introduce Pascal conics or cortical dynamics.

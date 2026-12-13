# Oblique spherical cut, chord hinge, and octant coverage

**Status: NUMERIC / testable geometric construction.**

## 1. Cut the sphere into two pieces first

The equatorial cut z=0 is unsuitable for an eight-octant experiment because its rim lies on a coordinate plane. Use an oblique plane
\[
\Pi_n=\{x\in\mathbb R^3:n\cdot x=0\},\qquad n=(1,1,1)/\sqrt3
\]
(or another generic normal). This divides the ordinary sphere into two distinct hemispherical pieces. The common rim is
\[
C_0(t)=R(u\cos t+v\sin t),
\]
where \((u,v,n)\) is an orthonormal frame.

## 2. Move one piece while retaining actual contact

Choose two distinct points on the rim:
\[
p_\pm=R(u\cos\delta\pm v\sin\delta),\quad 0<\delta<\pi/2.
\]
Their chord defines a hinge axis with direction \(w=(p_+-p_-)/\|p_+-p_-\|\) and pivot \(a=(p_++p_-)/2\). Rotate the second hemispherical piece by angle \(\theta\) about this chord:
\[
Q=\operatorname{Rot}(w,\theta),\qquad c=a-Qa.
\]
Thus its moved rim is
\[
C_1(t)=c+RQ(u\cos t+v\sin t).
\]
Because the rigid motion fixes the hinge line, both \(p_+\) and \(p_-\) remain common points of the two 3D rims. This is stronger than merely intersecting their projections: there are two exact spatial contacts, up to floating-point tolerance. The moved circle's centre is translated by the induced vector \(c\), while its plane is tilted.

## 3. Mandatory octant condition

For each circle, sample its 3D points and count strict Cartesian octants, excluding samples on coordinate planes:
\[
N_{\mathrm{oct}}(C_i)=
\#\{(\operatorname{sgn}x,\operatorname{sgn}y,\operatorname{sgn}z):
(x,y,z)\in C_i,\ xyz\ne0\}.
\]
Accept only configurations satisfying
\[
\boxed{N_{\mathrm{oct}}(C_0)\ge4,\qquad N_{\mathrm{oct}}(C_1)\ge4.}
\]
For the default oblique normal, both the fixed and hinged circles visit at least six strict octants in the reference configuration. Each circle is checked independently; the condition is not inferred from the other circle.

## 4. Projection and triangles

Project the two rims orthogonally to xy. Their images are ellipses in general. Solve the projected intersection equations and report, at every root:
- projected residual;
- true 3D rim-to-rim gap;
- triangle with vertices at the two projected rim centres and the crossing;
- signed area, side lengths, angles and quadrant.

The two hinge endpoints must appear among the projected crossings, except in degenerate projections where distinct 3D points collapse to the same image. Other projected crossings may have nonzero spatial gap and must not be called physical contacts.

A parameter scan varies \(\delta\) and \(\theta\), rejecting any configuration where either rim visits fewer than four strict octants. This directly studies how the two cut spherical parts approach, tilt, translate, and intersect while preserving two actual 3D rim contacts.

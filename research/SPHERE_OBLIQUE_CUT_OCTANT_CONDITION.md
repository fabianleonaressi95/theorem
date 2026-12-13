# Oblique spherical cut and octant coverage condition

**Status: NUMERIC / testable geometric constraint.**

The equatorial cut z=0 is unsuitable for an eight-octant experiment: its entire rim lies on a coordinate plane and therefore belongs to no strict open octant. Replace it with an oblique plane
\[
\Pi_n=\{x\in\mathbb R^3:n\cdot x=0\},\qquad n\not\parallel e_x,e_y,e_z.
\]
The original sphere is cut into two distinct hemispherical pieces along this plane. Their common rim is the great circle
\[
C_0(t)=R(u\cos t+v\sin t),
\]
where \((u,v,n)\) is an orthonormal frame. Keep one piece fixed and move the other rigidly:
\[
C_1(t)=c+RQ(u\cos t+v\sin t),\qquad Q\in SO(3).
\]

For each rim, count the strict Cartesian octants visited by a dense parameter sample, excluding coordinate-plane boundary samples:
\[
N_{\mathrm{oct}}(C_i)=
\#\{(\operatorname{sgn}x,\operatorname{sgn}y,\operatorname{sgn}z):
(x,y,z)\in C_i,\ xyz\ne0\}.
\]
The experiment accepts a configuration only if
\[
\boxed{N_{\mathrm{oct}}(C_0)\ge4,\qquad
N_{\mathrm{oct}}(C_1)\ge4.}
\]
For the generic oblique normal \(n=(1,1,1)/\sqrt3\), the centred great circle visits six strict octants (the two sign patterns with all signs equal are excluded). The moved circle is checked independently; coverage is not assumed to survive arbitrary translation.

Project the two rims to the observation plane and solve for projected ellipse intersections. Every root must retain two residuals: projected mismatch and actual 3D rim separation. A crossing in the projection is not a spatial contact unless the latter is zero within tolerance.

At each projected crossing form the triangle with vertices equal to the two projected rim centres and the crossing point. Record signed area, side lengths, angles, quadrant, and the source-rim octant labels. The octant condition is a precondition on each whole circle, not a claim that every intersection point lies in four octants.

A numerical scan must reject, rather than silently accept, any configuration where either rim visits fewer than four strict octants.

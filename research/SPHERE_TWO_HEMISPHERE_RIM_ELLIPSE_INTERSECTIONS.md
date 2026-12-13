# Two rigidly moved spherical hemispheres: projected boundary-ellipse intersections

**Status: NUMERIC / exploratory model.** This note defines a reproducible geometry experiment. It does not claim that a projection intersection is an intrinsic intersection of the spherical surfaces.

## 1. Geometry: cut first, move second

Start from the ordinary sphere
\[
S_R=\{(x,y,z):x^2+y^2+z^2=R^2\}.
\]
Cut it by the equatorial plane \(z=0\), obtaining two distinct closed hemispherical parts
\[
H_+=S_R\cap\{z\geq0\},\qquad H_-=S_R\cap\{z\leq0\}.
\]
Their common cutting rim is the circle \(q(t)=R(\cos t,\sin t,0)\). Treat the two hemispheres as separate rigid pieces. Fix \(H_+\); move \(H_-\) by a rigid motion \(x\mapsto Qx+c\), where \(Q\in SO(3)\) and \(c\in\mathbb R^3\).

This order matters: the sphere is actually divided into two parts before either part is moved. The two rims are then distinct spatial circles.

## 2. Projection produces ellipses

Project both rims orthogonally to the observation plane \(z=0\), with \(P(x,y,z)=(x,y)\). The fixed rim is a circle. The moved rim is parametrized by
\[
e_-(t)=P(c+RQ(\cos t,\sin t,0)).
\]
Writing \(u=RQe_x\), \(v=RQe_y\), its image is
\[
E_-(t)=P(c)+P(u)\cos t+P(v)\sin t.
\]
This is an ellipse (possibly degenerate if the moved rim plane is edge-on). It is not a new spherical section: it is the orthographic image of the rim of the moved lower hemisphere.

The experiment therefore studies the intersection of the two projected boundary ellipses, while retaining the two hemispheres as the 3D objects that generated them.

## 3. Triangles and sector bookkeeping

For every isolated intersection point \(p_j\) of the two projected rims, let \(o_+\) and \(o_-\) be the projected centers of the two rim circles. The projected triangle is
\[
T_j=(o_+,o_-,p_j).
\]
Its signed area, side lengths, angles, and degeneracy are recorded. The upper/lower hemisphere labels provide two oriented *bookkeeping copies* of this same projected triangle; they are not two different planar triangles. The common base is \(|o_+-o_-|\).

The projection plane has four open quadrants. Pairing each quadrant with the source hemisphere label \(+\) or \(-\) gives eight labelled sectors. A projected intersection on an axis is assigned to the corresponding boundary stratum, not double-counted as an interior point of two sectors.

For a triangle with vertices \(a,b,p\), use
\[
A_{\rm signed}=\tfrac12\det(b-a,p-a),\quad
\ell=(|a-b|,|b-p|,|p-a|).
\]
Angles are computed from the cosine rule with clipping to \([-1,1]\).

## 4. Parameters and continuation

Use relative translation \(c=(d_x,d_y,d_z)\) and a rotation \(Q=R_z(\gamma)R_y(\beta)R_x(\alpha)\). Sweep one parameter at a time initially:
- separation: \(d_x\);
- tilt: \(\beta\) (then \(\alpha,\gamma\));
- vertical offset: \(d_z\).

Track intersections by nearest-neighbour continuation in parameter order. Detect a birth/death event when a pair of roots coalesces; do not silently interpolate through a change in intersection count. For projected ellipses, up to four real intersections may occur.

## 5. Essential distinction: projected versus intrinsic intersections

Two non-coplanar circles in 3D generally have zero or one common point (and special configurations can have two); their projections can intersect even when the 3D circles do not. Thus every reported point must carry both:
1. the 2D projected-ellipse residual;
2. the 3D rim-to-rim distance after matching the two circle parameters.

A projected crossing with nonzero 3D mismatch is a projection crossing, not a physical contact of the rims. A genuine 3D contact requires the 3D distance to vanish within the declared numerical tolerance.

## 6. Moments and convergence

For each triangle, compute area and vertex-based moments only as discrete geometric diagnostics. If a continuous surface or curve moment is desired, specify its measure explicitly (uniform arclength, spherical area, or projected area); these are not interchangeable. In particular, do not infer a spherical mass distribution from uniform sampling of the projected ellipse.

## 7. Validation cases

1. **Coincident hemispheres:** \(Q=I,c=0\). Projected rims coincide; intersection is non-isolated, so the isolated-root solver must report a degeneracy rather than invent a finite set of points.
2. **Pure in-plane translation:** \(Q=I,c=(d,0,0)\). For \(0<d<2R\), the projected circles meet in two points \((d/2,\pm\sqrt{R^2-d^2/4})\).
3. **Pure tilt:** \(c=0,Q=R_y(\beta)\). The projected lower rim is an ellipse with semiaxes \(R|\cos\beta|,R\), with orientation determined by the chosen rotation convention.
4. **Separated projections:** sufficiently large \(|P(c)|\) gives no projected intersections.

The first deliverable is a parameter sweep with intersection count, projected and 3D residuals, and triangle metrics. Only after these checks should more elaborate spherical cuts or non-rigid deformations be introduced.

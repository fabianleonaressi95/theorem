# Jessen vertex-centred sphere pair gives a canonical Vesica

**Status:** EXACT_COORDINATE / EXACT_METRIC. The construction below is a geometric consequence of the standard Jessen coordinate model. It is not a claim that the second sphere is part of the polyhedron.

## 1. Jessen circumsphere

Use the twelve vertices obtained by cyclically permuting the coordinates of
\[
(\pm2,\pm1,0).
\]
For every vertex \(v\),
\[
|v|^2=2^2+1^2=5,
\qquad R_J=|v|=\sqrt5.
\]
Thus the origin \(O\) is the centre of the circumsphere of Jessen and every Jessen vertex lies on that sphere.

## 2. Canonical choice of the second centre

Choose any Jessen vertex \(v\). Take two equal spheres of radius
\[
R=\sqrt5:
\]
one centred at \(O\), the other centred at \(v\). Their centre separation is not an extra parameter:
\[
d=|Ov|=\sqrt5=R.
\]
The construction is therefore selected by the Jessen vertex set itself. Since the Jessen icosahedron is vertex-transitive, the twelve choices of \(v\) are symmetry-equivalent. Opposite vertices define the same unoriented axis, giving six axes.

## 3. Exact Vesica section

The two sphere equations are
\[
|x|^2=5,
\qquad |x-v|^2=5.
\]
Subtracting them gives the radical plane
\[
x\cdot v=\frac{|v|^2}{2}=\frac52.
\]
It is perpendicular to \(Ov\) and passes through the midpoint \(v/2\).

The intersection circle has radius \(r\) satisfying
\[
r^2=R^2-\left(\frac d2\right)^2
=5-\frac54=\frac{15}{4},
\qquad r=\frac{\sqrt{15}}2.
\]
Its diameter, which is the common chord in an axial two-dimensional section, is
\[
\boxed{2r=\sqrt{15}}.
\]
The angle subtended by that chord at either sphere centre is
\[
2\arccos\left(\frac{d}{2R}\right)
=2\arccos\left(\frac12\right)
=\boxed{120^\circ}.
\]
This is precisely the classical equal-circle Vesica condition.

## 4. What is and is not proved

- **EXACT_COORDINATE:** all twelve Jessen vertices have squared norm 5.
- **EXACT_METRIC:** for every vertex-centred choice, the two equal spheres have radius and centre separation \(\sqrt5\); the radical plane and intersection-circle radius above follow exactly.
- **SYMMETRY:** vertex-transitivity makes all twelve choices equivalent; antipodal choices share one unoriented axis.
- **NOT CLAIMED:** the translated sphere is not a constituent of Jessen, and the Vesica is not asserted to be a face or a subregion of the polyhedron. It is a canonical construction from its centre and vertex orbit.
- **NEXT GEOMETRIC QUESTION:** determine whether the six unoriented vertex axes and their Vesica radical planes induce a useful incidence structure on the Jessen faces, edges, or the projected double-hexagon.

The construction uses no fitted length or phase: the radius and centre separation are both fixed by the same exact Jessen vertex norm.

# Neusis heptagon, vesica apices, and the two distinct meanings of nine

**Companion to PR #1966.**  
**Status:** exact algebraic and polyhedral identities. The Neusis construction is an exact classical construction with a marked straightedge; it is not a straightedge-and-compass construction.

## 1. Why the regular heptagon is not straightedge-and-compass constructible

Let
\[
x=2\cos(2\pi/7).
\]
Using \(1+\zeta+\cdots+\zeta^6=0\), with \(\zeta=e^{2\pi i/7}\), or the triple-angle identities, one obtains
\[
\boxed{x^3+x^2-2x-1=0.}
\]
This polynomial is irreducible over \(\mathbb Q\) (it has no rational root), so \(x\) has algebraic degree three. A real number constructible by straightedge and compass has degree over \(\mathbb Q\) equal to a power of two. Therefore \(2\cos(2\pi/7)\), and hence the exact regular heptagon, is not straightedge-and-compass constructible.

The prime \(7\) is a Pierpont prime, since \(7=2\cdot3+1\), but is not a Fermat prime. This is consistent with the classical constructibility criterion for regular polygons.

## 2. Exact Neusis construction

A marked straightedge (Neusis) allows a segment of prescribed length to be fitted between two given lines while its endpoints slide on those lines. The classical Archimedean/Vietian construction produces an isosceles triangle with angles
\[
\frac{\pi}{7},\quad\frac{3\pi}{7},\quad\frac{3\pi}{7}.
\]
The vertex angle is \(\pi/7\); its equal sides and base determine the chord subtending central angle \(2\pi/7\). On a circle of radius \(R\), the exact heptagon side is
\[
\boxed{s=2R\sin(\pi/7).}
\]
After obtaining this chord by Neusis, step it around the circumcircle seven times. The result is exact, subject to the ideal geometric model of the marked straightedge.

For comparison, the common drafting approximation \(s_{\rm app}=R\sqrt3/2\) is close but not exact:
\[
2\sin(\pi/7)\approx0.867767,\qquad
\sqrt3/2\approx0.866025.
\]
The difference is approximately \(0.001742R\). It must not be substituted into exact spectral or incidence identities.

## 3. The vesica supplies the two apices

Take two equal circles of radius \(R\), with centers
\[
O_1=(-R/2,0),\qquad O_2=(R/2,0).
\]
Their intersections are
\[
A=(0,\sqrt3R/2),\qquad B=(0,-\sqrt3R/2),
\]
and their common lens has centroid at the origin. Regard the circle plane as the \(xz\)-plane in \(\mathbb R^3\), with the common chord on the \(z\)-axis. The lens centroid is
\[
G_V=(0,0,0).
\]
The two intersection points are therefore symmetric candidate apices on the axis normal to the heptagon's equatorial plane.

Choose any equatorial radius \(\rho>0\), and set
\[
V_k=\left(\rho\cos\frac{2\pi k}{7},
\rho\sin\frac{2\pi k}{7},0\right),\quad k=0,\ldots,6,
\]
\[
N=A_3=(0,0,\sqrt3R/2),\qquad
S=B_3=(0,0,-\sqrt3R/2).
\]
This is a heptagonal bipyramid whose two apices are exactly the two vesica intersection points, after the stated embedding and axis choice.

The vertex barycenter is exactly the vesica centroid:
\[
\frac19\left(\sum_{k=0}^6V_k+N+S\right)=0,
\]
because the regular heptagon sums to zero and the two apices cancel. This is a genuine nine-point geometric construction: seven Singer/Fano-labelled equatorial points plus two vesica intersection apices. The scale \(\rho\) is free; the vesica fixes the apex height \(h=\sqrt3R/2\).

The bipyramid has 9 vertices, 21 edges (7 equatorial and 14 lateral), and 14 triangular faces. Its Euler characteristic is
\[
9-21+14=2.
\]
Its face-adjacency dual graph is \(C_7\square K_2\).

## 4. Fano incidence and the number 21

The Fano plane has seven points, seven lines, and 21 incident point-line flags: each of the seven lines contains three points. The bipyramid has 21 edges. A Singer-equivariant bijection between the 21 Fano flags and the 21 bipyramid edges can be chosen in the previously studied cyclic model.

This is a correspondence of sets with cyclic action, not an incidence-preserving identification of the Fano plane with the bipyramid's vertex-edge-face incidence structure. The earlier exhaustive extension check found no incidence-preserving extension in the tested setup (0 of 98 candidates). Thus the shared number 21 is structurally organized by the Singer action, but does not make the two incidence geometries isomorphic.

The 14 triangular face barycenters can also be paired across the north-south exchange and folded to seven equatorial barycentric points. This removes the vertical exchange-odd covariance mode. It is a barycentric compatibility construction, not an identification of the 14 faces with Fano points.

## 5. Keep the two meanings of nine separate

There are two exact appearances of \(9\), and they must not be conflated.

**Geometric nine:** the bipyramid has \(7+2=9\) vertices: seven equatorial points and two vesica apices.

**Spectral nine:** for the Fano point-line incidence matrix \(B\),
\[
BB^{\mathsf T}=2I_7+J_7.
\]
The all-ones vector has eigenvalue \(9\), with multiplicity one; the centered six-dimensional subspace has eigenvalue \(2\), with multiplicity six. In the extended eight-state factor, the spectrum is \(9^{(1)},2^{(6)},0^{(1)}\).

The numerical equality between the geometric vertex count and the spectral eigenvalue is not, by itself, a theorem identifying the two objects. A valid bridge must be an explicitly defined operator or equivariant map.

## 6. Compatibility with the Singer Fourier construction

The seven equatorial points \(V_k\) are precisely the planar Singer Fourier orbit, translated to the vesica centroid and embedded in \(z=0\). The two apices are additional geometric points supplied by the vesica chord endpoints. Hence the nine-vertex configuration is an extension of the seven-point Fourier orbit, not a nine-dimensional Fourier representation.

The full \(GL(3,2)\) still acts on the Fano incidence labels, while the planar regular heptagon carries the Singer \(C_7\) action. The marked-straightedge construction realizes the heptagon geometrically, but does not enlarge its planar Euclidean symmetry group to \(GL(3,2)\).

## 7. Exact status

- **EXACT_ALGEBRAIC:** \(2\cos(2\pi/7)\) has irreducible cubic polynomial \(x^3+x^2-2x-1\); straightedge and compass alone do not construct the regular heptagon.
- **EXACT_NEUSIS:** the marked-straightedge construction gives the exact side \(2R\sin(\pi/7)\).
- **EXACT_VESICA:** the chord endpoints are at \(\pm\sqrt3R/2\) from the lens centroid when center separation is \(R\).
- **EXACT_POLYHEDRAL:** the resulting bipyramid has \((V,E,F)=(9,21,14)\), Euler characteristic 2, and vertex barycenter at the vesica centroid.
- **EXACT_COMBINATORIAL_CORRESPONDENCE:** 21 Fano flags and 21 bipyramid edges admit the stated Singer-equivariant set bijection.
- **NOT CLAIMED:** a Fano-incidence isomorphism with the bipyramid; an equality between the geometric count 9 and the Fano Gram eigenvalue 9 beyond their separate definitions; exact straightedge-and-compass constructibility.

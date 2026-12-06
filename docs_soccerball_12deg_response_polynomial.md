# Soccer-ball curvature wedges and the RGS response polynomial

## Exact local geometry

The truncated icosahedron has 60 vertices. At every vertex, one regular pentagon and two regular hexagons meet. Their face-interior angles are

\[
\alpha_5=108^\circ,\qquad \alpha_6=120^\circ.
\]

The polyhedral angle defect at every vertex is therefore

\[
\delta_v=360^\circ-(108^\circ+120^\circ+120^\circ)=12^\circ.
\]

Consequently,

\[
\sum_v\delta_v=60\cdot12^\circ=720^\circ=4\pi.
\]

This is the discrete Gauss--Bonnet identity for the spherical polyhedral surface. The Euler data are V=60, E=90, F=32 and V-E+F=2.

## From the 12-degree wedge to 120 and 240

The 12-degree defect partitions a full turn into

\[
m=\frac{360^\circ}{12^\circ}=30
\]

defect-sized angular units. The truncated icosahedron has two vertices per such unit in this count, so

\[
V=2m=60.
\]

It follows exactly that

\[
120=4m=2V,\qquad 240=8m=4V.
\]

Thus the proposed response polynomial is the vertex-normalized linear/quadratic expression

\[
f_V(x)=\frac12+\frac{x}{2V}+\frac{x^2}{4V},
\qquad V=60,
\]

namely

\[
\boxed{f(x)=\frac12+\frac{x}{120}+\frac{x^2}{240}.}
\]

This is the precise combinatorial-geometric bridge: the local 12-degree curvature wedge fixes m=30; the soccer-ball vertex count is V=60; the two denominators are 2V and 4V (equivalently 4m and 8m). This establishes an exact normalization compatible with the polyhedral geometry.

It does **not**, by itself, prove that Maxwell's equations force these coefficients, nor does it determine the physical meaning or normalization of x. The variable x must be specified by the electromagnetic/rotation operator before the polynomial can be called a derived response law. The relative factors 2 and 4 in the denominators are part of the stated response ansatz until derived from that operator.

## Spin lift and the angular wedge

A spatial 120-degree rotation has an SU(2) lift

\[
q_{120}=\cos 60^\circ+\mathbf n\sin60^\circ,
\qquad q_{120}^3=-1,\quad q_{120}^6=1.
\]

This is the order-six spin lift of the order-three spatial rotation. It supplies the double-cover structure relevant to the baseline half factor, but the equality of the constant term 1/2 with a spinorial normalization is an interpretation, not a derivation of the response polynomial.

The 12-degree defect and the 120-degree rotation are distinct angles: 120 degrees is ten local defects. The latter is the C3 symmetry angle; the former is the curvature concentrated at each soccer-ball vertex.

## What is established and what remains open

**Exact and checked:**
- 60 vertices, 90 edges, 32 faces;
- one pentagon plus two hexagons at each vertex;
- 12-degree defect at every vertex;
- total defect 720 degrees = 4 pi;
- m=360/12=30 and V=2m=60;
- 120=4m=2V and 240=8m=4V;
- exact rewriting of f as a vertex-normalized polynomial.

**Still open:**
- a derivation of the physical variable x from the three-phase electromagnetic operator;
- a derivation of the relative linear/quadratic weights from the Maxwell/constitutive operator and the spin/tetrad lift;
- an independently justified map from the local curvature/connection data to the Q6 Hodge operators.

No claim of a new fine-structure-constant derivation follows from the normalization alone.

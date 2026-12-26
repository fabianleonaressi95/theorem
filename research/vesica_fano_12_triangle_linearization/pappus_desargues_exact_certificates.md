# Exact rational certificates for Pappus and Desargues

**Status: EXACT_CERTIFICATE for both real projective configurations.**
These are explicit configurations in \(\mathbb{RP}^2\), logically separate from the finite Fano plane.

## 1. Pappus as a degenerate Pascal configuration

Take the two projective lines
\[
\ell:y=0,\qquad m:y=1
\]
in affine coordinates, with triples
\[
A=(0,0),\ B=(1,0),\ C=(2,0),\qquad
a=(0,1),\ b=(1,1),\ c=(3,1).
\]
In homogeneous coordinates these are respectively
\[
A=[0:0:1], B=[1:0:1], C=[2:0:1],
\quad a=[0:1:1], b=[1:1:1], c=[3:1:1].
\]

Define the Pappus points
\[
X=(Ab)\cap(aB),\quad
Y=(Ac)\cap(aC),\quad
Z=(Bc)\cap(bC).
\]
Exact line intersections give
\[
X=[1:1:2],\quad Y=[6:2:5],\quad Z=[5:1:3].
\]
They all lie on
\[
\boxed{x+7y-4z=0},
\]
as direct substitution verifies. Equivalently, the determinant of their three homogeneous coordinate rows is zero.

This is the classical degenerate-Pascal mechanism: a conic degenerates to the union \(\ell\cup m\), with three hexagon vertices on each component. The Pappus collinearity is the corresponding limiting Pascal collinearity. The six points here are distinct and the three constructed intersections are distinct.

## 2. Desargues from two perspective triangles

Take the perspective center
\[
O=[0:0:1]
\]
and two triangles
\[
A=[1:0:1],\ B=[0:1:1],\ C=[1:1:1],
\]
\[
A'=[2:0:1],\ B'=[0:3:1],\ C'=[4:4:1].
\]
Each pair \(A,A'\), \(B,B'\), \(C,C'\) lies on a line through \(O\).

The intersections of corresponding sides are
\[
X=(AB)\cap(A'B')=[4:-3:1],
\]
\[
Y=(AC)\cap(A'C')=[1:-2:1],
\]
\[
Z=(BC)\cap(B'C')=[-8:1:1].
\]
All three lie on the axis
\[
\boxed{x+3y+5z=0}.
\]
Indeed,
\[
4-9+5=0,\quad 1-6+5=0,\quad -8+3+5=0.
\]
Thus this is an exact rational-coordinate certificate of Desargues' theorem in a nondegenerate perspective-triangle example.

## 3. Relation to the Vesica–Pascal–Fano construction

The current exact results now comprise:
1. a six-point conic configuration with three points on each Vesica circle and an explicit Pascal line;
2. a Pappus configuration obtained by the standard degeneration of Pascal to two lines;
3. a separate Desargues configuration from two triangles in perspective;
4. a finite Fano incidence model from the binary cycle space of \(K_4\);
5. an explicit identification of the three Pascal opposite-side intersections with the three Hamiltonian cycles of \(K_4\), hence with Fano line \(356\).

The Pappus and Desargues certificates above establish the classical real projective theorems with exact rational data. They do **not** by themselves provide a canonical map from all nine Pappus points or all ten Desargues points into the seven Fano points. Such a map cannot be an incidence embedding of either configuration into \(PG(2,\mathbb F_2)\): the Fano plane has only three points per line and cannot contain the required real configurations.

The mathematically legitimate next bridge is therefore an explicitly defined invariant or incidence-preserving *encoding* (for example, via the edge-cycle space of \(K_4\)), not a subplane inclusion or a characteristic-zero-to-characteristic-two identification.

## 4. Epistemic status

- **EXACT_CERTIFICATE:** rational Pappus configuration and its Pappus line.
- **EXACT_CERTIFICATE:** rational Desargues configuration and its Desargues axis.
- **EXACT_THEOREM_APPLICATION:** Pappus as the degenerate Pascal case.
- **OPEN:** derive the selected Vesica conic points from the original spherical subdivision; construct a canonical encoding of Pappus and Desargues incidence data into the \(K_4\) cycle-space model; formalize the certificates in Lean.

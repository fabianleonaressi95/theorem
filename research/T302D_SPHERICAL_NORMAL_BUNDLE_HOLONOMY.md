# T302d — Spherical normal-bundle holonomy of the Vesica-labelled Jitterbug cycle

## Why this differs from T302c

The product of full-frame relative changes around six panel labels telescopes to the identity. T302d instead uses the Levi-Civita connection on the unit sphere of oriented panel normals. Consecutive normals are joined by their unique shortest great-circle arc, and tangent vectors are parallel-transported along that arc.

For unit normals (n_i), let (Q_i\in SO(3)) be the minimal rotation with (Q_i n_i=n_{i+1}). The ordered product (H=Q_5\cdots Q_0) fixes (n_0); its restriction to (T_{n_0}S^2) is a planar rotation. Its angle is the spherical holonomy, equivalently the oriented spherical polygon area modulo (2\pi), subject to orientation convention.

## What is and is not closed

The six-label normal polygon is closed: (n_6=n_0). The Gray pseudo-arclength path itself still runs from the cuboctahedral configuration toward the octahedral collapse and is not a closed configuration-space loop. Thus T302d computes a family of spherical normal-polygon holonomies sampled along an open mechanism path, not a closed physical mechanism cycle.

## Tests

- Each edge uses the T302 contact invariant (n_i\cdot n_{i+1}=-1/3).
- Every minimal edge transport lies in (SO(3)).
- The composed holonomy fixes the base normal and rotates its tangent plane.
- The resulting angle is measured against (\pi/8=22.5^\circ); it is not inserted as an assumption.
- Tribonacci is kept separate until an actual algebraic relation is found.

## Epistemic status

The transport formula is exact. The holonomy values are numerical evaluations on the sampled Gray path. A match with (\pi/8), if any, requires an independent geometric explanation and a stability/analytic certificate. Physical time, actuator calibration, and Tribonacci coupling remain open.

## Exact symmetry reduction discovered in T302d

With the ordered panel vertices used by the Jitterbug frame field, the oriented unit normal of the panel labelled \((a,b,c)\in\{\pm1\}^3\) is
\[
n_{(a,b,c)}=\frac{1}{\sqrt3}(-bc,-ac,-ab).
\]
Consequently \(n_{(-a,-b,-c)}=n_{(a,b,c)}\): antipodal panel labels have the same oriented normal. Along the six Vesica labels the normal sequence is therefore
\[
n_0,n_1,n_2,n_0,n_1,n_2.
\]
The three distinct normals have pairwise dot product \(-1/3\). They form an equilateral spherical triangle with side length \(\arccos(-1/3)\). By the spherical cosine rule its interior angles are all \(120^\circ\), so its spherical excess is
\[
3(120^\circ)-180^\circ=180^\circ=\pi.
\]
Thus the fundamental C3 normal triangle has Levi-Civita holonomy \(\pi\); the six-step C6 cycle traverses it twice and has holonomy \(2\pi=0\pmod{2\pi}\) in SO(3). This is an exact geometric explanation for why the doubled six-cycle does not produce \(\pi/8\).

The \\(\\pi\\) holonomy of the C3 triangle lifts to a Spin(2) element with half-angle \\(\\pi/2\\), not to the kernel. The doubled C6 traversal has SO(2) angle \\(2\\pi\\), whose Spin(2) lift is the nontrivial kernel element \\(-1\\); a second doubled traversal gives \\(4\\pi\\) and returns to \\(+1\\). This spin-lift interpretation is a statement about the double cover of the tangent-plane rotation group, not yet a physical spinor attached to the Jitterbug mechanism.

## The exact meaning of the 3/2 count

The normal formula gives four distinct oriented normal directions among all eight panel labels; each direction is represented by exactly two complementary labels. The six Vesica-labelled panels select three of those four directions, and each selected direction occurs twice. Therefore
\[
\frac32=
\frac{\text{three distinct normal vertices of the selected C3 spherical face}}
{\text{two complementary panel labels per normal direction}}.
\]
This is now an exact combinatorial ratio in the panel-normal map. It is not a ratio of “three phases to two antipodal pairs,” and it is not by itself an angle identity.

The numerical value \(\pi/8\) is one eighth of the exact C3 spherical holonomy \(\pi\), and the mechanism has eight labelled panels. This makes an equal-share interpretation worth testing, but no geometric connection currently distributes the C3 holonomy equally among all eight panels. Hence \(\pi/8\) remains a **candidate subdivision**, not a derived panel twist.

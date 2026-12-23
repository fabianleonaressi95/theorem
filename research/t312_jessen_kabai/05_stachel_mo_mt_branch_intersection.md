# T312 — Exact algebraic intersection of Stachel M_O and M_T

## Source

H. Stachel, “The HEUREKA-Polyhedron,” *Intuitive Geometry* 63 (1991; published 1994), pp. 447–459, especially pp. 455–456: https://www.geometrie.tuwien.ac.at/stachel/060_Heureka.pdf

Stachel writes d = a1-b1 = a2-b2. The octahedral solution is

    M_O: a1=a2, b1=b2

and the second, tetrahedral solution is

    M_T: a2=-b1, b2=-a1.

The unit-side condition is a1^2-a1*b1+b1^2=1 (and the corresponding equation for index 2).

## Exact algebraic intersection and physical branch domain

Imposing both branch systems gives a2=a1=-b1 and b2=b1=-a1. Hence b1=-a1, and the unit-side equation becomes 3*a1^2=1. The two signed solutions are

    (a1,b1,a2,b2) = ±(1,-1,1,-1)/sqrt(3).

For these points d=±2/sqrt(3). Both branch systems and the unit-side equation hold exactly. The audit checks the squared quantities with rational arithmetic: 1/3 - (-1/3) + 1/3 = 1.

## Epistemic boundary

- **EXACT_ALGEBRAIC:** the two branch equation systems have a common signed trace-coordinate solution satisfying the unit-triangle condition.
- **OPEN:** reconstructing the corresponding common 3D configuration of all eight panels and twelve DAP sectors, with a fixed correspondence of the 24 revolute incidences.
- **OPEN:** checking tangent compatibility of the two pose curves and determining whether the junction is a smooth continuation, branch crossing, or singular point.
- **OPEN:** constructing a closed 20-body path and calculating its global SU(2) lift.

This is an exact intersection of the two polynomial branch systems in the signed trace-coordinate algebraic closure. It is **not** a physical M_O-to-M_T pose match. For the physical tetrahedral motion M_T, take the normalized edge fraction r in [0,1/2] (the second half [1/2,1] only reverses the complementary triangle labels); the natural trace orientation gives a1,b1 >= 0. The algebraic intersection instead requires a1=-b1 != 0. Therefore the common algebraic point lies outside the physical M_T parameter interval. The two real constrained motions are not shown to splice; under this signed-trace parameterization their physical branch domains are disjoint. No global Spin holonomy is asserted.

## Reproduction

    python3 scripts/audits/t312_stachel_mo_mt_branch_intersection.py


## Physical M_T parameterization

For tetrahedron edge length L=1/sqrt(q(r)), where q(r)=3r^2-3r+1, the two inscribed triangles use complementary edge fractions r and 1-r, with physical motion parameter 0<=r<=1/2. With the trace orientation of Figure 6 this gives

    a1=rL, b1=(1-r)L, a2=-(1-r)L, b2=-rL.

Thus a2=-b1, b2=-a1, and d=a1-b1=a2-b2=(2r-1)L. Both unit-triangle equations reduce identically to L^2 q(r)=1. For 0<=r<=1/2, a1,b1>=0. The M_O equation a1=a2 would require r=-(1-r), i.e. 0=-1; there is no physical branch intersection. The exact algebraic point above is an extrapolation outside this physical segment-fraction domain.

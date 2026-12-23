# T312 — Exact algebraic intersection of Stachel M_O and M_T

## Source

H. Stachel, “The HEUREKA-Polyhedron,” *Intuitive Geometry* 63 (1991; published 1994), pp. 447–459, especially pp. 455–456: https://www.geometrie.tuwien.ac.at/stachel/060_Heureka.pdf

Stachel writes d = a1-b1 = a2-b2. The octahedral solution is

    M_O: a1=a2, b1=b2

and the second, tetrahedral solution is

    M_T: a2=-b1, b2=-a1.

The unit-side condition is a1^2-a1*b1+b1^2=1 (and the corresponding equation for index 2).

## Exact intersection

Imposing both branch systems gives a2=a1=-b1 and b2=b1=-a1. Hence b1=-a1, and the unit-side equation becomes 3*a1^2=1. The two signed solutions are

    (a1,b1,a2,b2) = ±(1,-1,1,-1)/sqrt(3).

For these points d=±2/sqrt(3). Both branch systems and the unit-side equation hold exactly. The audit checks the squared quantities with rational arithmetic: 1/3 - (-1/3) + 1/3 = 1.

## Epistemic boundary

- **EXACT_ALGEBRAIC:** the two branch equation systems have a common signed trace-coordinate solution satisfying the unit-triangle condition.
- **OPEN:** reconstructing the corresponding common 3D configuration of all eight panels and twelve DAP sectors, with a fixed correspondence of the 24 revolute incidences.
- **OPEN:** checking tangent compatibility of the two pose curves and determining whether the junction is a smooth continuation, branch crossing, or singular point.
- **OPEN:** constructing a closed 20-body path and calculating its global SU(2) lift.

This is the exact algebraic candidate for the pose-level M_O to M_T matching. It is not yet a certified mechanical splice and does not assert a global Spin holonomy.

## Reproduction

    python3 scripts/audits/t312_stachel_mo_mt_branch_intersection.py

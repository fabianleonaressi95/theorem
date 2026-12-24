# Q6 Möbius–permutohedral bridge — T247 research note

**Date:** 2026-12-19  
**Status:** EXACT_CERTIFICATE for the finite combinatorial bridge and obstruction; global geometric coupling OPEN.

This note connects two existing lines without conflating them:

- T117: the six-square Möbius subcomplex of the Q6 2-skeleton, with dual cycle (0-1-2-5-4-3-0) and orientation holonomy (-1).
- Q6 Hodge-12: the Boolean matroid (U_{6,6}), whose lattice of flats is (B_6), whose fine Bergman fan is the type-(A_5) braid fan, and whose normal polytope is the five-dimensional permutohedron.

## New exact result

The six T117 face labels map, in cycle order, to the six singleton atoms of (B_6). Each dual edge is subdivided through the corresponding two-element subset. The resulting 12-edge cycle lies in the order complex of the proper part of (B_6).

An exact GF(2) audit constructs a 24-triangle filling. Since the cycle has holonomy (-1), no flat (mathbb Z_2) edge-sign system on the full order complex can restrict to the T117 cocycle: the product of the triangle holonomies over the filling must equal the boundary holonomy, so an odd number of filling triangles must carry negative curvature.

At the same time, the six-cycle (c=(0,1,2,3,4,5)in S_6) acts on the braid fan and on the AHK Chow ring. Its determinant on the five-dimensional augmentation representation (V_5) is exactly (-1), matching the T117 orientation character. It fixes the standard permutohedral ample class. Its action on the 720 maximal chambers consists of 120 free 6-cycles; the permutation sign on the chamber basis is (+1), distinct from the ambient orientation character (-1).

## Exact scope

This gives a representation-level match and a no-go result for a flat global extension. It does **not** embed the entire T117 surface in the permutohedral toric variety, define a canonical toric line bundle, or prove a continuum/physical coupling.

See:
- `theorems/T247-q6-mobius-permutohedral-monodromy-obstruction.md`
- `scripts/audits/q6_mobius_permutohedral_bridge.py`
- `tests/test_q6_mobius_permutohedral_bridge.py`

Reproduce:
```bash
python -m pytest -q tests/test_q6_mobius_permutohedral_bridge.py
python scripts/audits/q6_mobius_permutohedral_bridge.py
```

## Boolean Möbius inversion (kept distinct from the strip cocycle)

The same full Boolean lattice \(B_6\) has the incidence-algebra Möbius function
\[
\mu_{B_6}(A,B)=(-1)^{|B\setminus A|},\quad A\subseteq B.
\]
The T247 audit verifies the zeta–Möbius convolution on all \(3^6=729\) intervals. This is a third, combinatorial use of “Möbius”, distinct from both the T117 orientation holonomy and the arithmetic Möbius function on the divisibility/refinement poset.


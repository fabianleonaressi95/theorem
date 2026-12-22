# T302d — Spherical normal-bundle holonomy of the Vesica-labelled Jitterbug cycle

## Why this is different from T302c

The full-frame relative product around six labels telescopes to the identity. To obtain a meaningful geometric phase, T302d changes the connection: it parallel-transports tangent vectors on the unit sphere of oriented panel normals, using the Levi-Civita connection and the shortest great-circle arc between consecutive normals.

For unit normals (n_i), the edge rotation is the minimal (Q_i\in SO(3)) with (Q_i n_i=n_{i+1}). The ordered product (H=Q_5\cdots Q_0) fixes (n_0), and its restriction to (T_{n_0}S^2) is a planar rotation. Its angle is the spherical holonomy (equivalently, the oriented spherical polygon area modulo (2\pi), subject to orientation convention).

## What is and is not closed

The six-label normal polygon is closed in the fiber construction: (n_6=n_0). The Gray pseudo-arclength parameter path itself still runs from the cuboctahedral configuration toward the octahedral collapse and is not a closed configuration-space loop. Therefore this is a family of spherical normal-polygon holonomies sampled along an open mechanism path, not a closed physical mechanism cycle.

## Tests

- Every edge uses the T302 contact invariant (n_i\cdot n_{i+1}=-1/3).
- Every minimal edge transport lies in (SO(3)).
- The composed holonomy fixes the base normal and rotates its tangent plane.
- The resulting angle is measured against (\pi/8=22.5^\circ); it is not inserted as an assumption.
- Tribonacci is kept separate until an actual algebraic relation is found.

## Epistemic status

The transport formula is exact. The holonomy values are numerical evaluations on the sampled Gray path. A match with (\pi/8), if any, requires an independent geometric explanation and a stability/analytic certificate. Physical time, actuator calibration, and Tribonacci coupling remain open.

# Q6–E8/U_tau spherical projection: degree-zero Weitzenböck test

**Status (2026-12-16):** PR #1447 is merged. The exact Q(tau) projection and degree-zero orthogonal-transport test passed in CI (run #49887055301). The general binocular sheaf and cubical Hodge workflows were subsequently repaired and both passed on `main` (runs #49889335246 and #49889341204). The exact upstream E8/H3 intertwiner audit is run before projection.

## 1. Data model

The input consists of 64 unit directions (p_v\in S^2), one for each Q6 state. Repeated directions are permitted: the 2-to-1 radial projection is represented as a two-element discrete fiber over a base direction. The code never replaces the 64 vertices by 32 vertices. For each of the 192 Q6 edges it stores:

- a rank-two Levi-Civita transport between tangent frames;
- an independent (mathbb Z_2) fiber increment (s_u\oplus s_v).

An edge whose endpoints have the same projected direction receives identity base transport, but its fiber increment is retained. Antipodal adjacent rays are rejected because a shortest great-circle arc is not unique.

## 2. Degree-zero block Bochner–Weitzenböck calculation

For an edge (e=(u,v)), choose orthogonal (U_e\in O(2)) and restrictions
(R_{ue}=I_2), (R_{ve}=U_e^T). The edge energy is
[
\|x_u-U_e^T x_v\|^2.
]
Thus the sheaf Laplacian has off-diagonal blocks
[
(L_F)_{uv}=-U_e^T,
]
and diagonal blocks (6I_2), since Q6 is 6-regular. For the block absolute value used in the Bochner–Forman split,
[
\left|(L_F)_{uv}\right|
=\sqrt{U_e^T U_e}=I_2.
]
Summing the six incident edge contributions gives
[
B_{uu}=6I_2=(L_F)_{uu},\qquad B_{uv}=(L_F)_{uv}quad(u\ne v).
]
Therefore
[
\boxed{B=L_F,\quad F=0.}
]

This is an exact algebraic consequence of orthogonality and the graph Laplacian convention. It is not a fitted result and does not depend on the numerical positions of the 64 directions. The implementation tests the assembled (128\times128) matrix and its decomposition numerically.

## 3. What this establishes — and what it does not

- **PROVED (conditional theorem):** for orthogonal rank-two edge transports on the Q6 1-skeleton with the stated restrictions, the degree-zero Forman residual vanishes.
- **EXACT_CERTIFICATE:** the 64 projection coefficients and the 32/16 collision multiplicities are computed over \\(\\mathbb Q(\\tau)\\), subject to the upstream E8/H3 audit.
- **NUMERIC (CI PASS):** the code constructs spherical Levi-Civita transports from the exact projected rays and checks reconstruction, spectrum, square holonomy and residual; the focused test suite passed in run #49887055301.
- **OPEN:** exact algebraic treatment of the normalized S2 coordinates and face-level degree-one operator/curvature term.
- **Not implied:** (F=0) does not mean spherical holonomy is zero. Holonomy around squares can be nontrivial; it is stored by the edge transports and is independent of this degree-zero block split.
- **Not implied:** the learned diagonal sheaf from the GazeBaseVR benchmark is not orthogonal. Its nonzero, potentially indefinite Forman residual is a different operator and cannot be identified with the spherical Levi-Civita result.

The previous full-corpus audit explicitly recorded that its learned Weitzenböck decomposition was not derived for the projection operator. This adapter addresses the graph-level orthogonal-connection case only; it does not rewrite the empirical benchmark's status.


## 4. CI provenance and scope

- PR #1447: merged at `ac2350c560560e1654e11fd2bf6022d1443e8d53`.
- Focused E8/U_tau Weitzenböck workflow: [run #49887055301](https://github.com/fabianleonaressi95/theorem/actions/runs/49887055301), **success**.
- General binocular/sheaf audit: [run #49889335246](https://github.com/fabianleonaressi95/theorem/actions/runs/49889335246), **success**.
- General cubical/Hodge audit: [run #49889341204](https://github.com/fabianleonaressi95/theorem/actions/runs/49889341204), **success**.

The latter two runs were triggered by subsequent workflow-file repairs on `main`; they validate those workflow executions on their respective commits, not retroactively the merge commit of PR #1447. The result remains scoped to the listed tests and audit scripts. It does not prove a face-level degree-one Weitzenböck formula, a Cartan identification, or a physical interpretation.

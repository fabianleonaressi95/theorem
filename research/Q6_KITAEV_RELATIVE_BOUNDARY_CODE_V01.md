# Q6 Kitaev relative-boundary CSS code — v0.1

## Result

We now specify an explicit relative boundary pair on the cubical 6-cube and obtain a nontrivial CSS code. This is the first concrete boundary realization in the current Q6–Kitaev line; it is not inferred from the 7_L/7_R labels.

Write a vertex as x=(x_0,x_1,x_2,x_3,x_4,x_5) in F_2^6. Select two disjoint codimension-two cubical faces

\[A_{00}=\{x_0=0,\ x_1=0\},\qquad A_{11}=\{x_0=1,\ x_1=1\},\]

and set A=A_00 union A_11. Each component is a 4-cube with 16 vertices. The pair is an explicit choice of two same-type (rough) boundary patches; the dual logical operator separates them.

## 1. Relative chain complex

Use the relative cubical chain complex C_*(Q_6,A;F_2). A cell belongs to A precisely when its first two coordinates are fixed to (0,0) or (1,1). Cells contained in A are set to zero in the relative complex.

| degree | relative cells |
|---|---:|
| C_0(Q6,A) | 32 |
| C_1(Q6,A) | 128 |
| C_2(Q6,A) | 192 |
| C_3(Q6,A) | 144 |
| C_4(Q6,A) | 58 |
| C_5(Q6,A) | 12 |
| C_6(Q6,A) | 1 |

The exact F_2 boundary ranks are

| map | d1 | d2 | d3 | d4 | d5 | d6 |
|---|---:|---:|---:|---:|---:|---:|
| rank | 32 | 95 | 97 | 47 | 11 | 1 |

The relative maps satisfy d_k d_(k+1)=0. In particular, the CSS commutation condition is

\[H_XH_Z^T=d_1d_2=0,\qquad H_X=d_1,\quad H_Z=d_2^T.\]

## 2. Encoded dimension

Put one qubit on each relative edge. There are n=128 physical qubits. The independent X- and Z-check ranks are respectively 32 and 95, so

\[k=n-\operatorname{rank}d_1-\operatorname{rank}d_2=128-32-95=1.\]

Equivalently, the long exact sequence of the pair (Q6,A), with Q6 contractible and A having exactly two connected components, gives

\[H_1(Q_6,A;F_2)\cong\ker[H_0(A)\to H_0(Q_6)]\cong F_2.\]

This is a genuine one-logical-qubit relative homological CSS code.

## 3. Logical Z distance

A relative 1-cycle may terminate on A. The nontrivial relative class is represented by a path joining A00 to A11. Their minimum graph distance is two, since the first two coordinates differ and all remaining coordinates may agree. Therefore

\[d_Z=2.\]

A weight-two representative is the two-edge path which flips x_0 and then x_1 (or in the reverse order), with the other four coordinates fixed.

## 4. Logical X distance

A relative 1-cocycle can be extended by zero on edges contained in A. Since the full cube is contractible, it is the coboundary of a vertex potential f. The condition that it vanish on A-edges forces f to be constant on each of A00 and A11. A nontrivial relative cohomology class requires different constants on the two components. Its support is therefore an edge cut separating A00 from A11.

The minimum such cut has size 32. For a lower bound, fix the four coordinates x_2,...,x_5. Each choice gives a disjoint 2-dimensional square in the (x_0,x_1) directions, with one A00 corner and the opposite A11 corner. Any cut separating the patches must cut at least two edges in each of these 16 disjoint squares, hence at least 32 edges. The bound is attained by taking all 32 edges parallel to the x_0 direction (or all 32 parallel to x_1). Thus

\[d_X=32.\]

The integral max-flow/min-cut routine in the audit independently computes the same value 32 on the Q6 graph.

## 5. Code parameters and interpretation

\[\boxed{[[n,k,d]]=[[128,1,2]]}\]

The code is nontrivial but has low distance: it is an exact finite-size relative code, not a fault-tolerant memory. The asymmetry d_X=32 versus d_Z=2 is a direct consequence of the chosen boundary geometry.

Under exchange x_0<->x_1, both A00 and A11 are preserved, and the code construction is invariant. This boundary pair therefore does not select L over R. It also singles out two coordinate directions and breaks the full GL(3,2)_L x GL(3,2)_R symmetry to a subgroup.

Crucially, the 128 relative-edge qubits are not the 64-dimensional vertex Hilbert space C[Q6]. No encoding isometry from the previously extracted (v,chi) qubit factor has been constructed. The vertex-space imbalance D=P_L-P_R consequently has no established logical action on this code.

## 6. What this establishes and what remains open

- **PROVED (relative topology):** the pair A has two connected components and H_1(Q6,A;F_2) has dimension one.
- **PROVED (finite CSS algebra):** the relative incidence matrices commute in the CSS sense and encode exactly one qubit.
- **PROVED (distance):** d_Z=2 from the minimum distance between the boundary patches; d_X=32 from the edge-connectivity/min-cut argument.
- **EXACT_CERTIFICATE (audit implementation):** bitset Gaussian elimination and integral max-flow are encoded in the audit script. The script and tests are committed; the corrected label run is tracked separately in GitHub Actions.
- **OPEN:** a higher-distance boundary choice, an encoding from C[Q6], a boundary selector acting on the logical qubit without destroying coherence, and a physical realization.

## Reproducibility

- `scripts/audit_q6_kitaev_relative_boundary_code.py`
- `tests/test_q6_kitaev_relative_boundary_code.py`
- `research/Q6_KITAEV_RELATIVE_BOUNDARY_CODE_V01.json`
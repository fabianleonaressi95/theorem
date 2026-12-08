# T179 — Q6 connection holonomy audit: curved SU(2) links on a simply-connected two-skeleton

**Status:** NUMERICALLY VERIFIED (Monte Carlo over Haar-random SU(2) link variables, three independent seeds, residuals below 1e-13). The triviality of pi_1 is PROVED by an exact GAP Tietze certificate. No continuum, confinement, or PSU/Anti-Twin identification is claimed.

**Scope:** The 64-vertex, 192-edge, 240-face cubical two-skeleton of Q6 at refinement n=1, equipped with an SU(2) connection (one link variable per edge). This record separates three objects that must not be conflated: the topological fundamental group, the connection holonomy, and any would-be representation of pi_1 by holonomies.

## 1. Topological input: pi_1(Q6^(2)) = 1 — PROVED

The cellular presentation of the square-filled two-skeleton has 129 generators (non-tree edges relative to the spanning tree `min(u,v) < 2^i`) and 240 relators (square-face boundaries). GAP's `SimplifiedFpGroup` reduces the presentation to zero generators — a certified Tietze collapse, not merely the topological argument that the 6-cube is contractible.

Certificate: `computations/q6_fundamental_group_presentation.g` (PR #1123), reproduced under GAP 4.11.1 with KBMAG loaded. Script: `scripts/audit_q6_holonomy.py` conventions match this presentation exactly (same tree, same orientation rules).

Corollary used below: on a simply-connected complex, a *flat* connection has trivial global holonomy; a *curved* connection has no holonomy representation of pi_1 at all — cycle holonomies depend on the path, not on a homotopy class.

## 2. Holonomy audit — NUMERICALLY VERIFIED

Connection: 192 independent Haar-random SU(2) link variables, canonical orientation a<b, cyclic face traversal p00->p10->p11->p01->p00. Script `scripts/audit_q6_holonomy.py`; data `audits/Q6_HOLONOMY_AUDIT.json`.

For each of 3 seeds (20261207, 7, 12345):

| Quantity | Result |
|---|---|
| Unitarity defect max | ~6e-16 |
| Face holonomies U_f = I | **0 / 240** on every seed |
| Wilson action sum_f (1 - (1/2)Re Tr U_f) | 227–245 |
| Face curvature angle theta_f = arccos(Re Tr U_f / 2) | mean ~1.5–1.6 rad, max ~2.9 |
| Cycle holonomies H_i = I (129 fundamental cycles) | **0 / 129** on every seed |
| Cycle curvature angle | mean ~1.6 rad |

Every plaquette holonomy is nontrivial: the random SU(2) connection is strongly curved. The 129 cycle holonomies are all nontrivial as well, but — because pi_1 is trivial — they do **not** define a representation of any fundamental group; they are path-ordered transport quantities attached to the chosen spanning-tree cycle basis.

## 3. What this establishes

1. Q6's two-skeleton supports a discrete geometry with everywhere-nonzero local curvature (240/240 plaquettes curved) on a topological space with pi_1 = 1. Curvature and topology are independent here, exactly as in continuum gauge theory on a contractible domain.
2. The (Z2)^6 vertex-translation group is an automorphism group of the cellulation, not pi_1 — consistent with the correction recorded in the GAP certificate.
3. Any PSU/Anti-Twin interface built on this complex must specify the connection explicitly; there is no canonical flat sector to quotient by.

## 4. Open items

- Whether a *structured* (non-random) connection — e.g. the relative holonomy W_ij = U^+_ij S_j (U^-_ij)^dagger S_i^dagger of the two-sheet program — yields face curvatures with exploitable symmetry remains OPEN.
- KBMAG/MAF become relevant only if a finitely-presented group is extracted (e.g. a quotient of the path groupoid by gauge equivalence); no such group has been certified yet.
- The 13-dimensional generic kernel of F_1(U) = d1 d0 on the refined mesh (m=1) is unrelated to this audit and remains OPEN.

## References

- `scripts/audit_q6_holonomy.py`, `audits/Q6_HOLONOMY_AUDIT.json`
- `computations/q6_fundamental_group_presentation.g` (PR #1123)
- `scripts/audit_q6_antipodal_gauge_covariance.py` (conventions, Wilson action)
- T173 (vertex-sector spectral theorem), T174 (gauge covariance), T178 (Z2 gradings)

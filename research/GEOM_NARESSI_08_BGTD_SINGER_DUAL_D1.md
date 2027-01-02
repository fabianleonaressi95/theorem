# GEOM-NARESSI-08 — Obstruction to extending Singer symmetry through dual D1

## 1. The question

GEOM-NARESSI-07 established a cyclic action on the dual graph complex
\[
C^0_{dual}\xrightarrow{D_0}C^1_{dual}.
\]
The next question is whether the same fixed cyclic action on the 21 oriented edge stalks extends to the nine dual face stalks:
\[
D_1\rho_1=\rho_2D_1.
\]

The face differential is not a plain incidence matrix. Its edge-to-face blocks include parallel transports from each edge frame to a chosen base dual vertex of the face. In a curved connection, these transports depend on the chosen paths.

## 2. Full-row-rank obstruction test

Let P1 be the cyclic shift e_i→e_(i+1), a_i→a_(i+1), b_i→b_(i+1), preserving the chosen orientations. Let D1_fit be the 18-by-42 dual cellular differential assembled from the nine oriented dual face boundaries and the fitted C7-invariant SO(2) connection.

The audit finds:
\[
\operatorname{rank}D_{1,fit}=18.
\]
Thus D1_fit is surjective. If a linear face operator P2 satisfied
\[
D_{1,fit}P_1=P_2D_{1,fit},
\]
then it would be unique and necessarily
\[
P_2=D_{1,fit}P_1D_{1,fit}^{+}.
\]
The Moore–Penrose candidate therefore gives a decisive test: a nonzero residual proves that no linear P2 exists for this fixed P1.

## 3. Numerical result

The reproducible audit returns:

| Quantity | Residual |
|---|---:|
| D1 gauge reconstruction | 5.12 × 10⁻¹⁵ |
| Best possible D1 intertwining residual | **1.4933376853** |
| Candidate face operator order-seven residual | 1.2025893755 |
| Candidate face operator orthogonality residual | 1.0590614082 |
| Deviation from local face permutation | 1.8233941219 |

The candidate has 25 nonzero 2-by-2 face blocks, rather than the nine local blocks expected from A→A, B→B, v_i→v_(i+1).

The same failure appears after conjugation into the BGTD gauge. The seven constant character twists do not remove it.

**NUMERIC_OBSTRUCTION_NO_FACE_MAP:** for the already fixed C7 action on the dual edge stalks, there is no linear action on the nine face stalks making D1 equivariant.

## 4. Mathematical interpretation

This does not contradict the D0 result. The graph connection admits a C7 action on vertices and edges, but extending it through D1 requires compatibility with the face-based parallel transports. The obstruction is consistent with the nontrivial curvature/holonomy of the dual connection: rotating a face changes the chosen basepoint and the paths used to compare edge data with its face stalk.

The conclusion is specific and deliberately limited:
- it rules out a face intertwiner for the fixed edge action P1 tested here;
- it does not rule out a modified action that changes the edge action itself, a groupoid action retaining path data, or an enlarged state space carrying curvature;
- it does not establish a no-go theorem for every possible C7-equivariant refinement of the B7 sheaf.

## 5. Reproducibility

Run:
\`\`\`bash
python scripts/audit_naressi_08_bgtd_singer_dual_D1.py
\`\`\`

The audit reconstructs D1_fit and D1_BGTD independently, verifies the gauge reconstruction, computes the unique possible P2 candidate from full row rank, and reports the obstruction residual. It also checks order seven, orthogonality, locality and all seven constant character twists.

## 6. Status

- **NUMERIC:** D1 has full row rank 18 and the gauge reconstruction is verified to numerical precision.
- **NUMERIC_OBSTRUCTION:** the fixed Singer edge action does not preserve ker(D1); hence no face operator can intertwine D1.
- **OPEN:** a modified groupoid/curved-equivariant construction, the primal weighted BGTD sheaf, global Hodge-star naturality, Fano incidence maps and BBGN Majorana/torsion compatibility.

No full sheaf equivalence is claimed.

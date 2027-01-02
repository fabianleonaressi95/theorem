# GEOM-NARESSI-09 — Incidence-resolved Singer action and curvature-preserving data

## 1. Response to the D1 obstruction

GEOM-NARESSI-08 shows that the fixed C7 action on the 21 edge stalks does not descend to a linear action on the nine aggregated face stalks through the curved D1 operator.

The resolution is not to force that quotient. It retains one rank-two copy for every face-edge incidence.

There are 42 oriented incidences:
\[
7+7+7\cdot4=42.
\]
Define the incidence-resolved target
\[
\widetilde C^2=\bigoplus_{(f,e):e\subset\partial f}\mathbb R^2_{(f,e)},
\qquad \dim\widetilde C^2=84.
\]
The incidence differential sends each edge stalk to its incidence copies with the chosen orientation signs. The face-specific parallel transport is kept in a separate aggregation map
\[
A:\widetilde C^2\longrightarrow C^2_{dual}.
\]
The original face operator factors as
\[
D_1=A\widetilde D_1.
\]

## 2. Singer action before aggregation

The cyclic shift acts on edges and incidence pairs:
\[
(f,e)\longmapsto(Sf,Se),
\]
with A and B fixed as face labels and v_i mapped to v_(i+1). Let P1 be the edge permutation and Q the induced incidence permutation.

The incidence differential is exactly equivariant:
\[
\boxed{\widetilde D_1P_1=Q\widetilde D_1},
\qquad Q^7=I.
\]
The audit gives residuals exactly zero in floating-point arithmetic for both identities. This combinatorial identity does not require identifying different paths from an edge frame to a face basepoint.

## 3. Where curvature enters: the aggregation defect

The aggregation A contains parallel transports from each incidence frame to its selected face basepoint. It is at this step that path dependence re-enters.

GitHub Actions run **53177757533** reports:

| Test | Residual |
|---|---:|
| Incidence differential equivariance | 0 |
| Incidence action order seven | 0 |
| Factorization/reconstruction D1 = A Dtilde1 | 0 |
| Best local face-map incidence defect | 1.1939194803 |
| Aggregation equivariance defect | **1.8237421308** |
| Order-seven defect of the fitted 9-face map | 0.7382412091 |

The seven lateral face fibres v_i admit identity 2x2 maps to v_(i+1), with residual approximately 4.93e-17 and orthogonality defect approximately 1.94e-17. The two polar faces A and B are different: their best fitted maps have orthogonality defect 0.1679901541 and incidence residual 1.1939194803.

Thus the defect is localized in the polar-face aggregation in this chosen gauge/path convention; it is not evidence that the whole incidence-level Singer action fails.

## 4. Mathematical interpretation

Two structures must be kept distinct:

1. **Combinatorial incidence object:** the Singer action is exact and of order seven before aggregation.
2. **Curved face-stalk object:** aggregation uses basepoint-dependent parallel transport. The two polar face stalks do not admit the tested orthogonal local fibre maps compatible with all their incidence transports.

This is the precise content of the bridge: C7 symmetry survives on the incidence-resolved object, while its descent to the nine-face rank-two object is obstructed by the tested polar-face transport data.

The numerical residual does not by itself prove a universal no-go theorem. A different choice of paths, a groupoid action retaining path classes, a modified edge action, or a curvature-enlarged face stalk may change the descent problem.

## 5. Reproducibility

Run:
\`\`\`bash
python scripts/audit_naressi_09_incidence_resolved_singer.py
\`\`\`

The audit checks:
- 42 incidences and 84 real incidence coordinates;
- incidence equivariance and order seven;
- factorization D1=A Dtilde1;
- best local fibre maps for each of the nine face orbits;
- aggregation naturality defect and order of the fitted local face action.

## 6. Epistemic status

- **EXACT_COMBINATORIAL_IDENTITY:** the incidence-resolved differential intertwines the C7 edge shift with the induced incidence permutation.
- **NUMERIC:** the face aggregation and its best local fibre maps are evaluated using the B7 fitted connection.
- **OPEN:** a canonical curved groupoid/sheaf formalism retaining path classes and holonomy, and its comparison with the primal weighted BGTD sheaf, Fano incidence and BBGN torsion.

This is not a proof that the original nine-face sheaf is C7-equivariant.

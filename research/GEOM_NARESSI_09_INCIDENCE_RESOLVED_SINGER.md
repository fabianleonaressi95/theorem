# GEOM-NARESSI-09 — Incidence-resolved Singer action and curvature-preserving data

## 1. Response to the D1 obstruction

GEOM-NARESSI-08 shows that the fixed C7 action on the 21 edge stalks does not descend to a linear action on the nine aggregated face stalks through the curved D1 operator.

The next construction does not force that quotient. It retains one rank-two copy for every face-edge incidence.

There are 42 oriented incidences:
\[
7+7+7\cdot4=42.
\]
Define the incidence-resolved target
\[
\widetilde C^2=\bigoplus_{(f,e):e\subset\partial f}\mathbb R^2_{(f,e)},
\qquad \dim\widetilde C^2=84.
\]
The incidence differential sends an edge stalk to its incidence copies with the chosen orientation signs. The face-specific parallel transport is kept in a separate aggregation map
\[
A:\widetilde C^2\longrightarrow C^2_{dual}.
\]
The original face operator factors as
\[
D_1=A\widetilde D_1.
\]

## 2. Singer action before aggregation

The cyclic shift acts on edges and on incidence pairs:
\[
(f,e)\longmapsto(Sf,Se),
\]
with A and B fixed as face labels and v_i mapped to v_(i+1). Let P1 be the edge permutation and Q the induced incidence permutation.

The incidence differential is exactly equivariant:
\[
\boxed{\widetilde D_1P_1=Q\widetilde D_1},
\qquad Q^7=I.
\]
This identity does not require identifying different paths from an edge frame to a face basepoint.

## 3. Where curvature enters

The aggregation A contains the parallel transports from each incidence frame to its selected face basepoint. It is at this step that path dependence re-enters.

The audit fits the best local rank-two face map B_f for each face orbit and measures
\[
AQ-P_2A.
\]
A nonzero residual means that the incidence permutation is equivariant, but the operation of collapsing all incidences into one face stalk is not natural for the chosen transports.

This separates two structures that must not be conflated:
1. the combinatorial Singer action on the incidence-resolved object;
2. the curved, basepoint-dependent aggregation into the nine face stalks.

## 4. Reproducibility

Run:
\`\`\`bash
python scripts/audit_naressi_09_incidence_resolved_singer.py
\`\`\`

The audit checks:
- 42 incidences and 84 real incidence coordinates;
- exact-to-floating-precision incidence equivariance and order seven;
- factorization D1=A Dtilde1;
- best local fibre maps for each of the nine face orbits;
- aggregation naturality defect and order of the fitted local face action.

## 5. Epistemic status

- **EXACT_COMBINATORIAL_IDENTITY:** the incidence-resolved differential intertwines the C7 edge shift with the induced incidence permutation.
- **NUMERIC:** the face aggregation and its best local fibre maps are evaluated using the B7 fitted connection.
- **OPEN:** a canonical curved groupoid/sheaf formalism that retains path classes and holonomy, and its comparison with the primal weighted BGTD sheaf, Fano incidence and BBGN torsion.

This is a resolution of the *representation-level obstruction* by retaining incidence data, not a proof that the original nine-face sheaf is C7-equivariant.

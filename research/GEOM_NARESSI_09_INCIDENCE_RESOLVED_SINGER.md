# GEOM-NARESSI-09 — Incidence-resolved Singer action and apex holonomy obstruction

## 1. Response to the D1 obstruction

GEOM-NARESSI-08 shows that the fixed C7 action on the 21 edge stalks does not descend to a linear action on the nine aggregated face stalks through the curved D1 operator.

The next construction does not force that quotient. It retains one rank-two copy for every face-edge incidence.

There are 42 oriented incidences:
\[
7+7+7\cdot4=42.
\]
Define
\[
\widetilde C^2=\bigoplus_{(f,e):e\subset\partial f}\mathbb R^2_{(f,e)},
\qquad \dim\widetilde C^2=84.
\]
The incidence differential sends each edge stalk to its incidence copies. The face-specific parallel transport is kept in a separate aggregation map
\[
A:\widetilde C^2\longrightarrow C^2_{dual},
\qquad D_1=A\widetilde D_1.
\]

## 2. Singer action before aggregation

The cyclic shift acts on edges and incidence pairs:
\[
(f,e)\longmapsto(Sf,Se),
\]
with A and B fixed as face labels and v_i mapped to v_(i+1). Let P1 be the edge permutation and Q the induced incidence permutation. The audit verifies
\[
\boxed{\widetilde D_1P_1=Q\widetilde D_1},
\qquad Q^7=I
\]
with residual exactly 0 in the floating-point matrix assembly. The factorization D1=A Dtilde1 is also verified with residual 0.

Thus the incidence-resolved object retains an honest C7 action.

## 3. The obstruction is concentrated at the two apex faces

The best local rank-two map B_f is fitted independently on each face orbit, comparing every edge-face incidence transport before and after the Singer shift.

The seven equatorial faces satisfy:
\[
\max_i\;\mathrm{residual}(B_{v_i})<5\times10^{-17},
\]
and their best maps are the identity to numerical precision.

The two apex dual faces do not:
- apex A maximum incidence residual: **1.1939194803**;
- apex B maximum incidence residual: **1.1939194803**;
- best-map orthogonality residual on either apex face: **0.1679901541**.

After aggregation, the full naturality defect is
\[
\|AQ-P_2A\|_F=1.8237421308,
\]
and the fitted local face action has seventh-power residual
\[
\|P_2^7-I\|_F=0.7382412091.
\]

This identifies the obstruction more sharply than the aggregate D1 test: the equatorial quadrilateral faces transport naturally under the cyclic shift, while the two seven-sided apex faces fail when their incidence data are collapsed to one stalk. The failure is consistent with the basepoint/holonomy accumulated around each apex face.

## 4. Interpretation

Two structures must remain distinct:

1. **Incidence-level symmetry:** exact C7 permutation of the 42 oriented face-edge incidences, retaining the separate path labels.
2. **Aggregated face stalk:** one R2 fibre per face, obtained by summing path-transported incidence data.

The first is equivariant. The second is not equivariant under the same fixed edge action, with the obstruction localized at the apex faces. This is precisely where a curved groupoid or path-enriched sheaf is needed: the path/holonomy labels cannot be discarded without losing naturality.

This is not yet a full groupoid construction, nor a proof that all possible modified C7 actions are impossible.

## 5. Reproducibility

Run:
\`\`\`bash
python scripts/audit_naressi_09_incidence_resolved_singer.py
\`\`\`

The audit checks:
- 42 incidences and 84 real incidence coordinates;
- incidence equivariance and order seven;
- factorization D1=A Dtilde1;
- best local fibre maps for all nine face orbits;
- the apex/equatorial residual split;
- aggregation naturality defect and order of the fitted local face action.

## 6. Epistemic status

- **EXACT_COMBINATORIAL_IDENTITY:** incidence-level Singer equivariance and factorization.
- **NUMERIC:** the face aggregation and its transport maps for the B7 fitted connection.
- **NUMERIC_OBSTRUCTION:** non-natural aggregation on the two apex faces; equatorial faces pass.
- **OPEN:** canonical curved groupoid/sheaf formalism retaining path classes and holonomy, and comparison with the primal weighted BGTD sheaf, Fano incidence and BBGN torsion.

This is a resolution of the representation-level obstruction by retaining incidence data, not a proof that the original nine-face sheaf is C7-equivariant.

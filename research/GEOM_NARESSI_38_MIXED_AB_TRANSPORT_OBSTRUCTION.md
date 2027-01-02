# GEOM-NARESSI-38 — Mixed A–B transport and the obstruction to discrete axis soldering

## 1. Question

Use the already constructed GEOM-NARESSI-22 connection, not a new fitted matrix, to determine whether its mixed \(A_iB_j\) transport selects a pairing between Fano channel \(i\) and cube direction \(j\).

Write \(x=(a,b)\in\mathbb F_2^3\times\mathbb F_2^3\). The marked baseline is
\[
u(a)=\frac1{\sqrt3}(2a_0-1,2a_1-1,2a_2-1)^T.
\]
For an A-edge in direction \(i\), GEOM-NARESSI-22 assigns
\[
U_A(a,b;i)=\operatorname{diag}(R_i(a),MR_i(a)M),
\]
where \(R_i(a)\) is the shortest-geodesic rotation from \(u(a)\) to \(u(a\oplus e_i)\). Crucially, this link is independent of \(b\). On every B-edge,
\[
U_B(a,b;j)=I_6.
\]

## 2. Exact mixed-plaquette calculation

Take the positively oriented mixed square
\[
(a,b)\to(a\oplus e_i,b)\to(a\oplus e_i,b\oplus e_j)
\to(a,b\oplus e_j)\to(a,b).
\]
With the column-vector convention used in dossier 22, its holonomy is
\[
H_{ij}(a,b)=
U_B(a\oplus e_i,b;j)\,
U_A(a,b\oplus e_j;i)^{-1}\,
U_B(a,b;j)^{-1}\,
U_A(a,b;i).
\]
Since both B-links are \(I_6\), and the A-link is independent of \(b\),
\[
\boxed{H_{ij}(a,b)=U_A(a;i)^{-1}U_A(a;i)=I_6.}
\]
The same conclusion holds for the opposite orientation. It is exact, for every \(a,i,j,b\), not a numerical near-flatness statement.

Thus all \(8\cdot3\cdot3=72\) mixed base-index/direction combinations have trivial mixed holonomy. The 48 curved plaquettes from dossier 22 are entirely of type A–A; none supplies an A–B curvature component.

## 3. What the scalar edge channels do and do not encode

The scalar cochains from dossiers 19–20 satisfy
\[
c_i((a,b),(a,b+e_j))=\chi_i(a)=2a_i-1,
\qquad \text{for every }j.
\]
They distinguish the Fano/A channel \(i\), but are constant in the B-edge direction \(j\). Consequently any contraction that uses only these scalar values and treats the three B directions identically has the form
\[
T_{ij}=\alpha_i
\quad\text{for all }j,
\qquad
T=\alpha\,\mathbf1^T.
\]
Hence
\[
\operatorname{rank}T\leq1,\qquad
T_{ij}-T_{ik}=0.
\]
Such a matrix cannot be a nonzero monomial \(3\times3\) axis-matching matrix. It records a channel-to-symmetric-B-sum coupling, not a bijection of axes.

This is not a claim that every conceivable construction of \(T\) has rank one. It is the exact limitation of the data presently supplied by the GEOM-NARESSI-19/20 scalar channels and the GEOM-NARESSI-22 mixed transport.

## 4. Representation-theoretic form of the obstruction

The mixed transport and the scalar cochains are invariant under permutations of the B-coordinate labels: the A-link does not depend on \(b\), B-links are identity, and \(c_i\) has no \(j\)-dependence. The only B-vector fixed by the full natural permutation action of \(S_3^B\) is the symmetric line
\[
\mathbb R(1,1,1).
\]
The two-dimensional standard subrepresentation, which is needed to distinguish the three coordinate axes, has no invariant vector. Therefore the present mixed data cannot select a distinguished B-axis or an equivariant bijection from Fano channels to B axes.

A diagonal \(S_3\) identification, a marked B-frame, or an additional edgewise transport datum could change the symmetry problem, but none is derived by the mixed holonomy just computed.

## 5. Exact audit

Run:
\`\`\`bash
python scripts/audit_naressi_38_mixed_ab_transport_obstruction.py
\`\`\`

The audit constructs the exact rational Rodrigues links from the GEOM-NARESSI-22 baseline and checks:
- all 8 A-vertices and 3 A-directions;
- all 3 B-directions and all 72 mixed squares;
- exact identity of every mixed \(SO(6)\) holonomy;
- exact independence of A-links from the B-coordinate;
- equality \(c_i(a,b,j)=2a_i-1\) for all B-directions;
- vanishing of every column difference in the induced symmetric-channel matrix;
- vanishing of all \(2\times2\) minors of \(T=\alpha\mathbf1^T\), for arbitrary symbolic \(\alpha\).

## 6. Epistemic status

- **PROVED / EXACT_CERTIFICATE:** every mixed \(A_iB_j\) plaquette of the GEOM-NARESSI-22 connection has identity holonomy.
- **PROVED / EXACT_CERTIFICATE:** the dossier-19/20 scalar channels are independent of the B-edge direction \(j\).
- **PROVED:** the B-permutation symmetry fixes only the symmetric B-line; it does not select one of the three B axes.
- **PROVED obstruction for the present data:** no nonzero monomial axis-matching tensor is determined by these mixed holonomies and scalar channels.
- **OPEN:** whether an additional physical BBGN datum (for example a measured B-directed connection component or a calibrated marked B-frame) supplies the missing standard \(S_3^B\)-component.
- **NOT CLAIMED:** that no future Fano–BBGN construction can produce a canonical A-to-B axis soldering.

## 7. Next mathematical step

The next input must break the B-direction symmetry geometrically, not by notation. The minimal candidate is a genuine B-edge connection
\[
\widehat U_B(a,b;j)\in SO(6)
\]
whose \(j\)-dependence is derived from the binocular/Fano data and whose gauge-covariant mixed curvature
\[
\widehat H_{ij}(a,b)
=
\widehat U_B(a\oplus e_i,b;j)\,
U_A(a,b\oplus e_j;i)^{-1}\,
\widehat U_B(a,b;j)^{-1}\,
U_A(a,b;i)
\]
has a nontrivial, equivariant standard \(S_3^B\)-component. Until such data are supplied, the rigorous result is the obstruction above, not an invented permutation matrix.

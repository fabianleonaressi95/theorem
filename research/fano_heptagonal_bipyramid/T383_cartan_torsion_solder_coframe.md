# T383 — Cartan torsion of a discrete solder cochain

**Status:** EXACT_CERTIFICATE for the stated discrete gauge/coframe model and its face torsion. This is not yet the geometric coframe induced by the Euclidean embedding of the regular heptagonal bipyramid.

## 1. Conventions

The vertices are \(a_+,a_-,v_0,\ldots,v_6\). Edge transport \(U_{uv}\in SO(3,\mathbb Q)\) maps components in the source frame \(u\) to components in the target frame \(v\). Thus
\[
U_{vu}=U_{uv}^{-1}=U_{uv}^{T}.
\]
An oriented solder 1-cochain \(\theta_{uv}\) is represented in the target frame \(v\). Reversal is defined by
\[
\theta_{vu}=-U_{uv}^{-1}\theta_{uv}.
\]

For an oriented triangular face \(v_0\to v_1\to v_2\to v_0\), its covariant coboundary, expressed in the base frame \(v_0\), is
\[
T_U(\theta)(v_0v_1v_2)=
U_{01}^{-1}\theta_{01}
+U_{01}^{-1}U_{12}^{-1}\theta_{12}
+\theta_{20}.
\]
This is the discrete Cartan torsion convention used here. It is not the scalar simplicial coboundary: every edge term is first transported to the same base frame.

## 2. Gauge covariance

For vertex gauge transformations \(g_v\in SO(3)\), set
\[
U'_{uv}=g_vU_{uv}g_u^{-1},\qquad
\theta'_{uv}=g_v\theta_{uv}.
\]
Substitution in the three terms gives
\[
T_{U'}(\theta')(v_0v_1v_2)=g_{v_0}T_U(\theta)(v_0v_1v_2).
\]
Thus vanishing/nonvanishing of face torsion is gauge invariant. This is an algebraic identity from the stated transformation laws; the executable audit below checks the exact model torsion, not a separate randomized gauge test.

## 3. T382 connection and chosen solder cochain

Keep T382 transports:
\[
U(n_i)=U(s_i)=I,\qquad U(e_i)=C_\varepsilon,
\]
where \(e_i=(v_i,v_{i+1})\), \(n_i=(a_+,v_i)\), and \(s_i=(a_-,v_i)\).

For this first exact coupling, choose the cyclically constant discrete solder data
\[
\theta(n_i)=e_y,\qquad
\theta(s_i)=e_z,\qquad
\theta(e_i)=e_x.
\]
These are target-frame vectors. The choice is a combinatorial solder cochain, not the edge displacement cochain of a regular heptagon. It is intentionally specified explicitly so that torsion is a theorem about actual data, not inferred from holonomy.

For the northern face \(a_+\to v_i\to v_{i+1}\to a_+\), the three transported contributions are
\[
e_y,\quad C_\varepsilon^{-1}e_x,\quad -e_y.
\]
Consequently
\[
T^+_i=C_\varepsilon^{-1}e_x.
\]
For the southern orientation \(a_-\to v_{i+1}\to v_i\to a_-\), they are
\[
e_z,\quad -e_x,\quad -e_z,
\]
and hence
\[
T^-_i=-e_x.
\]
Both are nonzero for every rational \(\varepsilon\), including \(\varepsilon=0\). This last observation matters: this cochain has a nonzero solder coboundary even when the rotational connection is flat. Therefore the certificate does **not** attribute all torsion to curvature.

The north and south values are expressed in their respective apex base frames. They must not be added as vectors until an explicit transport between the two apex frames is chosen.

## 4. Equivariance and Bianchi boundary

The Singer generator shifts \(i\mapsto i+1\), fixes the apices, and acts trivially on the common fiber. The edge transports and solder values are independent of \(i\), so the entire pair \((U,\theta)\), and therefore \(T_U(\theta)\), is \(C_7\)-equivariant.

The cochain identity \(d_U^2=0\) is **not** asserted: for a curved connection, the covariant exterior derivative squares to curvature. A Bianchi statement requires a specified higher-degree connection action and is left open here. In particular, we do not claim a continuum Cartan Bianchi identity from this face-level certificate.

## 5. Exact audit and limits

The standard-library audit uses rational arithmetic and checks:
- the Cayley matrix is orthogonal;
- the face torsion expressions above are exactly reproduced;
- both face torsions are nonzero;
- the values are constant under the Singer cyclic shift.

| Claim | Status |
|---|---|
| Discrete covariant face torsion with fixed frame convention | EXACT_CERTIFICATE |
| Gauge covariance of the face formula (algebraic proof above) | EXACT_CERTIFICATE |
| Nonzero north/south face torsion for the stated \(\theta\) | EXACT_CERTIFICATE |
| \(C_7\)-equivariance of \((U,\theta,T)\) | EXACT_CERTIFICATE |
| Identification with the embedded regular-bipyramid coframe | OPEN |
| Connection derived from Jitterbug/Jessen kinematics | OPEN |
| Higher-degree Bianchi identity for a specified discrete Cartan complex | OPEN |
| Torsionful Bochner–Weitzenböck formula | OPEN |

Reproduce with:
\`\`\`sh
python3 -m unittest tests.test_t383_cartan_torsion_solder_coframe -v
python3 scripts/audits/t383_cartan_torsion_solder_coframe.py
\`\`\`

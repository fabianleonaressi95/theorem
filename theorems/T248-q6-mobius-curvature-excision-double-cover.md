# T248 — Curvature, codimension-two excision, and the double cover of the T117 cycle

**Classification:** EXACT_CERTIFICATE for the explicit edge-sign extension, its Bianchi-closed curvature, the Stokes pairing, and the double cover of the signed cycle. **CONDITIONAL** for the excision model. Minimum curvature support and an ambient geometric realization remain **OPEN**.

**Depends on:** T117 and T247.

**Audit:** `scripts/audits/q6_mobius_curvature_cover_t248.py`  
**Tests:** `tests/test_q6_mobius_curvature_cover_t248.py`

## 1. Cochain setup

Work in the order complex (X=\Delta(B_6^\circ)\cong S^4). Write an edge sign as a bit
\[
\omega(e)\in\mathbb F_2,\qquad (-1)^{\omega(e)}\in\{+1,-1\}.
\]
Extend the T117 signs to the 12-edge subdivision by putting each T117 transition bit on the first edge of its two-edge path, putting zero on the second edge, and putting zero on every other edge of the 1-skeleton.

Define the curvature 2-cochain
\[
F=\delta\omega,\qquad
F([a<b<c])=\omega([a,b])+\omega([a,c])+\omega([b,c])\pmod2.
\]
This is an actual global edge-sign extension, not a flat one. The audit evaluates (F) on every 2-simplex and checks
\[
\delta F=\delta^2\omega=0
\]
on every 3-simplex. This is the discrete Bianchi identity.

## 2. Stokes parity and the obstruction

Let (C_{24}) be the explicit 24-triangle filling from T247. The audit verifies
\[
\langle F,C_{24}\rangle
=\langle\delta\omega,C_{24}\rangle
=\langle\omega,\partial C_{24}\rangle
=1\pmod2.
\]
Thus the odd curvature parity is realized by a concrete extension, not merely asserted as an obstruction. For the specified extension, the exact audit gives **14 negative-curvature triangles**. This is the support size of this explicit representative, not a proven minimum over all extensions.

A defect on exactly one triangle of the full order complex is not an admissible global curvature: every triangle lies in a tetrahedron, and a 2-cochain supported on one triangle has nonzero coboundary on a tetrahedron containing it. Any global curvature must obey Bianchi. In particular, the phrase “put curvature on one triangle” can only mean a relative/local model with a boundary or singularity, not a globally defined curvature 2-cocycle on the closed (S^4).

## 3. Excision: precise conditional model

For an unknotted embedded (S^2\subset S^4), Alexander duality gives
\[
H_1(S^4\setminus S^2;\mathbb Z)\cong H^2(S^2;\mathbb Z)\cong\mathbb Z,
\]
and hence a nontrivial mod-2 character. A flat sign local system on this complement can have holonomy (-1) around a meridian.

For this to solve the T117 problem, one must construct an embedding of the removed (S^2) (or another codimension-two (K)) whose mod-2 linking number with the particular embedded (Z_{12}) is odd. T248 does **not** claim that deleting one triangle achieves this, nor does it yet construct the required linked (S^2). The excision route is therefore CONDITIONAL.

## 4. Double cover: exact on the signed cycle, not yet on the ambient space

The sign data define a character of the cycle graph (Z_{12}\to\mathbb Z_2). Its connected double cover has vertices
\[
(i,\epsilon),\quad i\in\mathbb Z/12,\quad\epsilon\in\mathbb Z_2,
\]
and an edge over (i\to i+1) from ((i,\epsilon)) to
\[
(i+1,\epsilon+\omega_i).
\]
Because the sum of the twelve transition bits is one, one circuit exchanges sheets. The lift closes after two circuits and is a single 24-cycle. Its total lifted holonomy is (+1).

This is the canonical connected double cover of the signed cycle. It is **not** a nontrivial connected double cover of all (S^4): since (S^4) is simply connected, it has no such cover. An ambient cover would have to be built after an excision that creates a nontrivial fundamental group, and then shown to restrict to this cycle cover.

## 5. Exact status

- **EXACT_CERTIFICATE:** explicit extension (omega), curvature (F=\delta\omega), Bianchi identity on all tetrahedra, odd Stokes pairing with (C_{24}), and connected 24-cycle double cover.
- **CONDITIONAL:** codimension-two excision, provided an embedded (K) with odd linking to (Z_{12}) is constructed.
- **OPEN:** minimum-support curvature optimization; (S_6)-equivariant localization; ambient double-cover extension; Extended Jitterbug realization.

The correct resolution is not to erase the T247 obstruction. It is to realize it as a constrained curvature class, or to change the base so the cycle becomes nontrivial in its complement.

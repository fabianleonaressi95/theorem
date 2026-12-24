# T245 — Vesica, common subspace, and moiré discrepancy

## Status and scope

This note turns the proposed vesica/moiré interpretation into testable mathematics. It separates (i) literal set intersection, (ii) intersection of linear spans, and (iii) interference of periodic structures. These are related models, not interchangeable definitions.

No numerical claim about the archived matrices is made here. The exact matrix tests below remain to be run on the original bundle inputs.

## 1. The Euclidean vesica

Let two closed disks of radius \(r>0\) have centres
\[
c_A=(-r/2,0),\qquad c_B=(r/2,0).
\]
Their common region is
\[
L_r=\{x\in\mathbb R^2:\|x-c_A\|\le r,\ \|x-c_B\|\le r\}.
\]
This is the vesica piscis. Its boundary intersection points are
\[
(0,\pm\sqrt3 r/2).
\]
Consequently:
- extent along the line of centres: \(r\);
- transverse extent: \(\sqrt3 r\);
- transverse-to-axial aspect ratio: \(\sqrt3\);
- area: \(\displaystyle |L_r|=\frac{2\pi}{3}r^2-\frac{\sqrt3}{2}r^2\).

The distinction between the lens and either full disk is essential: the common region is not a third disk and its axial extent is not \(2r\).

More generally, for equal disks with centre separation \(d\in[0,2r]\), the lens area is
\[
A(d)=2r^2\arccos\!\left(\frac{d}{2r}\right)
-\frac d2\sqrt{4r^2-d^2}.
\]
The classical vesica normalization is the special case \(d=r\).

## 2. Linear-algebraic vesica: the common core

Let \(V_A,V_B\subseteq\mathbb Q^n\) be finite-dimensional subspaces. Define their common linear core by
\[
\mathcal V_{AB}:=V_A\cap V_B.
\]
If \(F_A,F_B\) are full-column-rank rational matrices spanning them, then
\[
\boxed{\dim\mathcal V_{AB}
=\operatorname{rank}F_A+\operatorname{rank}F_B
-\operatorname{rank}[F_A\ F_B].}
\]
This is an exact certificate over \(\mathbb Q\). It measures common directions, not the area or volume of a geometric lens.

There are three distinct regimes:
1. **Coincidence:** \(V_A=V_B\), so the intersection has the full dimension of both spaces.
2. **Partial vesica:** \(0<\dim(V_A\cap V_B)<\min(\dim V_A,\dim V_B)\).
3. **Transverse/disjoint linear core:** \(V_A\cap V_B=\{0\}\).

The phrase *perfect meeting* must therefore be qualified. In the strong sense it means equality of the two subspaces. In the weaker sense it means a nonzero common core, possibly proper.

## 3. Orthogonal projectors and principal angles

Over the Euclidean inner product, choose orthonormal basis matrices \(U_A,U_B\) for the two subspaces and set
\[
P_A=U_AU_A^T,\qquad P_B=U_BU_B^T.
\]
The singular values of \(U_A^TU_B\) are \(\cos\theta_i\), where \(\theta_i\) are the principal angles. A zero principal angle is exactly a common direction; the multiplicity of singular value one equals \(\dim(V_A\cap V_B)\).

The discrepancy operator is
\[
M_{AB}=P_A-P_B.
\]
It is a measure of subspace mismatch, not by itself a physical moiré field. Its Frobenius norm satisfies
\[
\boxed{\|P_A-P_B\|_F^2
=\dim V_A+\dim V_B-2\operatorname{tr}(P_AP_B)
=\dim V_A+\dim V_B-2\sum_i\cos^2\theta_i.}
\]
For equal dimensions \(k\), this reduces to
\[
\|P_A-P_B\|_F^2=2\sum_{i=1}^{k}\sin^2\theta_i.
\]
Thus equality of subspaces is equivalent to \(P_A=P_B\), equivalently all principal angles vanish.

When the spanning matrices have rational entries and full column rank, the projectors
\[
P_F=F(F^TF)^{-1}F^T
\]
are rational as well. Hence the projector discrepancy and its Frobenius norm squared can be computed exactly over \(\mathbb Q\), without numerically estimating principal angles. Principal angles can then be reported as a secondary spectral description.

## 4. Moiré: interference, not set intersection

A moiré pattern is an emergent long spatial scale caused by superposing periodic structures with slightly different reciprocal wavevectors. For two scalar modes
\[
f_A(x)=\cos(g_A\cdot x),\qquad
f_B(x)=\cos(g_B\cdot x),
\]
their product contains
\[
f_A(x)f_B(x)=\frac12\cos((g_A-g_B)\cdot x)
+\frac12\cos((g_A+g_B)\cdot x).
\]
The difference mode has wavevector
\[
g_M=g_A-g_B.
\]
When \(g_A\) and \(g_B\) are close, the difference mode varies slowly and produces the large moiré scale. For a one-dimensional pair of wavelengths \(\lambda_A,\lambda_B\), the beat length is
\[
L_M=\frac{1}{|1/\lambda_A-1/\lambda_B|}.
\]
In two-dimensional lattices, the same construction is performed on corresponding reciprocal-lattice vectors; a genuine periodic moiré superlattice requires suitable commensurability conditions.

Therefore:
- the vesica is a common-region/intersection model;
- the linear-algebraic common core is \(V_A\cap V_B\);
- the moiré is a difference-frequency/interference model.

The useful synthesis is: **the common core describes what is shared; the moiré describes the structured residual of how the two systems differ.** A nonzero common core does not imply a moiré superlattice, and a moiré pattern can exist even when the underlying point sets have no nontrivial literal intersection.

## 5. Exact T245 test

Use the archived constructions already specified in the T245 mathematical formalization:
\[
F_A:=Q_tJ_A,\qquad F_B:=Q_tJ_B,
\]
with \(F_A,F_B\in\mathbb D^{192\times3}\), where every finite binary64 entry is interpreted as its exact dyadic rational and \(\mathbb D=\mathbb Z[1/2]\subset\mathbb Q\).

The required certificate is:

1. Convert every archived binary64 entry to its exact dyadic rational.
2. Compute \(r_A=\operatorname{rank}_{\mathbb Q}F_A\), \(r_B=\operatorname{rank}_{\mathbb Q}F_B\), and \(r_{AB}=\operatorname{rank}_{\mathbb Q}[F_A\ F_B]\).
3. Report \(d_{AB}=r_A+r_B-r_{AB}\), together with exact bases for \(\ker [F_A\ -F_B]\) and the resulting intersection basis.
4. Compute exact rational projectors \(P_A,P_B\) if the columns are independent; otherwise first extract exact independent column bases.
5. Report \(\|P_A-P_B\|_F^2\) exactly. Compute principal angles only as a secondary numerical/spectral output.
6. For every \(g\in G\), test the transporter condition
\[
\operatorname{rank}[\rho(g)F_A\ F_B]=r_B
\]
together with equality of dimensions. If it holds, solve the exact rational equation
\[
\rho(g)F_A=F_BR_g.
\]
A transporter is stronger than a nonzero intersection: it identifies the entire first subspace with the second under the specified symmetry.

The archive-derived values of \(d_{AB}\), the projector discrepancy, and the transporter set are **OPEN until this exact computation is executed**.

## 6. Geometric moiré test for the archived data

The matrices \(F_A,F_B\) define subspaces of edge-coordinate space; they do not automatically define periodic point lattices. To claim a literal moiré pattern, an additional geometric realization is required.

Given two periodic realizations with reciprocal bases \(B_A^*,B_B^*\), compare corresponding reciprocal vectors:
\[
\Delta b_i=b_{A,i}^*-b_{B,i}^*.
\]
The nonzero \(\Delta b_i\) generate candidate moiré reciprocal modes. Their integer span must be checked for rank, discreteness, and commensurability before calling it a moiré superlattice.

For Q6, the vertex/edge incidence and embedding data must first be fixed. The 192 edge coordinates alone do not establish a translational lattice in the plane.

## 7. Interpretation ledger

| Statement | Status |
|---|---|
| Vesica lens dimensions and area for centre separation \(r\) | EXACT |
| Dimension formula for \(V_A\cap V_B\) | EXACT |
| Projector discrepancy and principal-angle identities | EXACT |
| Difference-frequency origin of moiré modes | EXACT |
| Identification of the archived T245 common core with a vesica | OPEN |
| Existence of an archive-derived moiré superlattice | OPEN |
| Identification of the common core with a PSU/Anti-Twin physical throat | OPEN |

## 8. Falsifiable central conjecture

The proposed mathematical interpretation is not that every overlap is a vesica. It is the following testable statement:

> The two sectors admit a distinguished common core, and their complementary mismatch admits a structured geometric realization whose low-frequency difference modes form a moiré-type envelope. The vesica models the common core; the moiré models the residual relation.

The conjecture is supported only if the exact intersection and transporter certificates, together with an independently specified geometric realization, exhibit these properties. It is refuted in its strong form if the common core is trivial or if the proposed geometric residual has no well-defined periodic difference structure.

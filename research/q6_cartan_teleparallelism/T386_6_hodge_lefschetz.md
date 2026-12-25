# T386.6 — Hodge decomposition and exchange parity: bipyramid and Q6

## Scope

This audit adds the Hodge layer to the exact weighted sheaf of Example 5.3 and computes the induced exchange parity. It then computes the block-swap Lefschetz traces on the oriented cells of the 2-skeleton of the 6-cube.

The audit uses exact integer matrices and exact rational linear algebra for the bipyramid. The Q6 parity calculation uses an exact combinatorial trace enumeration and the independently established Betti numbers \((1,0,111)\). It does not construct a Q6 Cartan connection or a torsionful Weitzenböck formula.

## 1. Weighted sheaf on the heptagonal bipyramid

Use the conventions and matrices of T386.3:

- vertices \(A,B,v_0,\ldots,v_6\);
- edges \(e_i=[v_i,v_{i+1}], a_i=[A,v_i], b_i=[B,v_i]\);
- faces \(U_i=[A,v_i,v_{i+1}], L_i=[B,v_{i+1},v_i]\);
- weights \(q_A=q_B=3\) and \(q=(1,6,11,8,11,6,1)\).

The matrices have sizes \(D_0:21\times9\), \(D_1:14\times21\). The exact audit verifies
\[
D_1D_0=0,\qquad \operatorname{rank}D_0=8,\qquad
\operatorname{rank}D_1=13.
\]
Thus the sheaf cohomology dimensions are \((1,0,1)\), not vanishing in all degrees.

With the standard Euclidean inner products on the displayed cochain coordinates, define
\[
\Delta_0=D_0^TD_0,\quad
\Delta_1=D_0D_0^T+D_1^TD_1,\quad
\Delta_2=D_1D_1^T.
\]
The audit checks their exact ranks \((8,21,13)\), hence harmonic dimensions \((1,0,1)\), and the finite-dimensional Hodge decompositions.

## 2. Pole exchange on the oriented cochain complex

The exchange is fixed by the oriented basis:
- vertices: \(A\leftrightarrow B\), ring vertices fixed;
- edges: \(e_i\) fixed and \(a_i\leftrightarrow b_i\);
- faces: \(U_i\mapsto-L_i\), \(L_i\mapsto-U_i\).

Let its matrices be \(J_0,J_1,J_2\). The audit verifies
\[
J_k^2=I,\qquad D_0J_0=J_1D_0,\qquad D_1J_1=J_2D_1.
\]
It also checks that each standard Hodge Laplacian commutes with the corresponding exchange matrix.

The cochain parity dimensions are:
\[
\begin{array}{c|cc}
k&\dim C^k_+&\dim C^k_-\\\hline
0&8&1\\
1&14&7\\
2&7&7
\end{array}
\]
The differential ranks in the two parity sectors are respectively \((7,1)\) for \(D_0\) and \((7,6)\) for \(D_1\). The harmonic representatives have:
\[
\mathcal H^0=\mathcal H^0_+,\qquad
\mathcal H^1=0,\qquad
\mathcal H^2=\mathcal H^2_-.
\]
In particular, the unique degree-two harmonic class is odd under pole exchange. This is a property of the specified oriented sheaf complex and standard cochain inner products; it is not yet a statement about binocular perception or Cartan torsion.

## 3. Q6 block-swap Lefschetz audit

Write \(Q_6=\{0,1\}^3\oplus\{0,1\}^3\) and let
\[
S(x,y)=(y,x).
\]
Enumerating oriented cells in the cubical 2-skeleton gives the exact traces
\[
\operatorname{tr}(S|C^0)=8,\quad
\operatorname{tr}(S|C^1)=0,\quad
\operatorname{tr}(S|C^2)=-12.
\]
The degree-two trace is negative because each fixed square has its two free coordinate directions exchanged, reversing its orientation. There are 12 fixed oriented square cells.

The Lefschetz number is
\[
L(S)=8-0-12=-4.
\]
Using \((b_0,b_1,b_2)=(1,0,111)\), and the fact that \(S\) is an involution, this implies
\[
\operatorname{tr}(S|H^2)=-5.
\]
Therefore the two eigenspace dimensions are
\[
\dim H^2_+=\frac{111-5}{2}=53,\qquad
\dim H^2_- =\frac{111+5}{2}=58.
\]
This is a Lefschetz consequence, not a direct diagonalization of the 240-by-240 Q6 Hodge Laplacian. The previously known \(36+28\) split is on functions on the 64 vertices and is a different representation.

## 4. Relation to Bochner–Weitzenböck and torsion

This audit constructs the Hodge Laplacians from the sheaf differential and its adjoint. It does **not** identify a decomposition
\[
\Delta_k=\nabla^*\nabla+\mathcal R_k+\mathcal T_k.
\]
Such a formula requires an explicitly defined coefficient-bundle connection, metric, adjoint convention, and a derivation of the zeroth-order residual. In particular:
- the positive edge-curvature values reported in Example 5.3 are not automatically the endomorphism \(\mathcal R_k\);
- BGTD connection curvature, sheaf/Forman curvature, and Cartan torsion are distinct objects;
- adding a torsion cochain while leaving the differential and adjoint unchanged cannot by itself create a torsion-dependent term in the ordinary Hodge Laplacian.

The next open task is to define an equivariant metric connection on the sheaf coefficient bundle and derive its covariant Hodge/Weitzenböck identity. The odd harmonic class on the bipyramid and the 58-dimensional odd subspace of \(H^2(Q_6)\) are not identified by this note: a chain map intertwining both differentials and exchange actions is still required.

## Epistemic status

- **EXACT_CERTIFICATE:** bipyramid chain identity, ranks, Hodge Laplacian ranks, exchange equivariance, and harmonic parity for the stated matrices and inner products.
- **EXACT_LEFSCHETZ:** Q6 oriented-cell traces and the \(53+58\) decomposition, conditional only on the established Betti numbers \((1,0,111)\).
- **OPEN:** equivariant sheaf-to-Q6 chain map; Q6 Cartan connection; torsionful Bochner–Weitzenböck formula; binocular/Panum interpretation.

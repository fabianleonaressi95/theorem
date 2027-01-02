# GEOM-NARESSI-06U — Fano A2 module and binary-dihedral Majorana lift

**Parent:** PR #2028. **Depends on:** 06S Fano defect family, 06T stabilizer representation, and PR #2013 Majorana logical doublet.

## 1. The correct object to intertwine

The two-dimensional Fano summand is an \\(\mathbb F_2\\)-module, whereas the Majorana logical fibre is a complex Hilbert space. There is no literal scalar-linear map between them. The canonical bridge is instead:

1. lift the Fano module to the integral (A_2) root lattice;
2. pass to its real Euclidean representation;
3. identify that real plane with a plane in the logical Pauli operator space;
4. lift the resulting projective (S_3) action to its binary-dihedral subgroup in (SU(2)).

This distinguishes the homology module, the Pauli-operator plane, and the two-dimensional spinor state space.

## 2. Integral lift of the Fano module

The even-weight plane is
[
E_2=\{(x_1,x_2,x_3)\in\mathbb F_2^3:x_1+x_2+x_3=0\}.
]
It is the mod-two reduction of the (A_2) root lattice
[
\Lambda_{A_2}=\{(n_1,n_2,n_3)\in\mathbb Z^3:n_1+n_2+n_3=0\}.
]
Choose simple roots (c_1=e_1-e_2), (c_2=e_2-e_3). Their reductions are the Fano-plane basis ((1,1,0),(0,1,1)).

For (r=(123)) and (s=(12)), the integral matrices in this basis are
[
R=\begin{pmatrix}0&-1\\1&-1\end{pmatrix},\qquad
S=\begin{pmatrix}-1&1\\0&1\end{pmatrix}.
]
They satisfy
[
R^3=S^2=I,\qquad SRS=R^{-1}.
]
Modulo two,
[
\bar R=\begin{pmatrix}0&1\\1&1\end{pmatrix},\qquad
\bar S=\begin{pmatrix}1&1\\0&1\end{pmatrix},
]
which generate (GL(2,2)\cong S_3). The invariant Gram matrix is
[
G=\begin{pmatrix}2&-1\\-1&2\end{pmatrix},\qquad
R^TGR=S^TGS=G.
]
Thus the Fano two-dimensional module has an explicit integral (A_2)-lattice lift, not merely an abstract group isomorphism.

## 3. Identification with the logical Pauli plane

Let (X_M,Z_M) be the Hermitian anticommuting logical involutions of PR #2013 and set (Y_M=iX_MZ_M). The real operator plane
[
\mathcal P_M=\operatorname{span}_{\mathbb R}\{X_M,Y_M\}
]
has its Euclidean Hilbert–Schmidt metric.

The (A_2) metric is converted to the Euclidean metric by
[
C=\begin{pmatrix}\sqrt2&-1/\sqrt2\\0&\sqrt{3/2}\end{pmatrix},
\quad C^TC=G,
\quad
P=\begin{pmatrix}0&-1\\1&0\end{pmatrix},
\quad T=P^TC.
]
A direct calculation gives
[
TRT^{-1}=\begin{pmatrix}-1/2&-\sqrt3/2\\
\sqrt3/2&-1/2\end{pmatrix},
\qquad
TST^{-1}=\begin{pmatrix}1&0\\0&-1\end{pmatrix}.
]
These are exactly the adjoint actions on ((X_M,Y_M)) of
[
\widehat R=\exp(-i\pi Z_M/3)
=\tfrac12 I-\tfrac{i\sqrt3}{2}Z_M,
\qquad
\widehat S=-iX_M.
]
Indeed, conjugation by (widehat R) rotates the (X_M,Y_M) plane by (120^\circ), while conjugation by (widehat S) fixes (X_M) and reverses (Y_M).

This is an explicit intertwiner of the real (A_2) representation with the adjoint action on the logical Pauli plane. It does not identify F2 homology vectors with quantum state vectors.

## 4. The binary-dihedral lift

The logical operators obey
[
\boxed{
\widehat R^3=-I,\qquad
\widehat S^2=-I,\qquad
\widehat S\widehat R\widehat S^{-1}=\widehat R^{-1}.
}
]
The generated subgroup is the binary dihedral group of order 12 (often denoted (mathrm{Dic}_3)). Its central subgroup ({I,-I}) has quotient
[
mathrm{Dic}_3/\{\pm I\}\cong S_3.
]
Therefore the Fano (S_3) action on the Pauli plane is projective at the spinor level, with its exact lift supplied by the binary-dihedral subgroup of (SU(2)). A transposition does not lift to an order-two (SU(2)) operator: its lift squares to the spinorial central element (-I).

This is the precise Spin double-cover phenomenon. It is compatible with the earlier Spin/Spin-c dossiers, but it is not itself the Spin-c determinant character (-1). That determinant character belongs to the separate defect-loop construction and must not be silently identified with the central spinor phase.

## 5. Relation to the 06T Wilson line

The one-dimensional Wilson summand (langle(1,1,1)angle) is fixed by the Fano stabilizer and has defect sign (-1). The two-dimensional complement is the (A_2)-type module just lifted. Thus:
- the Wilson line carries the scalar (mathbb Z_2) character;
- the two-dimensional homology complement carries the (S_3) symmetry;
- the logical Majorana doublet carries the binary-dihedral spin lift of that (S_3) symmetry.

This gives a structured candidate for a combined action, but it does not yet prove that the Wilson character and the binary-dihedral central element are the same geometric transport. In particular, (-1) as a defect determinant and (-I) as a spinor operator are different representations until a common bundle/extension is constructed.

## 6. Epistemic register

- **PROVED:** the (A_2) root lattice reduces modulo two to the even-weight Fano module; the displayed integral matrices realize (S_3); the Gram form is invariant.
- **EXACT_CERTIFICATE:** the displayed real intertwiner (T) identifies the (A_2) action with the adjoint (D_3) action on (operatorname{span}(X_M,Y_M)); the logical lifts satisfy the binary-dihedral relations and generate a group of order 12.
- **OPEN:** identify this chosen (S_3) action with the actual geometric action on the 06T homology quotient using the explicit quotient-basis map from the audit, rather than only its abstract natural (GL(2,2)) module type.
- **OPEN:** combine the fixed Wilson line and binary-dihedral spin lift in one geometrically derived Spin-c bundle/extension.
- **OPEN:** show that the Fano generators correspond to actual admissible transports in the microscopic Q6/CSS construction and determine their full sector dependence.

## Reproduction

Run `python scripts/audit_geom_naressi_06u_a2_binary_dihedral.py`.

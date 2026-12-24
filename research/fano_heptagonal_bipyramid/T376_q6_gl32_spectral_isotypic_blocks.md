# T376 — Isotypic spectral blocks for the Heawood and Q6–Fano operators

## 1. Representation-theoretic setting

Let G=GL(3,2). From T375, the Heawood vertex module is
\[
V(H)=2\mathbf 1\oplus2V_6,
\]
while the 63-vertex expanded Q6–Fano graph has
\[
V(X)=4\mathbf 1\oplus6V_6\oplus V_7\oplus2V_8.
\]
The T373 isometric lift gives the invariant orthogonal splitting
\[
V(X)=\operatorname{im}J\oplus W_{49},
\qquad \operatorname{im}J\cong V(H).
\]

The Fano incidence matrix B satisfies BB^T=2I+J_7. Therefore its singular values are 3 on the constant line and sqrt(2) on the six-dimensional augmentation module V_6.

## 2. Heawood normalized adjacency and Laplacian

With line vertices first and point vertices second,
\[
N_H=\frac13\begin{pmatrix}0&B\\B^T&0\end{pmatrix},
\qquad \mathscr L_H=I-N_H.
\]

On the two-dimensional multiplicity space of the trivial representation, N_H has eigenvalues +1 and -1. On the two copies of V_6, its multiplicity-space matrix has off-diagonal singular scalar sqrt(2)/3. Consequently:
\[
\operatorname{Spec}(N_H)=
\{1,-1,(\sqrt2/3)^{(6)},(-\sqrt2/3)^{(6)}\},
\]
\[
\operatorname{Spec}(\mathscr L_H)=
\{0,2,(1-\sqrt2/3)^{(6)},(1+\sqrt2/3)^{(6)}\}.
\]

## 3. Lifted normalized operator on the 63-vertex graph

T373 proves N_X J=J N_H and N_X=0 on W_49. Thus the spectrum is the Heawood spectrum plus 49 zero eigenvalues:
\[
\operatorname{Spec}(N_X)=
\{1,-1,(\sqrt2/3)^{(6)},(-\sqrt2/3)^{(6)},0^{(49)}\},
\]
\[
\operatorname{Spec}(\mathscr L_X)=
\{0,2,(1-\sqrt2/3)^{(6)},(1+\sqrt2/3)^{(6)},1^{(49)}\}.
\]
The 49 added eigenvectors are fiber fluctuations. They are not homology classes; for the normalized graph Laplacian they have eigenvalue 1.

## 4. T372 coupled operator: exact blocks

Recall the distinct T372 operator
\[
\mathcal H_{Q6,F}=
\begin{pmatrix}
\overline L_Q&-\frac13B\\
-\frac13B^T&3I
\end{pmatrix},
\qquad
\overline L_Q=\frac{48}{7}I-\frac67J.
\]
It is G-invariant. On the trivial multiplicity space its exact 2x2 block is
\[
H_{\mathbf1}=\begin{pmatrix}6/7&-1\\-1&3\end{pmatrix}.
\]
Its trace, determinant and discriminant are 27/7, 11/7 and 421/49, so its eigenvalues are
\[
\frac{27-\sqrt{421}}{14},\quad
\frac{27+\sqrt{421}}{14},
\]
each with multiplicity one.

On the V_6 multiplicity space the exact block is
\[
H_{V_6}=\begin{pmatrix}48/7&-\sqrt2/3\\-\sqrt2/3&3\end{pmatrix}.
\]
Its trace, determinant and discriminant are 69/7, 1282/63 and 6953/441. Its eigenvalues are
\[
\frac{207-\sqrt{6953}}{42},\quad
\frac{207+\sqrt{6953}}{42},
\]
each with multiplicity six.

Both blocks have positive trace and determinant, proving positivity of this 14x14 coupled operator. These are precisely the T372 eigenvalues, now located in the irreducible G-isotypic sectors.

## 5. Scope and interpretation

Three operators must remain distinct:
1. the Heawood normalized graph Laplacian;
2. the normalized graph Laplacian on the 63-vertex expanded incidence graph;
3. the T372 averaged Q6/Fano coupled operator.

T376 gives exact spectral block decompositions for all three, using the T373/T375 invariant splitting. It does not identify any of them with the ordinary cubical Hodge Laplacian of the 2-skeleton of the six-cube. No new cubical homology statement is asserted.

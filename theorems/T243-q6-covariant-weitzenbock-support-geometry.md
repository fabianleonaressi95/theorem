# T243 — Covariance-support connection and discrete Hodge baseline on the Johnson surface

**Status:** OPEN — the edge connection, its exact face holonomy, and the bundle connection energy are now explicitly constructed; the Weitzenböck decomposition remains open pending an exact comparison with a bundle-valued Hodge Laplacian.  
**Depends on:** T171, T218, T228, T242.  
**Audit:** audits/q6_t243_covariant_weitzenbock.py.  
**Tests:** tests/test_q6_t243_covariant_weitzenbock.py.

## 1. Covariance support bundle

At each of the 20 vertices \(S\in\binom{[6]}3\), take the nine adjacent vertices as equal-weight landmarks in \(\mathbb Q^6\). The covariance
\[
\Sigma_S=\frac1{9}\sum_{T\sim S}(x_T-c_S)(x_T-c_S)^T,\qquad
c_S=\frac1{9}\sum_{T\sim S}x_T
\]
has rank 4 and kernel dimension 2. In this embedding its image is explicitly
\[
U_S=\left\{y\in\mathbb Q^6:
\sum_{i\in S}y_i=0,\quad
\sum_{i\notin S}y_i=0\right\}.
\]
Thus the covariance is positive semidefinite but degenerate on the ambient six-dimensional space. It is not inverted or misidentified as a Riemannian metric.

For adjacent \(S,T\), the audit gives
\[
\dim(U_S+U_T)=5,\qquad \dim(U_S\cap U_T)=3.
\]
The shared three-dimensional subspace is the fixed subspace of the coordinate exchange that takes \(S\) to \(T\).

## 2. Canonical edge transport

If \(S,T\) differ by exchanging \(i\in S\setminus T\) and \(j\in T\setminus S\), define \(P_{ST}\) to be the \(6\times6\) permutation matrix swapping coordinates \(i,j\). Then
\[
P_{ST}^TP_{ST}=I,\qquad
P_{ST}(U_S)=U_T,\qquad
P_{ST}|_{U_S\cap U_T}=I,\qquad
P_{TS}=P_{ST}^{-1}=P_{ST}.
\]
This removes the arbitrary normal-line sign: the transport is fixed by the ambient coordinate realization and by the requirement that the common support be fixed pointwise. It is a discrete metric connection on the rank-four support bundle.

## 3. Exact face holonomy

For each oriented triangular face \(S\to T\to R\to S\), form
\[
H_{STR}=P_{RS}P_{TR}P_{ST}|_{U_S}.
\]
The exact audit verifies on all 60 faces that this is a reflection:
\[
H_{STR}^2=I,\qquad
\operatorname{tr}(H_{STR}|_{U_S})=2,\qquad
\det(H_{STR}|_{U_S})=-1,\qquad
\operatorname{rank}(H_{STR}-I)=1.
\]
Equivalently, its eigenvalues on the four-dimensional fiber are \(1,1,1,-1\). The connection is therefore not flat: every triangular face has nontrivial order-two holonomy. This is a genuine discrete curvature/holonomy certificate for the specified connection, not yet the curvature endomorphism in a Weitzenböck formula.

## 4. Connection energy

Choose any exact basis matrix \(B_S\in\mathbb Q^{6\times4}\) for \(U_S\), and write a section as \(s_S=B_Sx_S\). The covariant edge difference is
\[
(\nabla s)_{ST}=B_Sx_S-P_{ST}B_Tx_T.
\]
The audit assembles the quadratic energy
\[
\mathcal E(s)=\sum_{\{S,T\}\in E}
\|B_Sx_S-P_{ST}B_Tx_T\|^2
=x^TK_{\nabla}x,
\]
where \(K_{\nabla}\) is an exact symmetric \(80\times80\) rational stiffness matrix. This defines the connection Laplacian relative to the block fiber Gram matrix. The construction is basis-independent at the level of the energy.

## 5. Ordinary Hodge baseline and remaining Weitzenböck problem

On the 20-vertex, 90-edge, 60-face surface, the ordinary simplicial coboundaries satisfy
\[
D_1D_0=0,\quad \operatorname{rank}D_0=19,\quad
\operatorname{rank}D_1=60.
\]
The unweighted ordinary 1-form Hodge Laplacian
\[
\Delta_1=D_0D_0^T+D_1^TD_1
\]
has size \(90\times90\), rank 79, and kernel dimension 11.

This \(\Delta_1\) acts on scalar edge cochains, whereas \(K_{\nabla}\) acts on sections of a rank-four bundle over vertices. They are not operators on the same space and cannot simply be subtracted or equated. To obtain a valid discrete Weitzenböck identity, the next task is to construct the corresponding bundle-valued cochain complex (including a face-level differential and its adjoint), specify its fiber metrics, and compare its Hodge Laplacian with the connection Laplacian plus a curvature endomorphism. The identity must be an exact matrix equality with stated sign conventions.

## 6. Scope

The edge transport, its 60 face holonomies, and the 80-dimensional connection energy are finite exact-rational constructions for this chosen embedding and connection. The Weitzenböck decomposition, a Levi-Civita connection, and a teleparallel torsion/curvature pair are not claimed here.

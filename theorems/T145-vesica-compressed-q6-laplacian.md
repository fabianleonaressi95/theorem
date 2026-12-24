# T145 — Vesica-compressed Q6 Laplacian

**Status:** EXACT_CERTIFICATE (finite combinatorial calculation); interpretation as a physical operator remains OPEN.

## 1. Setup

Use the Q6 graph with vertex set \(\{0,\ldots,63\}\), where
\[
g\sim h \iff g\oplus h=2^i\quad\text{for some }i\in\{0,\ldots,5\}.
\]
Its positive graph Laplacian is \(L=6I-A\).

The six T143 support labels, in the order of the six Vesica roots, are
\[
S=(3,5,9,4,2,14).
\]
Let \(\iota:\mathbb C^6\to\mathbb C^{64}\) be the coordinate isometry
\(\iota e_j=e_{S_j}\). Then the compressed operator is
\[
L_{\rm ves}=\iota^\dagger L\iota.
\]

Because \(\iota\) is a coordinate inclusion, its matrix entries are exactly
\[
(L_{\rm ves})_{jk}=L_{S_j,S_k}.
\]
In particular, every diagonal entry is 6. An off-diagonal entry is -1 precisely when the corresponding support labels are Q6-adjacent.

## 2. Exact induced adjacency

A direct XOR check gives exactly two edges in the induced graph on \(S\):
\[
3\sim2,\qquad 5\sim4.
\]
There are no other induced edges. In the ordered basis \(S=(3,5,9,4,2,14)\), therefore,
\[
\boxed{
L_{\rm ves}=
\begin{pmatrix}
6&0&0&0&-1&0\\
0&6&0&-1&0&0\\
0&0&6&0&0&0\\
0&-1&0&6&0&0\\
-1&0&0&0&6&0\\
0&0&0&0&0&6
\end{pmatrix}.}
\]
The two nontrivial blocks are each \(\begin{psmallmatrix}6&-1\\-1&6\end{psmallmatrix}\); the remaining two coordinates are isolated in the induced adjacency (but retain ambient diagonal degree 6 under compression).

Hence
\[
\boxed{\operatorname{Spec}(L_{\rm ves})=\{5,5,6,6,7,7\}}
\]
with multiplicities \(2,2,2\), respectively. The characteristic polynomial is
\[
(\lambda-5)^2(\lambda-6)^2(\lambda-7)^2.
\]
The matrix is positive definite; its smallest eigenvalue is 5.

## 3. Quadratic form and relation to T144

For \(z=(z_1,\ldots,z_6)\in\mathbb C^6\),
\[
\langle z,L_{\rm ves}z\rangle
=6\sum_{j=1}^6|z_j|^2
-2\operatorname{Re}(\overline z_1z_5+\overline z_2z_4).
\]
Equivalently, it is the ambient Q6 Laplacian quadratic form evaluated on the zero-extended field \(\iota z\). The ambient edges from the six support vertices to the 58 omitted vertices are not discarded: their contribution is retained in the diagonal 6. This is why the compressed matrix is not the intrinsic Laplacian of the induced two-edge graph (whose diagonal degrees would be 1,1,0,1,1,0).

T144 established for diagonal multiplication fields \(M_f\) that
\(\|[L,M_f]\|_F^2\) equals the Q6 Dirichlet energy. T145 addresses a different operation: compression of \(L\) to the six-dimensional T143 support subspace. The two results are compatible and should not be conflated.

## 4. Geometric interpretation and limits

T143's six labels are assigned to the six sixth-roots/antipodal Vesica coordinates. T145 proves that their *ambient Q6 adjacency* induces only two disjoint edges, not a six-cycle. Thus the circular order of the six geometric roots is not the same thing as adjacency in the binary cube.

This is a useful non-identification result: the Vesica sixfold geometry embeds isometrically as a six-dimensional coordinate subspace, but that fact alone does not transport a hexagonal nearest-neighbour operator. To obtain such an operator one would need additional, explicitly specified geometric data (for example a separate cycle adjacency or a connection/transport rule); it must not be silently substituted for the Q6-induced compression.

**Not proved:** a physical PSU/AntiTwin dynamics, a preferred connection, phase selection among the 29 free AntiTwin pairs, or equivalence with a continuous Vesica differential operator.

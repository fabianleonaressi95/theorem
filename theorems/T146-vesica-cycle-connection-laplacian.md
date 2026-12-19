# T146 — Vesica cycle and connection Laplacian

**Status:** EXACT_CERTIFICATE for the finite cycle, overlap, and zero-field spectrum; **CONDITIONAL/OPEN** for a physical connection or holonomy.

## 1. Put the six roots in their actual circular order

T143 uses the six roots
\[
\mathcal H=\{1,\omega,\omega^2,-1,-\omega,-\omega^2\},
\qquad \omega=e^{2\pi i/3}.
\]
The order written in that set is not their increasing angular order. The counterclockwise order is
\[
1,\ -\omega^2,\ \omega,\ -1,\ \omega^2,\ -\omega.
\]
Using T143's root-to-Q6-label map, the corresponding Q6 support order is
\[
C=(3,14,5,4,9,2).
\]
This is the six-cycle order used below. In particular, it is not the same ordering as the T143 support tuple \(S=(3,5,9,4,2,14)\).

## 2. Intrinsic Vesica cycle Laplacian

Define \(C_6\) on indices \(j\in\mathbb Z/6\mathbb Z\), with edges \(j\sim j+1\). Its positive graph Laplacian is
\[
L_{C_6}=2I-A(C_6)=
\begin{pmatrix}
2&-1&0&0&0&-1\\
-1&2&-1&0&0&0\\
0&-1&2&-1&0&0\\
0&0&-1&2&-1&0\\
0&0&0&-1&2&-1\\
-1&0&0&0&-1&2
\end{pmatrix}.
\]
Its spectrum is
\[
\boxed{\operatorname{Spec}(L_{C_6})=\{0,1,1,3,3,4\}},
\]
with characteristic polynomial
\[
\lambda(\lambda-1)^2(\lambda-3)^2(\lambda-4).
\]
This is the intrinsic nearest-neighbour operator on the six equally spaced roots. It is an additional geometric structure; it is not obtained merely by compressing the ambient Q6 Laplacian.

## 3. Exact comparison with the T145 compression

Reorder the T145 compressed operator into circular order \(C=(3,14,5,4,9,2)\). The induced Q6 edges are exactly
\[
3\sim2,\qquad 5\sim4.
\]
In circular indices these are the cycle edges \((5,0)\) and \((2,3)\). Thus exactly two of the six Vesica cycle edges are also Q6 edges; the other four cycle edges are absent from the induced Q6 graph.

The reordered ambient compression is
\[
L_{\rm ves}^{(C)}=
\begin{pmatrix}
6&0&0&0&0&-1\\
0&6&0&0&0&0\\
0&0&6&-1&0&0\\
0&-1&6&0&0&0\\
0&0&0&0&6&0\\
-1&0&0&0&0&6
\end{pmatrix}.
\]
It retains diagonal 6 because it is the compression of the *ambient* Q6 Laplacian. It is not \(L_{C_6}\), whose diagonal is 2. The two operators encode different adjacency/degree data and should remain separate.

## 4. U(1) connection on the Vesica cycle

A natural next operator, once a transport law is specified, is the unitary connection Laplacian. Assign a unit complex transport \(U_j\in U(1)\) to the oriented edge \(j\to j+1\), with indices modulo 6. Define
\[
(L_U z)_j=2z_j-U_jz_{j+1}-\overline{U_{j-1}}z_{j-1}.
\]
This operator is Hermitian and positive semidefinite, since its quadratic form is
\[
\langle z,L_Uz\rangle=\sum_{j=0}^{5}|z_j-U_jz_{j+1}|^2.
\]
Under a vertex-wise gauge change \(z_j\mapsto g_jz_j\), \(g_j\in U(1)\), the edge transports change by \(U_j\mapsto \overline{g_j}U_jg_{j+1}\). The gauge-invariant datum on a single cycle is the holonomy
\[
H=\prod_{j=0}^{5}U_j=e^{i\Phi}.
\]
A gauge can concentrate the holonomy on one edge. The spectrum then depends only on \(\Phi\):
\[
\boxed{\lambda_k(\Phi)=2-2\cos\!\left(\frac{2\pi k+\Phi}{6}\right),
\quad k=0,\ldots,5.}
\]
At trivial holonomy \(\Phi=0\), this reduces to the ordinary \(C_6\) spectrum above. For nontrivial holonomy the constant section is generally no longer a zero mode.

This supplies a mathematically well-defined place for a phase/transport variable, but does **not** determine its value from T143 or T145. The 29 free AntiTwin phases are not automatically this single cycle holonomy: identifying them requires an explicit restriction/connection map and a proof of gauge covariance.

## 5. Epistemic boundary

**Proved by finite calculation:** the circular root order, the cycle matrix and spectrum, the two-edge overlap with Q6, and the connection-Laplacian formula for prescribed unitary edge transports.

**Not proved:** a preferred \(U(1)\) connection, a physical interpretation of \(\Phi\), a map from the 29 AntiTwin phase parameters to \(\Phi\), or a dynamical equivalence between the cycle and Q6 operators.

The key outcome is a clean two-operator comparison: T145 gives the ambient Q6 compression; T146 adds the intrinsic Vesica cycle and, conditionally on transport data, its connection Laplacian. Neither is silently substituted for the other.

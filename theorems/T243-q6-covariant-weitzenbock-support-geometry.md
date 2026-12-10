# T243 — Covariance-support connection and bundle-valued Hodge operator on the Johnson surface

**Status:** OPEN — the edge connection, its exact face holonomy, bundle-valued covariant differentials, curvature defect, and metric Hodge operator are explicitly constructed; the Weitzenböck decomposition remains open pending a geometric rough-Laplacian/curvature split.  
**Depends on:** T171, T218, T228, T242.  
**Audit:** audits/q6_t243_covariant_weitzenbock.py.  
**Tests:** tests/test_q6_t243_covariant_weitzenbock.py.

## 1. Covariance support bundle

At each of the 20 vertices \(S\in\binom{[6]}3\), take the nine adjacent vertices as equal-weight landmarks in \(\mathbb Q^6\). The covariance
\[
\Sigma_S=\frac1{9}\sum_{T\sim S}(x_T-c_S)(x_T-c_S)^T,\qquad
c_S=\frac1{9}\sum_{T\sim S}x_T
\]
has rank 4 and kernel dimension 2. In this embedding its image is
\[
U_S=\left\{y\in\mathbb Q^6:
\sum_{i\in S}y_i=0,\quad
\sum_{i\notin S}y_i=0\right\}.
\]
It is positive semidefinite but degenerate on the ambient six-dimensional space, so it is not inverted or misidentified as a Riemannian metric.

For adjacent \(S,T\), the audit gives
\[
\dim(U_S+U_T)=5,\qquad \dim(U_S\cap U_T)=3.
\]

## 2. Canonical edge transport and face holonomy

If \(S,T\) differ by exchanging \(i\in S\setminus T\) and \(j\in T\setminus S\), define \(P_{ST}\) as the ambient coordinate transposition \((i\,j)\). It is orthogonal, maps \(U_S\) onto \(U_T\), fixes \(U_S\cap U_T\) pointwise, and satisfies \(P_{TS}=P_{ST}^{-1}=P_{ST}\).

For every oriented face \(S\to T\to R\to S\), the audit computes
\[
H_{STR}=P_{RS}P_{TR}P_{ST}|_{U_S}.
\]
All 60 face holonomies are reflections:
\[
H_{STR}^2=I,\quad \operatorname{tr}H_{STR}=2,\quad
\det H_{STR}=-1,\quad \operatorname{rank}(H_{STR}-I)=1.
\]
Their fiber eigenvalues are \(1,1,1,-1\). This is a non-flat discrete metric connection with an exact order-two holonomy certificate on every triangular face.

## 3. Connection energy on vertex sections

For exact basis matrices \(B_S\in\mathbb Q^{6\times4}\) of \(U_S\), write \(s_S=B_Sx_S\). The covariant edge difference is
\[
(\nabla s)_{ST}=B_Sx_S-P_{ST}B_Tx_T.
\]
The audit assembles
\[
\mathcal E(s)=\sum_{\{S,T\}\in E}
\|B_Sx_S-P_{ST}B_Tx_T\|^2=x^TK_\nabla x,
\]
with \(K_\nabla\) an exact symmetric \(80\times80\) stiffness matrix.

## 4. Bundle-valued covariant differentials

Orient every edge and face by increasing vertex order. Put the fiber of an edge at its least vertex and the fiber of a face at its least vertex. In local fiber coordinates, define
\[
(d_A^0s)_{uv}=P_{uv}s_v-s_u,
\]
and
\[
(d_A^1\alpha)_{uvw}
=P_{uv}\alpha_{vw}-\alpha_{uw}+\alpha_{uv},
\qquad u<v<w,
\]
where \(P_{uv}\) transports from the fiber at \(v\) back to the fiber at \(u\). The audit builds these as exact rational matrices
\[
d_A^0:\mathbb Q^{80}\to\mathbb Q^{360},\qquad
d_A^1:\mathbb Q^{360}\to\mathbb Q^{240}.
\]
Because the connection is curved, these maps do **not** form a cochain complex. Instead,
\[
(d_A^1d_A^0s)_{uvw}
=(P_{uv}P_{vw}-P_{uw})s_w.
\]
The audit verifies that each of the 60 face curvature-defect blocks has rank exactly one. This is the discrete \(d_A^2=F_A\) relation in the chosen conventions.

## 5. Metric bundle Hodge operator

The basis Gram matrices induce block fiber metrics \(G_0,G_1,G_2\). The audit forms the metric adjoints
\[
(d_A^0)^*=G_0^{-1}(d_A^0)^TG_1,\qquad
(d_A^1)^*=G_1^{-1}(d_A^1)^TG_2
\]
and the degree-one bundle Hodge operator
\[
\Delta_{A,1}=d_A^0(d_A^0)^*+(d_A^1)^*d_A^1
\]
as an exact \(360\times360\) matrix. It verifies self-adjointness in the edge-fiber metric:
\[
G_1\Delta_{A,1}=\Delta_{A,1}^TG_1.
\]
This operator is well-defined and positive semidefinite, even though \(d_A^1d_A^0\ne0\).

## 6. What remains for Weitzenböck

The construction now provides the connection, face holonomy, curvature defect, and a bundle-valued Hodge operator. A Weitzenböck formula still requires a geometrically specified rough Laplacian on these edge cochains and a curvature endomorphism on the same 360-dimensional space. The identity
\[
\Delta_{A,1}=\nabla_A^*\nabla_A+\mathcal R_A
\]
must then be checked as an exact rational matrix equality, with the rough derivative and \(\mathcal R_A\) defined independently from the Hodge operator. Defining \(\mathcal R_A\) merely as the residual would be tautological and is not accepted as a proof.

The ordinary scalar simplicial Hodge Laplacian remains a separate baseline: it acts on 90 scalar edge cochains, has rank 79, and kernel dimension 11. It is not equated with the 360-dimensional bundle operator.

## 7. Scope

All claims in this card concern the specified finite embedding, the coordinate-swap metric connection, and exact rational linear algebra. No Levi-Civita connection, teleparallel torsion pair, continuum gravitational result, or completed Weitzenböck identity is claimed.

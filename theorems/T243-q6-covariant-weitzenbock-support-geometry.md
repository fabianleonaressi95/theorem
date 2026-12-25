# T243 — Covariance-support connection and bundle-valued Hodge operator on the Johnson surface

**Status:** OPEN pending CI — the audit now constructs an independent edge-graph rough Laplacian and a face-holonomy curvature candidate, then tests their exact matrix identity with the bundle Hodge operator.  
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

For adjacent \(S,T\),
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
Their fiber eigenvalues are \(1,1,1,-1\).

## 3. Bundle-valued covariant differentials and Hodge operator

Orient edges and faces by increasing vertex order; place each cell's fiber at its least vertex. In local coordinates,
\[
(d_A^0s)_{uv}=P_{uv}s_v-s_u,\qquad
(d_A^1\alpha)_{uvw}=P_{uv}\alpha_{vw}-\alpha_{uw}+\alpha_{uv}.
\]
The exact matrices have dimensions
\[
d_A^0:\mathbb Q^{80}\to\mathbb Q^{360},\qquad
d_A^1:\mathbb Q^{360}\to\mathbb Q^{240}.
\]
Their composition is the curvature defect
\[
(d_A^1d_A^0s)_{uvw}=(P_{uv}P_{vw}-P_{uw})s_w,
\]
with rank-one block on each of the 60 faces.

Using the cellwise Gram matrices \(G_0,G_1,G_2\), the audit forms metric adjoints and
\[
\Delta_{A,1}=d_A^0(d_A^0)^*+(d_A^1)^*d_A^1
\]
as a \(360\times360\) matrix, and checks \(G_1\Delta_{A,1}=\Delta_{A,1}^TG_1\).

## 4. Independent rough Laplacian

The rough operator is not defined by subtracting from \(\Delta_{A,1}\). Its underlying graph is the line graph of the triangular surface: two edge-cells are adjacent when they occur as two sides of one triangular face. For adjacent edges \(e,f\), let \(z=e\cap f\), and let \(b_e,b_f\) be their least vertices. Define transport from the fiber at \(b_f\) to the fiber at \(b_e\) by the two-step path
\[
Q_{e\leftarrow f}=P_{b_ez}P_{zb_f},
\]
omitting an identity factor when a basepoint equals \(z\). The rough energy is
\[
\mathcal E_{\rm rough}(x)=
\sum_{\{e,f\}\text{ adjacent}}
\|B_{b_e}x_e-Q_{e\leftarrow f}B_{b_f}x_f\|^2.
\]
Its stiffness matrix \(K_{\rm rough}\) is assembled independently from these edge-adjacency transports; the operator is \(L_{\rm rough}=G_1^{-1}K_{\rm rough}\). The audit verifies exact symmetry of the stiffness and metric self-adjointness of \(L_{\rm rough}\).

## 4A. Exact full-star support audit

The incomplete face-line-graph adjacency is not used as a proxy for the vertex contribution. The audit now extracts the two summands of the metric Hodge operator separately,
\[
V_A=d_A^0(d_A^0)^*,\qquad C_A=(d_A^1)^*d_A^1,
\qquad \Delta_{A,1}=V_A+C_A.
\]
It enumerates the nonzero off-diagonal 4-by-4 blocks of each summand and checks their supports against independently enumerated cell incidences:

- \(V_A\) has exactly 720 off-diagonal edge-pair blocks, precisely all unordered pairs of edges sharing a vertex;
- \(C_A\) has exactly 180 off-diagonal edge-pair blocks, precisely the three edge-pairs in each of the 60 triangular faces;
- the two matrices sum exactly to \(\Delta_{A,1}\).

This is a sharper exact sparsity statement than the previous 540-pair obstruction: it identifies the complete vertex-star coupling that the truncated rough candidate omitted. It is still an operator-level Hodge decomposition, not a Weitzenböck theorem: no claim is made that \(V_A\) is a geometrically canonical rough Laplacian or that \(C_A\) is a zeroth-order curvature endomorphism.

## 4B. Second candidate: complete vertex-star rough energy

A second graph-connection energy is now assembled on the complete incidence graph of edge-cells: two distinct edge-cells are adjacent whenever they share a vertex, whether or not they lie in a common triangular face. Thus the candidate uses all
\[
20\binom{9}{2}=720
\]
unordered pairs. For a pair \(e,f\) meeting at \(z\), the transport is the two-step coordinate-swap transport from the least vertex of \(f\) to \(z\), then to the least vertex of \(e\). Each pair contributes the squared norm of the transported difference, using the induced rank-four fiber Gram metrics. This defines a symmetric stiffness matrix independently of the Hodge residual.

The corresponding operator \(L_{\mathrm{star}}=G_1^{-1}K_{\mathrm{star}}\) is checked for metric self-adjointness. The audit then tests, without fitting coefficients,
\[
\Delta_{A,1}\stackrel{?}{=}L_{\mathrm{star}}+R_{\mathrm{hol}}.
\]
The exact residual block count and the equality flag are emitted by the audit and asserted to have the expected data types by the unit tests. A zero residual would certify this specific identity; a nonzero residual leaves T243 OPEN. In either case, support agreement alone is not treated as proof: the matrix entries, metric weights, and transports determine the test.

## 4C. Complete-star covariant divergence (corrected operator-level split)

The complete vertex-star coupling is not correctly represented by the pairwise
complete-graph energy in §4B. A star Laplacian built from all pairwise
differences has diagonal degree contributions that are not those of
\(d_A^0(d_A^0)^*\). The required first-order star map is instead the
covariant divergence on each oriented star.

For an oriented edge \(e=(u,v)\), based at its least endpoint \(u\), let
\(T_{uv}\) be the coordinate transport from the fiber at \(v\) to the
fiber at \(u\). Define \(\mathsf{Div}_A:C^1_A\to\bigoplus_v U_v\) by
the local contributions
\[
(\mathsf{Div}_A x)_u\mathrel{+}= -x_e,\qquad
(\mathsf{Div}_A x)_v\mathrel{+}=T_{uv}^{-1}x_e.
\]
This is assembled directly from oriented incidence and the connection
transports, rather than by subtracting an operator from the Hodge Laplacian.
The exact audit checks
\[
\mathsf{Div}_A=(d_A^0)^*,\qquad
d_A^0\mathsf{Div}_A=d_A^0(d_A^0)^*,
\]
including the induced fiber Gram metrics. Consequently its off-diagonal
support consists of all 720 unordered pairs of incident edge-cells.

The remaining term is then exactly
\[
\Delta_{A,1}-d_A^0\mathsf{Div}_A=(d_A^1)^*d_A^1.
\]
It has 180 nonzero off-diagonal edge-pair blocks, one pair for each pair of
sides of a triangular face. It is therefore not a zeroth-order,
block-diagonal endomorphism of edge fibers. This construction establishes
the complete-star divergence part, but **does not establish a Weitzenböck
formula**: the face-curl term still has differential support. The pairwise
complete-star graph candidate of §4B remains a separate candidate and is
not identified with this divergence operator.

## 5. Independent holonomy-curvature candidate

For each edge-cell \(e\), sum the face curvature operators \(I-H_\tau\) over its incident triangular faces \(\tau\), transporting each from the face basepoint to the edge basepoint. In local coordinates this defines a block-diagonal endomorphism \(R_{\rm hol}\) of the 360-dimensional edge-fiber space:
\[
(R_{\rm hol})_e=
\sum_{\tau\supset e}
T_{e,\tau}(I-H_\tau)T_{e,\tau}^{-1}.
\]
No coefficient is fitted from the Hodge residual. Since each \(H_\tau\) is an orthogonal reflection, every summand is positive semidefinite and self-adjoint in the transported fiber metric.

The audit tests the non-tautological candidate identity
\[
\boxed{\Delta_{A,1}\stackrel{?}{=}L_{\rm rough}+R_{\rm hol}}.
\]

**The chosen candidate is structurally obstructed.** Each of the 20 vertices has valence 9, hence there are
\[
20\binom 92=720
\]
unordered pairs of distinct edge-cells sharing a vertex. Only 180 pairs are sides of a common triangular face (three per face), so 540 incident pairs are absent from the chosen line graph. For any such nonfacial incident pair \(e,f\), the \(d_A^0(d_A^0)^*\) term has a nonzero \(4\times4\) off-diagonal block: both edge-to-vertex incidence blocks and the vertex Gram inverse are invertible. The \((d_A^1)^*d_A^1\) term contributes zero there because no face contains both edges. By construction, \(L_{\rm rough}\) also has zero there, and \(R_{\rm hol}\) is block diagonal. Thus the proposed equality cannot hold. The audit records an explicit exact matrix witness in addition to the 540-pair count.

This rejects this particular line-graph rough operator, not the general possibility of a discrete Weitzenböck formula. A viable rough operator must include the full vertex-incidence coupling (or derive a different first-order operator) before a local curvature remainder can be tested. The residual is not relabelled curvature.

## 5A. Link to the PSU–Anti-Twin continuum program

T243 supplies a finite-rank internal transport system, not automatically the
Weitzenböck spin connection of a spacetime tetrad. In the PSU T2 model the
teleparallel spin connection is flat, whereas the T243 face transports have
reflection holonomy H_tau^2=I, det H_tau=-1. A direct identification on
contractible face loops is therefore obstructed.

The consistent current interpretation is as an internal PSU/Anti-Twin bundle
connection, coupled to the tetrad through the matter action and its metric.
A continuum map must still provide fiber maps Psi_v, a limiting connection
A_mu, and a holonomy/convergence estimate. The TEGR field equations,
matter-action closure, throat NEC source and lapse matching are tracked in
PR #1302 and in
docs/research/T243_PSU_ANTI_TWIN_DISCRETE_CONTINUUM_BRIDGE.md.
This link is a programmatic dependency, not a claim that the two connections
have already been identified.

## 6. Separate scalar baseline and scope

The ordinary scalar simplicial Hodge Laplacian acts on 90 scalar edge cochains; its audited rank is 79 and its kernel dimension is 11. It is not identified with the bundle operator.

All constructions concern the specified finite embedding and coordinate-swap connection. No Levi-Civita connection, teleparallel torsion pair, continuum gravitational result, or successful Weitzenböck identity is claimed unless the exact candidate equality passes in CI.

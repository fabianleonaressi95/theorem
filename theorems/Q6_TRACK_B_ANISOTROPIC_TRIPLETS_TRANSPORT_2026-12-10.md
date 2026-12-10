# Q6 Track B — theorems on anisotropic triplet transport

**Date:** 2026-12-10  
**Status:** Theorems 1–4 and 6 are exact algebraic statements with finite combinatorial cochain-map certificates where specified. Theorem 5 is conditional. Archive-backed prefix ranks, Hodge blocks, and PL/SDR conclusions remain OPEN until their numerical and topological gates pass.

## 0. Objects and conventions

Let \(K=Q_6^{(2)}\) be the oriented cubical two-skeleton, with 64 vertices, 192 oriented edges and 240 square faces. Let \(X=(x_v)_{v\in V(K)}\in\mathbb R^{64\times3}\) be the archived point cloud. Let
\[
J_A,J_B\in\mathbb R^{188\times3},\qquad J=[J_A\;J_B]\in\mathbb R^{188\times6},
\]
be the two archive-defined coefficient frames, and let \(Q_{\rm tangent}\in\mathbb R^{192\times188}\) be interpreted in its archived vertex-major Cartesian displacement ordering. Define \(U=Q_{\rm tangent}J\in\mathbb R^{192\times6}\), then reshape its columns into six nodal vector fields \(u^{(a)}:V(K)\to\mathbb R^3\).

For an oriented edge \(e=(v,w)\), define the piecewise-linear nodal line-integral operator
\[
(\mathcal B_1u)_e
=\int_{[x_v,x_w]}u\cdot dx
=\frac12(u_v+u_w)\cdot(x_w-x_v).
\]
Here the vector field is linearly interpolated along the straight segment. Set
\[
Y=\mathcal B_1U=[Y_A\;Y_B]\in\mathbb R^{192\times6}.
\]
All edge rows use the same fixed orientation and ordering as the cubical incidence matrices. In particular, \(Q_{\rm tangent}J\) is a nodal displacement frame, not an edge-cochain frame.

Let \(\Gamma\) be the face-centre fan triangulation and \(T_U\) the common relative staircase triangulation. The certified cubical-to-fan extension matrices are
\[
E_0\in\mathbb R^{304\times64},\quad
E_1\in\mathbb R^{1152\times192},\quad
E_2\in\mathbb R^{960\times240}.
\]
Let \(r:T_U\to\Gamma\) be the simplicial retraction fixing \(\Gamma\) and sending each cross-edge midpoint \(m_{ab}\) to its republic endpoint \(a\). Write \(I_k=r^*E_k\). For each prefix \(N_r\subset T_U\), let \(\rho_{k,r}\) be restriction to its oriented \(k\)-simplices, and define
\[
L_r=\rho_{1,r}I_1\mathcal B_1Q_{\rm tangent},\qquad
Y_r=L_rJ=[Y_{A,r}\;Y_{B,r}].
\]

## Theorem 1 — Nodal displacement induces an oriented degree-one cochain frame

Let \(X_v,X_w,u_v,u_w\in\mathbb R^3\), and interpolate \(u\) affinely on the straight segment from \(X_v\) to \(X_w\). Then
\[
\int_{[X_v,X_w]}u\cdot dx
=\frac12(u_v+u_w)\cdot(X_w-X_v).
\]
Reversing the edge orientation changes the sign. Consequently \(\mathcal B_1\) is a well-defined linear map from nodal vector fields to oriented edge 1-cochains, once the point cloud, edge orientation, and edge ordering are fixed.

**Proof.** Parameterize the segment by \(x(t)=X_v+t(X_w-X_v)\), \(0\le t\le1\), and the affine field by \(u(t)=u_v+t(u_w-u_v)\). The integral is
\[
\int_0^1u(t)\cdot(X_w-X_v)\,dt
=\left(\frac12u_v+\frac12u_w\right)\cdot(X_w-X_v).
\]
Reversal replaces \(X_w-X_v\) by its negative and exchanges the endpoint average, hence negates the integral. Linearity is immediate. \(\square\)

**Scope.** This is a geometric line-integral map, not the edge-strain map \((u_w-u_v)\cdot\widehat{(X_w-X_v)}\), and not by itself a cochain map between different degrees.

## Theorem 2 — Exact cubical-to-métro cochain transfer

Assume the squarewise tensor-product Whitney extension is defined by the dyadic radial integrals and quarter-face curl split in the implementation script q6_track_b_relative_metro_cochain_transfer.py. Assume \(r:T_U\to\Gamma\) is the stated simplicial map. Then
\[
d_\Gamma^0E_0=E_1d_K^0,\qquad
d_\Gamma^1E_1=E_2d_K^1,
\]
and
\[
I_k=r^*E_k
\]
is a cochain map from \(C^\bullet(K)\) to \(C^\bullet(T_U)\) in degrees 0, 1, 2:
\[
d_{T_U}^k I_k=I_{k+1}d_K^k,\qquad k=0,1.
\]
For every prefix subcomplex \(N_r\), restriction is also a cochain map:
\[
d_{N_r}^k\rho_{k,r}=\rho_{k+1,r}d_{T_U}^k.
\]
Therefore the composite \(L_r=\rho_{1,r}I_1\mathcal B_1Q_{\rm tangent}\) is a well-defined linear map from the six archive coefficient directions to degree-one cochains on \(N_r\).

**Proof.** The two identities for \(E_\bullet\) are the local Stokes identities on each square: the radial Whitney integrals give the boundary values of the extended 1-form, and each fan triangle receives one quarter of the square 2-cochain. The implementation assembles the global matrices and checks both commutators with zero defect. Since \(r\) is simplicial, simplicial pullback commutes with coboundary; composition preserves the cochain-map identities. Restriction to a subcomplex commutes with coboundary by the definition of simplicial cochains. Composition with the linear map \(\mathcal B_1Q_{\rm tangent}\) is then well-defined. \(\square\)

**Certificate path:** scripts/audits/q6_track_b_relative_metro_cochain_transfer.py; tests/test_q6_track_b_relative_metro_cochain_transfer.py. The exact dyadic formulas are stated in research/Q6_TRACK_B_RELATIVE_METRO_COCHAIN_TRANSFER_2026-12-10.md. The implementation currently verifies the dyadic identities in floating-point arithmetic; the theorem proof is the local rational Stokes calculation, not a claim that floating-point zero alone is a formal proof.

## Theorem 3 — Necessary and sufficient criterion for joint six-mode survival

For a fixed prefix \(r\), let \(L_r\) be as above and \(J=[J_A\;J_B]\). Then the transported joint frame has rank six if and only if
\[
\ker(L_rJ)=\{0\}.
\]
Equivalently, no nonzero linear combination of the six archive modes is annihilated by the composite nodal-to-edge, Whitney-extension, simplicial-pullback, and prefix-restriction map. The two sectors are separately active if and only if
\[
\operatorname{rank}(L_rJ_A)=\operatorname{rank}(L_rJ_B)=3.
\]
Joint rank six implies both sector ranks are three, but the converse need not hold: two rank-three images may intersect nontrivially.

**Proof.** The six columns of \(L_rJ\) are linearly independent exactly when the associated map \(\mathbb R^6\to C^1(N_r)\) has trivial kernel. The sector statements are the same rank-nullity argument on each copy of \(\mathbb R^3\). If the joint rank is six, every subset of its six columns is independent. Conversely, two independent triples need not have a direct sum, so separate rank three does not imply joint rank six. \(\square\)

This is the correct prefixwise survival gate. It is not a statement that the gate passes for any particular prefix.

## Theorem 4 — Positive Hodge mass and the six-by-six Gram block

Let \(M_{1,r}\) be symmetric positive definite on \(C^1(N_r)\), and let \(Y_r=[Y_{A,r}\;Y_{B,r}]\). Define the sector Gram matrices
\[
G_{A,r}=Y_{A,r}^TM_{1,r}Y_{A,r},\qquad
G_{B,r}=Y_{B,r}^TM_{1,r}Y_{B,r},
\]
and the joint Gram matrix \(G_r=Y_r^TM_{1,r}Y_r\). Then \(G_{A,r}\succ0\) iff \(\operatorname{rank}Y_{A,r}=3\), \(G_{B,r}\succ0\) iff \(\operatorname{rank}Y_{B,r}=3\), and \(G_r\succ0\) iff \(\operatorname{rank}Y_r=6\). On separately active sectors, set
\[
Z_{A,r}=Y_{A,r}G_{A,r}^{-1/2},\qquad
Z_{B,r}=Y_{B,r}G_{B,r}^{-1/2},\qquad Z_r=[Z_{A,r}\;Z_{B,r}].
\]
Then each sector is individually mass-orthonormal, \(Z_{s,r}^TM_{1,r}Z_{s,r}=I_3\); the cross-sector mass block need not vanish.

For a symmetric positive-semidefinite Hodge stiffness \(A_{1,r}\), the compressed Hodge block
\[
\mathscr H_r=Z_r^TA_{1,r}Z_r
=\begin{pmatrix}H_{A,r}&C_{AB,r}\\C_{AB,r}^T&H_{B,r}\end{pmatrix}
\]
is positive semidefinite. The cross-block \(C_{AB,r}\) vanishes exactly when the two whitened sectors are orthogonal for the \(A_{1,r}\)-energy. This is distinct from orthogonality in the mass metric \(M_{1,r}\).

**Proof.** For every \(c\in\mathbb R^6\), \(c^TG_rc=(Y_rc)^TM_{1,r}(Y_rc)\). Positive definiteness of \(M_{1,r}\) makes this strictly positive for every nonzero \(c\) exactly when \(Y_r\) has trivial kernel, equivalently rank six. The same argument applies to each three-column sector. The stated sector whitening follows by construction. Positive semidefiniteness of the compression follows from \(q^T\mathscr H_rq=(Z_rq)^TA_{1,r}(Z_rq)\ge0\). The cross-block is zero precisely when every A-vector is energy-orthogonal to every B-vector. \(\square

## Theorem 5 — Exact energy-excess identity on the joint sector

Let \(d_c^k,d_f^k\) be coarse and fine coboundaries, and let \(I_k\) be a cochain map. Let \(M_{k,c},M_{k,f}\) be symmetric positive-definite mass matrices. Define
\[
\delta_\bullet^0=M_{0,\bullet}^{-1}(d_\bullet^0)^TM_{1,\bullet},
\qquad R=\delta_f^0I_1-I_0\delta_c^0.
\]
Assume the cochain identities in degrees zero and one, the mass isometries in degrees zero, one and two
\[
I_k^TM_{k,f}I_k=M_{k,c},\qquad k=0,1,2,
\]
and the projected codifferential-defect orthogonality
\[
I_0^TM_{0,f}R=0.
\]
For the degree-one Hodge energies \(A_{1,c},A_{1,f}\) formed from exact and coexact parts under these conventions,
\[
I_1^TA_{1,f}I_1-A_{1,c}=R^TM_{0,f}R\succeq0.
\]
Consequently, for any full-rank six-frame \(Z=[Z_A\;Z_B]\),
\[
Z^T(I_1^TA_{1,f}I_1-A_{1,c})Z
=(RZ)^TM_{0,f}(RZ)\succeq0.
\]
Its A/B block \(E_{AB}=Z_A^TR^TM_{0,f}RZ_B\) need not vanish. Positivity of the full six-by-six excess therefore does not imply preservation of zero cross-coupling.

**Proof.** Under the degree-zero mass isometry and cochain commutation, the codifferential defect is \(R=\delta_fI_1-I_0\delta_c\). The assumed projected orthogonality \(I_0^TM_{0,f}R=0\) removes the mixed coarse/fine cross term when expanding the pulled-back exact energy. The degree-one and degree-two mass isometries and the degree-one cochain identity preserve the coexact contribution. The remaining term is exactly \(R^TM_{0,f}R\). Congruence with \(Z\) gives the six-dimensional identity. Positive semidefiniteness is preserved by congruence. A positive-semidefinite block matrix can have nonzero off-diagonal blocks, so no vanishing conclusion for \(E_{AB}\) follows. \(\square\)

**Status boundary.** The identity has been checked numerically for the separate nested cubical refinement in Q6_WHITNEY_HODGE_TRANSPORT_AUDIT_2026-12-04.md, including the projected defect orthogonality. Its hypotheses are not certified for the relative métro transfer \(I_\bullet=r^*E_\bullet\). In particular, \(E_\bullet\) is a cochain prolongation, not an asserted mass isometry. Do not apply this identity to the métro before assembling the masses and checking every hypothesis.

## Theorem 6 — Quantitative anisotropy survival bound

Let \(H_s\) and \(E_{ss}\) be symmetric \(3\times3\) matrices and define
\[
\operatorname{dev}(B)=B-\tfrac13\operatorname{tr}(B)I_3.
\]
Then
\[
\|\operatorname{dev}(H_s+E_{ss})\|_F
\ge
\|\operatorname{dev}(H_s)\|_F-\|\operatorname{dev}(E_{ss})\|_F.
\]
In particular, if
\[
\|\operatorname{dev}(E_{ss})\|_F
<
\|\operatorname{dev}(H_s)\|_F,
\]
then the transported sector remains anisotropic.

**Proof.** The deviatoric projection is linear. Apply the reverse triangle inequality to
\(\operatorname{dev}(H_s+E_{ss})=\operatorname{dev}(H_s)+\operatorname{dev}(E_{ss})\). \(\square\)

## Theorem 7 — Prefixwise persistence of sector anisotropy

Fix one sector \(s\in\{A,B\}\). Let \(H_{s,*}\) be its symmetric \(3\times3\) Hodge matrix at a reference prefix, and let \(H_{s,r}\) be its symmetric Hodge matrix at another prefix. Both matrices must be expressed in the **same declared coefficient gauge**; in this project the audit uses the archived coefficient ordering and symmetric mass whitening at each prefix. Put
\[
\Delta_{s,r}=H_{s,r}-H_{s,*},\qquad
\operatorname{dev}(H)=H-\tfrac13\operatorname{tr}(H)I_3.
\]
Then
\[
\|\operatorname{dev}(H_{s,r})\|_F
\ge
\|\operatorname{dev}(H_{s,*})\|_F
-\|\operatorname{dev}(\Delta_{s,r})\|_F.
\]
In particular, the sufficient condition
\[
\boxed{\|\operatorname{dev}(\Delta_{s,r})\|_F
<
\|\operatorname{dev}(H_{s,*})\|_F}
\]
certifies that sector \(s\) remains anisotropic at prefix \(r\).

A second sufficient condition follows from Weyl's eigenvalue perturbation bound:
\[
\lambda_{\max}(H_{s,r})-\lambda_{\min}(H_{s,r})
\ge
\lambda_{\max}(H_{s,*})-\lambda_{\min}(H_{s,*})
-2\|\Delta_{s,r}\|_2.
\]
Thus a strictly positive right-hand side also certifies non-isotropy.

**Proof.** Linearity of the deviatoric projection gives
\[
\operatorname{dev}(H_{s,r})
=\operatorname{dev}(H_{s,*})+\operatorname{dev}(\Delta_{s,r}).
\]
The reverse triangle inequality proves the first bound. For the second, Weyl's inequalities give
\(\lambda_{\max}(H_{s,r})\ge\lambda_{\max}(H_{s,*})-\|\Delta_{s,r}\|_2\) and
\(\lambda_{\min}(H_{s,r})\le\lambda_{\min}(H_{s,*})+\|\Delta_{s,r}\|_2\).
Subtracting proves the claim. A symmetric matrix is isotropic exactly when its deviator vanishes, equivalently when its spectral spread is zero. \(\square\)

**Interpretation and limitation.** Apply this theorem independently to A and B. It proves persistence only when the measured perturbation bound is smaller than the reference anisotropy. It does not assert that the bound is small on the actual 305 prefixes. Since the audit compares matrices after prefixwise symmetric mass whitening, the comparison is in the declared archive coefficient gauge; it is not a basis-free identification of physical principal axes. If the reference sector is isotropic, this criterion cannot certify anisotropy at later prefixes.

**Executable audit:** \`anisotropy_persistence_bound\` in \`scripts/audits/q6_track_b_anisotropic_prefix_transport.py\` records both lower bounds. The prefix audit uses the first active prefix of each sector as reference and records a per-prefix result. A \`CERTIFIED_NONISOTROPIC\` output is a finite numerical certificate for the supplied matrices, subject to the stated tolerance and gauge; missing/degenerate sector data remain OPEN.

## What is proved and what is not

- **PROVED (under the stated interpolation convention):** the edge line-integral formula and orientation reversal.
- **EXACT_CERTIFICATE / local proof:** the cubical-to-fan cochain identities and simplicial pullback, with the current executable matrix checks in the cited script and tests.
- **PROVED:** the rank criterion, Gram positivity equivalence, Hodge compression positivity, and anisotropy survival inequalities (Theorems 6–7).
- **CONDITIONAL:** the FEEC energy-excess identity, only under the commuting and mass-isometry hypotheses stated in Theorem 5.
- **OPEN:** archive-backed ranks of the corrected \(Y_A,Y_B\); all 305 prefix ranks; actual prefix mass/Hodge matrices; numerical anisotropy and A/B coupling on \(T_U\); PL manifold, collapse/SDR and \(H^0,H^1\) gates.
- **Not claimed:** continuum convergence, a physical law, a new symmetry representation, or a proof of Adiprasito's Theorem 9.2.

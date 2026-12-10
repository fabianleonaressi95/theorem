# Track B métro: anisotropic RGS triplets as transported cochain sectors

**Date:** 2026-12-10  
**Status:** exact relative triangulation, 305 star-union identities, and cubical-Q6-to-T_U cochain transfer CONSTRUCTED. The archive displacement-to-edge line-integral map is implemented. Archive-backed prefix rank replay, metric/Hodge values, and prefix PL manifold/SDR gates remain OPEN.

## 1. Correct object

The two RGS objects are **three-dimensional subspaces of degree-one cochains**, not spin triplets and not three selected vertices. The archive-backed frames are
\[
J_A,J_B\in\mathbb R^{188\times3},\qquad
J=[J_A\;J_B],\qquad
\operatorname{rank}J_A=\operatorname{rank}J_B=3,\quad
\operatorname{rank}J=6.
\]
The archive matrix \(Q_{\rm tangent}\in\mathbb R^{192\times188}\) maps coefficients to
\emph{64 vertex-major Cartesian displacement triples}, not to edge-indexed
cochains. Write
\[
u_A=(Q_{\rm tangent}J_A)\in(\mathbb R^3)^{64},\qquad
u_B=(Q_{\rm tangent}J_B)\in(\mathbb R^3)^{64}.
\]
Given the reconstructed point cloud \(X=(x_i)_{i=1}^{64}\) and a fixed
orientation of the Q6 graph edges \(e=(i,j)\), a concrete degree-one
cochain map is the line integral of the piecewise-linear nodal vector field:
\[
(\mathcal B_1u)_e=\int_{[x_i,x_j]}u\cdot dx
=\tfrac12(u_i+u_j)\cdot(x_j-x_i).
\]
Thus the edge cochain frames are
\[
Y_A=\mathcal B_1Q_{\rm tangent}J_A,\qquad
Y_B=\mathcal B_1Q_{\rm tangent}J_B.
\]
This explicit map is implemented by the nodal-vector-field-to-edge-cochain
routine; edge orientation and archived edge ordering are part of its input
contract. It is not the different edge-strain map
\((u_j-u_i)\cdot\widehat{x_j-x_i}\). No replacement of the archive-defined
coefficient spaces by arbitrary coordinate 3-planes is allowed.

The 304-vertex republic filtration and its 305 prefixes are geometric data. They do not redefine \(J_A,J_B\). The métro problem must transport/restrict these two fixed cochain sectors through the *same* relative triangulation and the same prefix filtration.

## 2. Metric whitening and the six-by-six Hodge block

At any level with positive-definite degree-one mass \(M_1\), set
\[
G_s=Y_s^TM_1Y_s,\qquad Z_s=Y_sG_s^{-1/2},\qquad
Z=[Z_A\;Z_B].
\]
Then \(Z_s^TM_1Z_s=I_3\). For the symmetric degree-one Hodge stiffness \(A_1\), define
\[
H_s=Z_s^TA_1Z_s,\qquad
D_s=H_s-\frac{\operatorname{tr}H_s}{3}I_3,\qquad
C_{AB}=Z_A^TA_1Z_B.
\]
The single object to track is
\[
\mathscr H_{AB}=
\begin{pmatrix}
H_A&C_{AB}\\ C_{AB}^T&H_B
\end{pmatrix}
=Z^TA_1Z.
\]
The sectors are anisotropic exactly when \(D_s\ne0\); their energy decoupling is equivalent to \(C_{AB}=0\). Metric orthogonality \(Y_A^TM_1Y_B=0\) is a different condition and does not imply Hodge-energy decoupling.

Basis changes \(Z_s\mapsto Z_sO_s\), \(O_s\in O(3)\), conjugate \(D_s\) and transform \(C_{AB}\mapsto O_A^TC_{AB}O_B\). Thus \(\operatorname{tr}(D_s^2)\), \(\det D_s\), and the singular values/Frobenius norm of \(C_{AB}\) are frame-independent diagnostics.

## 3. Archive-backed baseline (not a new computation)

The actual-archive replay dated 2026-12-04 records, at source level,
\[
\operatorname{spec}(J_A^TK_0J_A)=(0.5,0.6,0.7),\quad
\operatorname{spec}(J_B^TK_0J_B)=(0.8,0.9,1.0),
\]
with \(\operatorname{tr}(D_A^2)=\operatorname{tr}(D_B^2)=0.02\) and source cross-block norm \(5.70\,10^{-16}\). These are separate anisotropic \(K_0\)-invariant sectors.

The previously reported intrinsic-Q6 FEEC n=1..4 Hodge tables and edge-space
symmetry alignments are **SUPERSEDED_PENDING_CORRECT_EDGE_REPLAY**: they
treated the 192 rows of \(Q_{\rm tangent}\) as edge cochains, whereas those
rows are 64 vertex-major Cartesian displacement triples. The direct
\(Q_{\rm tangent}J_s\)-to-edge identification was invalid. The corrected
nodal line-integral map and its relative-métro prolongation are now used below.
No old FEEC coupling or anisotropy number is carried forward as a valid
post-correction result.

## 4. Prefixwise métro interface

Let \(T_U\) be the already constructed common relative triangulation, \(N_r\subset U\) the 305 nested métro neighborhoods, and
\[
\rho_{k,r}:C^k(T_U)\longrightarrow C^k(N_r)
\]
the simplicial cochain restriction. Once the neighborhoods and inclusions are actually constructed, \(\rho_{\bullet,r}\) is a cochain map:
\[
\rho_{k+1,r}d_U^k=d_{N_r}^k\rho_{k,r}.
\]
This identity is not inferred from a vertex-link screen.

The cubical cochain transfer is constructed as the composite
\[
C^\bullet(Q_6^{(2)})\xrightarrow{E_\bullet}
C^\bullet(\Gamma)\xrightarrow{r^*}C^\bullet(T_U),
\qquad I_\bullet=r^*E_\bullet.
\]
The map \(E_\bullet\) is the cubical-to-face-centre-fan Whitney
extension: it keeps cube-edge cochains, assigns the exact dyadic Whitney
integrals to centre-to-corner radial edges, averages corner values at each
square centre, and assigns one quarter of each square 2-cochain to each
oriented fan triangle. Its two cochain identities are checked with zero
defect. The simplicial map \(r:T_U\to\Gamma\) fixes the 304 republic
vertices and sends each midpoint of a cross-edge \(ab\), with
\(a\in\Gamma\), to \(a\). Every staircase simplex maps into
its parent republic triangle, so \(r\) is simplicial and \(r^*\)
is an exact cochain map.

Thus \(I_1\) is now an explicit cochain prolongation from the archived
192-edge Q6 order into the common relative triangulation. It is not asserted
to be a mass isometry. The prefix frames are
\[
Y_{s,r}=\rho_{1,r}I_1Y_s,\qquad s=A,B.
\]
For each prefix, compute
\[
G_{s,r}=Y_{s,r}^TM_{1,r}Y_{s,r}.
\]
The sector is active precisely when \(\operatorname{rank}Y_{s,r}=3\) and \(G_{s,r}\succ0\). On active prefixes define
\[
Z_{s,r}=Y_{s,r}G_{s,r}^{-1/2}
\]
and form \(H_{s,r},D_{s,r},C_{AB,r}\) by the formulas in §2 using the actual prefix Hodge matrix \(A_{1,r}\).

The executable transfer can now construct the transported frame from the corrected archive line-integral cochains. However, the current branch does not contain a hash-identified output artifact for the 305-prefix replay (ranks, singular values, and condition numbers). Therefore the numerical assertion that all 304 nonempty prefixes retain joint rank six is **OPEN**, not certified by the presence of the transfer code or by synthetic unit tests. The next required artifact is a deterministic archive-backed report recording source hashes, edge-order checks, all 305 ranks, singular values, and the first active prefix.

The prefix audit must report, without silently dropping a sector:
1. rank and smallest eigenvalue of each \(G_{s,r}\);
2. the two anisotropy invariants \(\operatorname{tr}(D_{s,r}^2)\) and \(\det D_{s,r}\);
3. the cross-energy block \(C_{AB,r}\), including its singular values;
4. the six-dimensional block \(\mathscr H_{AB,r}\);
5. the induced maps on \(H^0,H^1\), with kernels/cokernels or ranks explicitly certified.

If a frame loses rank, that prefix is recorded as **sector-degenerate**, not as a successful preservation result. The first prefix where both sectors are active is reported explicitly. A claimed simultaneous preservation theorem requires all the above objects to be defined on the claimed active range and the actual cochain maps to commute.

## 5. Exact FEEC transport identity on the joint six-space

For coarse/fine cochain complexes with commuting maps
\[
d_f^0I_0=I_1d_c^0,\qquad d_f^1I_1=I_2d_c^1,
\]
and mass isometries \(I_k^TM_{k,f}I_k=M_{k,c}\), put
\[
\delta_\bullet=M_{0,\bullet}^{-1}(d_\bullet^0)^TM_{1,\bullet},
\qquad R=\delta_fI_1-I_0\delta_c.
\]
The exact/coexact Hodge-energy theorem gives
\[
I_1^TA_{1,f}I_1-A_{1,c}=R^TM_{0,f}R\succeq0.
\]
Apply it to the *joint* whitened frame \(Z=[Z_A\;Z_B]\):
\[
\mathscr H_{AB,f}-\mathscr H_{AB,c}
=Z^TR^TM_{0,f}RZ
=
\begin{pmatrix}E_{AA}&E_{AB}\\E_{AB}^T&E_{BB}\end{pmatrix}
\succeq0.
\]
In particular, \(E_{AA},E_{BB}\succeq0\), but \(E_{AB}\) need not vanish. Therefore
\[
C_{AB,f}=C_{AB,c}+E_{AB};
\]
positivity of the total excess does not imply that the cross-sector block is zero or even has a fixed sign. For each sector,
\[
\|\operatorname{dev}(H_{s,c}+E_{ss})\|_F
\ge
\|\operatorname{dev}(H_{s,c})\|_F
-\|\operatorname{dev}(E_{ss})\|_F.
\]
This is the correct quantitative survival test for anisotropy. It is not legitimate to infer anisotropy preservation from positivity alone.

The identity above is conditional on the stated commuting and mass-isometry hypotheses. If the degree-zero mass is not isometric, the level-zero metric-defect and mixed terms in the general transport identity must be retained; the remainder-only formula cannot be used.

## 6. Insert the user's gradient–barycenter law at the geometric interface

For landmarks \(v_i\in\mathbb R^d\), positive base weights \(a_i\), and a local gradient \(g\), define the exponentially tilted weights and barycenter
\[
p_i(\lambda)=\frac{a_i e^{\lambda g\cdot v_i}}
{\sum_j a_j e^{\lambda g\cdot v_j}},\qquad
c(\lambda)=\sum_i p_i(\lambda)v_i.
\]
With
\[
\Sigma(\lambda)=\sum_i p_i(\lambda)
(v_i-c(\lambda))(v_i-c(\lambda))^T,
\]
direct differentiation gives the exact susceptibility law
\[
\boxed{\frac{dc}{d\lambda}=\Sigma(\lambda)g.}
\]
At \(\lambda=0\), this is the covariance of the un-tilted landmark distribution acting on the gradient. It is exact for the finite weighted landmark set; no small-gradient approximation is needed.

To couple this law to the two cochain sectors, the construction must supply an explicit geometry-to-cochain map \(\mathcal Y_s(c)\). Only then may one write
\[
\dot Y_s=D_c\mathcal Y_s(c)[\Sigma g],
\]
differentiate the metric whitening \(Z_s=Y_s(Y_s^TM_1Y_s)^{-1/2}\), and obtain
\[
\dot H_s=\dot Z_s^TA_1Z_s+Z_s^T\dot A_1Z_s+Z_s^TA_1\dot Z_s,
\]
\[
\dot C_{AB}=\dot Z_A^TA_1Z_B+
Z_A^T\dot A_1Z_B+Z_A^TA_1\dot Z_B.
\]
These are chain-rule identities, not computed values. The map \(\mathcal Y_s\), its derivative, and the dependence of \(A_1,M_1\) on the moved geometry are **OPEN** until specified by the actual relative triangulation and FEEC assembly. The covariance law must not be used as a substitute for the cochain-map identities.

## 7. Symmetry and what is not claimed

The previously reported edge-space symmetry and spectral-alignment conclusions
from the superseded direct \(Q_{\rm tangent}J_s\)-to-edge replay are withdrawn
pending a corrected replay. The archive-level \(K_0\) anisotropy statements in
§3 remain valid. No representation or symmetry claim is currently made for
the corrected \(B_1Q_{\rm tangent}J_s\) frames after transport to \(T_U\).
Any future symmetry statement must use the actual induced action on
\(T_U,N_r\), and the transported frames.

This document does **not** claim:
- that the cochain prolongation is a mass isometry;
- prefixwise Hodge anisotropy or A/B energy-coupling persistence;
- that every \(N_r\) is a PL 6-manifold or strongly deformation retracts to \(\Gamma[W_r]\);
- the boundary-trace, terminal-link, or actual \(H^0,H^1\) inclusion conditions;
- a continuum limit, a new representation, or a proof of Adiprasito's Theorem 9.2.

The geometric/cochain transfer and the combinatorial 305-stage edge filtration are constructed. The archive-backed prefix rank replay is still OPEN, as are actual prefix Hodge/mass assembly and the PL manifold, collapse, boundary, terminal-link, and homology gates. Link screens remain subordinate diagnostics.


## 8. Theorem card

The formal statements and proofs governing this interface are collected in
[Q6 Track B — theorems on anisotropic triplet transport](../theorems/Q6_TRACK_B_ANISOTROPIC_TRIPLETS_TRANSPORT_2026-12-10.md).
The card separates the exact line-integral and cochain-transfer constructions,
the rank/Gram criteria, the conditional FEEC energy-excess identity, and the
still-open archive-backed prefix/Hodge and PL obligations.

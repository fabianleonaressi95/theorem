# Track B métro: anisotropic RGS triplets as transported cochain sectors

**Date:** 2026-12-10  
**Status:** exact algebraic interface; geometric realization and prefixwise numerical audit OPEN.

## 1. Correct object

The two RGS objects are **three-dimensional subspaces of degree-one cochains**, not spin triplets and not three selected vertices. The archive-backed frames are
\[
J_A,J_B\in\mathbb R^{188\times3},\qquad
J=[J_A\;J_B],\qquad
\operatorname{rank}J_A=\operatorname{rank}J_B=3,\quad
\operatorname{rank}J=6.
\]
The tangent-to-Q6-edge map is \(Q_{\rm tangent}\in\mathbb R^{192\times188}\), and the actual edge-cochain frames are
\[
Y_A=Q_{\rm tangent}J_A,\qquad Y_B=Q_{\rm tangent}J_B.
\]
No replacement of these archive-defined spaces by arbitrary coordinate 3-planes is allowed.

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

At intrinsic Q6 FEEC refinement \(n=1\), the same report gives
\[
\|G_{AB}\|_F=0.0560069,\quad
\|G_A^{-1/2}G_{AB}G_B^{-1/2}\|_F=0.0338662,
\]
and the whitened Hodge cross-energy norm \(0.5412309\) (relative coupling \(0.04017\)). The total relative anisotropies are \(0.0726033\) for A and \(0.0436431\) for B. Hence source-level decoupling does not survive as exact FEEC Hodge decoupling. These are finite-level replay values from the hash-identified archives, not continuum claims.

## 4. Prefixwise métro interface

Let \(T_U\) be the one relative triangulation still to be constructed, \(N_r\subset U\) the 305 nested métro neighborhoods, and
\[
\rho_{k,r}:C^k(T_U)\longrightarrow C^k(N_r)
\]
the simplicial cochain restriction. Once the neighborhoods and inclusions are actually constructed, \(\rho_{\bullet,r}\) is a cochain map:
\[
\rho_{k+1,r}d_U^k=d_{N_r}^k\rho_{k,r}.
\]
This identity is not inferred from a vertex-link screen.

Let \(\mathcal I_{1}\) denote the already specified coarse-to-\(U\) FEEC/cochain transfer, if it is realized on \(T_U\). The prefix frames are
\[
Y_{s,r}=\rho_{1,r}\mathcal I_1Y_s,\qquad s=A,B.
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

The existing archive audit finds that the full FEEC operator is equivariant under the tested actions, while the archived A/B sectors are not invariant under the tested full \(B_6\) generators; the geometry-compatible \(O_h\) subgroup test also found only the identity stabilizing A, B, or their joint six-space. Do not interpret compressed AB/BA blocks as a representation. Any symmetry statement for the métro must use the actual induced action on \(T_U,N_r\), and the transported frames.

This document does **not** claim:
- construction of \(T_U\) or the 305 literal vertex-star identities;
- realization of the prefix restrictions \(\rho_{k,r}\);
- prefixwise rank, anisotropy, coupling, or \(H^1\) certificates;
- PL ball/sphere recognition from link connectivity;
- a continuum limit, a new representation, or a proof of Adiprasito's Theorem 9.2.

The immediate mathematical target is now precise: construct the common relative métro and its cochain restriction/transfer maps, then run the prefixwise six-by-six anisotropic block audit. Link screens remain subordinate geometric diagnostics.

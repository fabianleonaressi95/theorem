# RGS–Q6 anisotropic coefficient theorems

**Date:** 2026-12-10  
**Status:** exact finite-dimensional lemmas + exact finite stabilizer certificate for the stored archive arrays; corrected FEEC spectral coefficients remain OPEN.  
**Primary source:** `research/RGS_Q6_OH16_STABILIZER_CLASSIFICATION_2026-12-10.md`, `reports/RGS_Q6_OH16_STABILIZER_CLASSIFICATION_2026-12-10.json`, and the reproducible classifier in `scripts/audits/rgs_q6_oh16_stabilizer_classification.py`.  
**Archive scope:** the two supplied, SHA-256-identified RGS/A13 bundles. Their byte identity is recorded; historical producer provenance is not independently certified.

This card separates general algebraic lemmas from archive-specific statements. The stabilizer classification is exact over the dyadic rationals represented by the stored binary64 arrays; this does not certify their unknown symbolic provenance.

## Definitions

Let (K_0inmathbb R^{188	imes188}) be the archived symmetric source form and (J_A,J_Binmathbb R^{188	imes3}) the two archived coefficient frames. Write
[
K_A=J_A^T K_0J_A,qquad K_B=J_B^TK_0J_B,qquad J=[J_Amid J_B].
]
For a symmetric (3	imes3) form (K), define its scalar and deviatoric parts by
[
ar k=	frac13operatorname{tr}K,qquad D(K)=K-ar kI_3.
]
For a full-rank (Xinmathbb R^{m	imes d}), an SPD metric (M), and a linear map (T), define the (M)-orthogonal compression
[
R_X(T)=(X^TMX)^{-1}X^TMTX
]
and the residual (E_X(T)=TX-XR_X(T)). The relative leakage is
[
ell_M(T;X)=
rac{|E_X(T)|_{M,F}}{|TX|_{M,F}},qquad
|Z|_{M,F}^2=operatorname{tr}(Z^TMZ),
]
when the denominator is nonzero.

## Theorem 1 — Exact anisotropy invariant of a three-mode spectrum

Let (K) be a real symmetric (3	imes3) matrix with eigenvalues
[
(mu-a,mu,mu+a),qquad a
e0.
]
Then
[
operatorname{tr}(D(K))=0,qquad
operatorname{tr}(D(K)^2)=2a^2,qquad
det D(K)=0.
]
In particular, (K) is anisotropic, and its anisotropy has one null deviatoric principal direction.

**Proof.** By the spectral theorem, (D(K)) has eigenvalues ((-a,0,a)). The three identities follow by taking their sum, sum of squares, and product. (square)

### Corollary 1.1 — Equal source anisotropy invariants

If the archived compressed forms have the reported spectra
[
operatorname{spec}(K_A)=(1/2,3/5,7/10),qquad
operatorname{spec}(K_B)=(4/5,9/10,1),
]
then both have (a=1/10), hence
[
operatorname{tr}(D(K_A)^2)=
operatorname{tr}(D(K_B)^2)=1/50,qquad
det D(K_A)=det D(K_B)=0.
]
Their scalar parts differ: (ar k_A=3/5) and (ar k_B=9/10). The spectral gap between the two intervals is
[
minoperatorname{spec}(K_B)-maxoperatorname{spec}(K_A)=1/10.
]
Thus the two triplets have the same absolute traceless quadratic invariant but distinct spectral centres and disjoint spectral intervals.

**Status boundary.** The corollary is an exact algebraic consequence of the displayed rational spectra. The present archive replay reports those eigenvalues in floating-point arithmetic; until the archived matrices are checked by exact characteristic-polynomial or rational congruence certificates, the archive-specific spectral identification remains **NUMERICALLY VERIFIED**, not **EXACT_CERTIFICATE**. The implication from the spectra to the invariants is **PROVED**.

## Theorem 2 — Orthogonal source splitting criterion

Let (K_0) be symmetric and let (J_A,J_B) have full column rank. If
[
K_0J_A=J_AK_A,quad K_0J_B=J_BK_B,quad
J_A^TK_0J_B=0,
]
then (U_A=operatorname{im}J_A) and (U_B=operatorname{im}J_B) are (K_0)-invariant and are uncoupled by the (K_0)-bilinear form. If, in addition, (J_A^TJ_B=0), their Euclidean direct sum is orthogonal.

**Proof.** The first two identities put (K_0U_ssubseteq U_s). The third identity is exactly the vanishing of the cross-pairing on the chosen frames. The last identity is the Euclidean orthogonality condition. (square)

**Archive result.** The replay reports ranks (3,3,6), (|J_A^TJ_B|_F=1.3170\times10^{-16}), (|J_A^TK_0J_B|_F=5.7013\times10^{-16}), and invariance residuals (6.8931\times10^{-15}) and (8.0176\times10^{-15}). These are finite numerical residuals, not exact zero identities. The structural criterion is **PROVED**; its satisfaction by the supplied archive is **NUMERICALLY VERIFIED**.

## Theorem 3 — Leakage vanishes exactly on invariant subspaces

Let (Msucc0), let (X) have full column rank, and suppose (TX
e0). Then
[
ell_M(T;X)=0
quadLongleftrightarrowquad
T(operatorname{im}X)subseteqoperatorname{im}X.
]
Moreover (R_X(T)) is the coefficient matrix of the (M)-orthogonal projection of (TX) onto (operatorname{im}X), and
[
X^TME_X(T)=0.
]

**Proof.** The normal equations for the (M)-orthogonal projection are
(X^TM(TX-XR)=0), whose unique solution is the displayed (R_X(T)), since (X^TMXsucc0). Thus (E_X(T)) is orthogonal to (operatorname{im}X). Its (M)-Frobenius norm vanishes exactly when every column of (TX) belongs to (operatorname{im}X), which is the invariance condition. (square)

This theorem supplies the exact meaning of every leakage coefficient below; a nonzero compressed off-diagonal block alone is **not** evidence of an invariant two-sector representation. Invariance requires zero leakage of the entire tested subspace.

## Theorem 4 — Exact stabilizer classification of the RGS–Q6 triplet spaces

Let \(X\in\mathbb R^{64\times3}\) be the archived 64-site seed. Let \(O_h(X)\) be the 48 signed coordinate permutations inducing permutations of these sites, and define the adjacency-preserving subgroup
\[
G=\{S\in O_h(X):P_SA_{Q6}P_S^T=A_{Q6}\}.
\]
Exact enumeration gives \(|G|=16\), with \(G\cong D_8\times C_2\), where \(D_8\) has order 8. Explicit generators are
\[
r=\begin{pmatrix}-1&0&0\\0&0&1\\0&-1&0\end{pmatrix},\quad
s=\operatorname{diag}(-1,-1,1),\quad z=-I_3,
\]
satisfying \(r^4=s^2=z^2=I\), \(srs=r^{-1}\), and \(z\) central and independent of \(\langle r,s\rangle\). The subgroup has index 3 and is not normal in the full 48-element point group.

Let \(Q_t\in\mathbb R^{192\times188}\) be the archived tangent frame and \(J_A,J_B\in\mathbb R^{188\times3}\). Define nodal displacement frames
\[
Z_A=Q_tJ_A,\quad Z_B=Q_tJ_B,\quad Z_{AB}=[Z_A\mid Z_B].
\]
The spatial action on nodal vector fields is \((D_gu)_{p_g(i)}=S_gu_i\). Define the corrected nodal-to-edge map on each archived oriented edge \(e=(i,j)\) by
\[
(B_1u)_e=\frac12(u_i+u_j)\cdot(X_j-X_i),
\]
and put \(Y_A=B_1Z_A,\;Y_B=B_1Z_B,\;Y_{AB}=[Y_A\mid Y_B]\). Let \(T_g\) be the signed edge-permutation induced by \(g\).

**Exact conclusion for the two hash-identified archive bundles:**
\[
\begin{aligned}
\operatorname{Stab}_G(\operatorname{im}Z_A)
&=\operatorname{Stab}_G(\operatorname{im}Z_B)
=\operatorname{Stab}_G(\operatorname{im}Z_{AB})\\
&=\operatorname{Stab}_G(\operatorname{im}Y_A)
=\operatorname{Stab}_G(\operatorname{im}Y_B)
=\operatorname{Stab}_G(\operatorname{im}Y_{AB})
=\{I\}.
\end{aligned}
\]
The exact ranks are \(3,3,6\) for both the nodal and corrected edge frames. The script constructs exact signed-permutation representations, verifies \(B_1D_g=T_gB_1\) for all 16 elements, and uses exact rational row reduction of the stored binary64 data. For each of the 15 nonidentity elements and each tested space, it records a nonzero rational entry of \(D_gF-FR_g\) or \(T_gF-FR_g\), respectively. The reproducible script emits all exact rational witnesses; the committed JSON summary records the pivot minors and witness counts.

**Proof.** The 48 signed coordinate permutations are enumerated and filtered by exact preservation of the archived Q6 adjacency. The resulting 16 maps are closed and satisfy the displayed \(D_8\times C_2\) presentation. Their vertex and edge lifts satisfy the group multiplication law, and the exact integer form of \(B_1\) intertwines the two actions. Each of the six frames has the stated exact rank. For each nonidentity group element, the unique coefficient action determined by an invertible pivot-row minor leaves a nonzero exact rational residual entry. Thus no nonidentity element stabilizes any of the six spaces; the identity stabilizes all of them. \(\square\)

**Status boundary.** This is an **EXACT_CERTIFICATE_FOR_STORED_IEEE754_ARCHIVE_ARRAYS**: every stored float64 entry is interpreted as its exact dyadic rational. It does not certify an unrecorded symbolic construction or historical producer provenance. It classifies only these six archive-defined spaces, not every invariant subspace of the 188-dimensional ambient representation.

## Theorem 5 — Generalized FEEC Hodge operator after the corrected edge map

For a sector \(s\in\{A,B\}\), use the corrected coarse edge frame
\[
Y_s=B_1Q_tJ_s,
\]
not \(Q_tJ_s\) interpreted directly as edge cochains. Given an SPD FEEC edge mass \(M_1\) and assembled Hodge stiffness \(A_1\), define
\[
G_s=Y_s^TM_1Y_s,\qquad K_s^{\rm FEEC}=Y_s^TA_1Y_s,\qquad
T_s=G_s^{-1}K_s^{\rm FEEC}.
\]
The symmetric mass-whitened representative
\[
H_s=G_s^{-1/2}K_s^{\rm FEEC}G_s^{-1/2}
\]
is similar to \(T_s\), since
\[
G_s^{1/2}T_sG_s^{-1/2}=H_s.
\]
Thus the generalized eigenvalues are invariant under a change of basis within the sector.

**Archive status.** The previously quoted \(n=1\) FEEC spectra, mass overlaps and Hodge couplings in the 2026-12-04 report were computed using the invalid direct identification of \(Q_tJ_s\) with edge cochains. They are **SUPERSEDED / INVALID** and are not reproduced here. The corrected FEEC mass/Hodge coefficient tables must be regenerated from \(Y_s=B_1Q_tJ_s\); the exact stabilizer theorem above does not by itself certify those spectral coefficients.

## Finite-refinement status — previous leakage comparison superseded

The earlier report's identical \(O_h^{16}\) leakage extrema and cross-block maxima at \(n=1,2,3,4\) used the invalid direct edge identification and are **SUPERSEDED / INVALID**. They are not a refinement-persistence theorem.

The exact classification in Theorem 4 applies to the corrected coarse edge frame \(Y_s=B_1Q_tJ_s\). It does not assert persistence of the same stabilizer or of any Hodge anisotropy under FEEC refinement. A new refinement claim requires the corrected inclusion \(I_{1,n}B_1Q_tJ_s\), freshly assembled \(M_{1,n},A_{1,n}\), and a separate exact or certified numerical analysis.

## Remaining proof obligations

1. Recover or derive the symbolic/rational construction of \(K_0,J_A,J_B,Q_t,X\); the present exact certificate is relative to the stored IEEE-754 values and does not establish their intended symbolic provenance.
2. Replace the numerical source-level \(K_0\)-invariance and cross-coupling residuals by exact identities, and certify the characteristic polynomials of \(K_A,K_B\).
3. Reassemble the FEEC mass and Hodge matrices using the corrected edge frame \(B_1Q_tJ_s\); regenerate all generalized spectra and A/B energy couplings.
4. Establish any refinement-persistence claim using \(I_{1,n}B_1Q_tJ_s\) and freshly assembled \(M_{1,n},A_{1,n}\). The former \(n=1,\ldots,4\) leakage equality is invalidated and must not be reused.
5. Keep the scope of Theorem 4 fixed: it classifies the six archive-defined spaces under the induced 16-element subgroup, not all invariant subspaces in the 188D ambient representation and not the full \(O_h\)-action.

No superseded FEEC coefficient is to be cited, and no numerical coefficient is to be promoted to an exact symbolic constant without a separate certificate.

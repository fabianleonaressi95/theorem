# RGS–Q6 anisotropic coefficient theorems

**Date:** 2026-12-10  
**Status:** mixed: exact finite-dimensional lemmas + archive-backed numerical certificates.  
**Primary source:** `reports/RGS_Q6_ANISOTROPIC_TRIPLETS_ACTUAL_ARCHIVE_AUDIT_2026-12-04.json` and its companion research note.  
**Archive scope:** the two supplied, SHA-256-identified RGS/A13 bundles. Their byte identity is recorded; historical producer provenance is not independently certified.

This card promotes the source coefficients, anisotropy invariants, symmetry-leakage coefficients, and transported FEEC coefficients to separate mathematical statements. It deliberately does **not** turn floating-point observations into exact rational theorems.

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

## Theorem 4 — Finite (O_h^{16}) stabilizer result for the archived triplets

Let (mathcal G) be the 16-element subgroup induced on the Q6 edge complex by the archive-derived signed coordinate permutations that preserve the Q6 adjacency matrix. For (ginmathcal G), let (T_g) be its induced edge action and let (M_1) be the assembled FEEC edge metric. Apply Theorem 3 to (X_A=QJ_A), (X_B=QJ_B), and (X_{AB}=[X_Amid X_B]).

The archive audit reports, at each refinement (n=1,2,3,4), exactly one zero-leakage element for each of the three spaces: the identity. The reported maximum leakages are
[
egin{aligned}
max_{ginmathcal G}ell_{M_1}(T_g;X_A)&=0.9958318628938043,\
max_{ginmathcal G}ell_{M_1}(T_g;X_B)&=0.9962703988785425,\
max_{ginmathcal G}ell_{M_1}(T_g;X_{AB})&=0.9865580842067989.
end{aligned}
]
The reported maxima of the AB and BA off-diagonal blocks of the joint compression matrix \(R_{X_{AB}}(T_g)\) are
[
max_g|R_{AB}(T_g)|_F=0.310967812647631,qquad
max_g|R_{BA}(T_g)|_F=0.31162599645303163.
]

**Status.** The general equivalence in Theorem 3 is **PROVED**. The subgroup construction, its order/closure, and the quoted leakage and block coefficients are presently an **ARCHIVE-BACKED FINITE NUMERICAL CERTIFICATE** (reported identically through (n=1,ldots,4)); they are not yet a rational exact certificate. Therefore the precise repository claim is: *the supplied archive audit finds the identity as the only stabilizer element of each tested triplet space under this induced (O_h^{16}) action*. It is not a claim that no other invariant subspace exists in the ambient 188-dimensional representation.

## Theorem 5 — Transported FEEC coefficients are distinct from source coefficients

For a transported sector (Y_s=QJ_s), an SPD FEEC mass (M_1), and the assembled Hodge stiffness (A_1), define
[
G_s=Y_s^TM_1Y_s,qquad K_s^{m FEEC}=Y_s^TA_1Y_s.
]
The generalized Hodge operator on the archived coefficient space is
[
T_s=G_s^{-1}K_s^{m FEEC}.
]
Its generalized eigenvalues are invariant under a change of basis within the sector. If one instead uses the symmetric mass-whitened representative
(G_s^{-1/2}K_s^{m FEEC}G_s^{-1/2}), its eigenvalues agree with those of (T_s).

**Proof.** The whitened matrix is similar to (G_s^{-1}K_s^{m FEEC}):
[
G_s^{1/2}T_sG_s^{-1/2}
=G_s^{-1/2}K_s^{m FEEC}G_s^{-1/2}.
]
Similarity preserves the spectrum. (square)

**Archive-backed (n=1) coefficients.** The report gives the following mass-whitened total-Hodge spectra:
[
egin{aligned}
A &: (4.9362483641, 5.2932052280, 5.8844143849),\
B &: (5.2979395067, 5.6279988656, 5.8969465455).
end{aligned}
]
It also reports
[
|G_{AB}^{m whitened}|_F=0.03386615094,qquad
|H_{AB}^{m whitened}|_F=0.54123091887,
]
with relative Hodge coupling (0.04017089307). These are **NUMERICALLY VERIFIED at finite level (n=1)**. They must not be conflated with the source (K_0) spectra in Corollary 1.1; the source sectors' near-orthogonality does not imply FEEC metric orthogonality or Hodge decoupling.

## Finite-refinement numerical observation — Stability of the reported leakage coefficients

For the specific signed-cube lift and integrated Nédélec prolongation used in the audit, the report records the same (O_h^{16}) leakage extrema and cross-block maxima at refinements (n=1,2,3,4), while the induced edge action preserves the assembled (M_1) matrix with reported relative defect zero.

This is a finite-family observation for four refinements. It is **not** a theorem of convergence as (n\to\infty), and the equality of the displayed decimal coefficients is not yet promoted to exact equality absent an exact intertwining proof for the complete construction.

## Proof obligations for exact coefficient status

1. Reconstruct the archive arrays as exact rationals (or certified algebraic numbers) and prove the characteristic polynomials of (K_A,K_B).
2. Replace floating residual tests for source invariance and cross-coupling by exact matrix identities.
3. Prove the 16-element subgroup and its edge lifts as exact signed permutation matrices.
4. Evaluate the leakage zero/nonzero tests and the cross-block maxima with exact arithmetic or certified interval bounds separated strictly from zero.
5. Prove the refinement intertwining that explains equality of the leakage coefficients for (n=1,2,3,4).

Until these obligations are met, retain the status split above. No coefficient is to be rounded into a claimed exact constant, and no FEEC coefficient is to be substituted for a source coefficient.

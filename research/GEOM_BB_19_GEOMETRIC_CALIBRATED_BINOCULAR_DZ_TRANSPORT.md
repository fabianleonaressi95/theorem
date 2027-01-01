# GEOM-BB-19 — Geometric construction of calibrated binocular Double-Zernike transport

**Parent:** PR #2020, stacked on the Dossier 23 work.  
**Purpose:** specify how the cross-eye modal map is to be obtained from binocular geometry, optical ray transfer, and weighted projection.  
**Status:** exact projection formula and covariance theorem; physical ray-transfer operator and calibration data remain OPEN.

## 1. Geometry comes before modal comparison

Let the left/right eye reference points (preferably nodal points for the chosen optical model) be
\[
N_L,N_R\in\mathbb R^3,\qquad b=N_R-N_L.
\]
For a candidate common scene point \(X\), the two visual directions are
\[
d_e(X)=\frac{X-N_e}{\|X-N_e\|},\qquad e\in\{L,R\}.
\]
They are generally different because \(b\ne0\). Eye-frame coordinates are
\[
d_e^{\rm eye}=R_e^T d_e(X),\qquad Q=R_L^TR_R.
\]
The two field-chart coordinates are obtained independently:
\[
h_e(X)=\chi_e(d_e^{\rm eye}(X)).
\]
Thus a binocular field match is a pair \((h_L(X),h_R(X))\) indexed by the same scene point, not an identification \(h_L=h_R\).

For each eye, pupil coordinates \(u_e=(\rho_e\cos\theta_e,\rho_e\sin\theta_e)\) are defined in that eye's calibrated pupil chart. The optical model (nodal points, pupil plane, refractive surfaces, wavelength, and eye pose) defines a ray-tracing / wavefront-transfer operator. Denote the induced cross-eye map on wavefront functions by
\[
\mathcal R_{LR}^{X,\mathcal C}:
W_R(u_R,h_R(X))\longmapsto
W_{R\to L}(u_L,h_L(X)).
\]
This notation is a **definition of the required calibrated operator**, not a claim that it is already known. It must be computed from the optical prescription or measured calibration. It can be partial when the two pupils have different apertures or vignetting.

## 2. Modal synthesis and sampling matrices

Choose finite Double-Zernike index sets \(I_L,I_R\). For each eye let
\[
\Phi_e\in\mathbb R^{m_e\times d_e}
\]
be the synthesis matrix: row \(k\) evaluates all retained pupil × field basis functions at a calibrated sample \((u_{e,k},h_{e,k})\). The coefficient vectors \(a_e\in\mathbb R^{d_e}\) give sampled wavefront values \(\Phi_e a_e\).

Let
\[
R_{LR}\in\mathbb R^{m_L\times m_R}
\]
be the sampled ray-transfer operator obtained by applying \(\mathcal R_{LR}^{X,\mathcal C}\) to the right-eye sample representation and evaluating the result on the left-eye matched sample set. It contains the geometry, baseline, field correspondence, ray mapping, and optical calibration. It is not inferred from the Fano plane.

Let \(W_L\succ0\) be the left sample quadrature/measurement weight matrix. Define
\[
G_L=\Phi_L^T W_L\Phi_L.
\]
If \(\Phi_L\) has full column rank, \(G_L\succ0\). The least-squares modal transport is the unique minimizer
\[
T_{DZ}=\arg\min_T
\|\Phi_L T-R_{LR}\Phi_R\|_{W_L,F}^2,
\]
where \(\|Y\|_{W,F}^2=\operatorname{tr}(Y^TW_LY)\). Its normal equations and closed form are
\[
G_LT_{DZ}=\Phi_L^TW_LR_{LR}\Phi_R,
\qquad
\boxed{T_{DZ}=G_L^{-1}\Phi_L^TW_LR_{LR}\Phi_R.}
\]
For rank-deficient \(\Phi_L\), use a stated Moore–Penrose solution and report the nullspace; do not silently invert a singular Gram matrix. Any regularization parameter is part of the calibration and changes the exact covariance conditions.

## 3. Truncation leakage is a separate observable

The left weighted projection onto the retained modal sample space is
\[
\Pi_L=\Phi_LG_L^{-1}\Phi_L^TW_L.
\]
The sampled transfer decomposes exactly as
\[
R_{LR}\Phi_R=\Phi_LT_{DZ}+\mathcal L_{LR},
\qquad
\mathcal L_{LR}=(I-\Pi_L)R_{LR}\Phi_R.
\]
The leakage matrix \(\mathcal L_{LR}\) is orthogonal to the retained left modal space in the \(W_L\) inner product:
\[
\Phi_L^TW_L\mathcal L_{LR}=0.
\]
It must be reported alongside \(T_{DZ}\), for example through its weighted Frobenius norm and singular values. A small coefficient residual alone is not sufficient if the sampling mask has poor coverage or the quadrature is ill-conditioned.

If only part of one pupil is visible, the valid sample mask and its weights must be explicit. The common scene-point set must also be explicit; unmatched field samples cannot be treated as zero-valued observations.

## 4. Equivariance theorem for the projected transport

Suppose a change of local eye frames induces:
- sample-coordinate actions \(S_L,S_R\);
- modal coefficient actions \(U_L,U_R\);
- transformed synthesis matrices \(\Phi'_e=S_e\Phi_eU_e^{-1}\);
- transformed transfer \(R'_{LR}=S_LR_{LR}S_R^{-1}\);
- transformed weights \(W'_L=S_L^{-T}W_LS_L^{-1}\).

Assume \(U_L,U_R\) are invertible and the transformed sample set/mask represents the same physical data. Then
\[
G'_L=U_L^{-T}G_LU_L^{-1}
\]
and substitution into the normal-equation solution gives
\[
\boxed{T'_{DZ}=U_LT_{DZ}U_R^{-1}.}
\]
This proves the covariance law from GEOM-BB-18 **provided the sample maps, transfer operator, and weights really transform as assumed**. It does not prove that a biological eye or a particular finite Zernike truncation realizes those hypotheses.

The leakage transforms as
\[
\mathcal L'_{LR}=S_L\mathcal L_{LR}U_R^{-1},
\]
so the retained-space projection and its discarded component are both transported, rather than silently discarded.

## 5. Relation to Vieth–Müller, Panum and Pascal

The common point \(X\) generates the two distinct eye directions. In the ideal symmetric model, the Vieth–Müller construction supplies a zero-disparity/isovergence reference locus; anatomical nodal-point and rotation-centre distinctions alter the horopter. Panum tolerance is then applied to residual binocular disparity, preferably with a disparity-gradient criterion for extended objects. These constraints can select or weight candidate correspondences \(X\), but they do not replace the ray-transfer operator.

Pascal's theorem is a projective incidence consistency check on six image points on a conic. It can audit a projective correspondence construction, but does not determine the pupil ray map, the wavefront phase transfer, or the least-squares modal projection. These are separate layers.

## 6. Required calibration record

A numerical \(T_{DZ}\) is not publishable without recording at least:
1. nodal points, rotation centres, baseline and eye poses;
2. pupil centres, radii, pupil planes, masks and vignetting;
3. field chart \(\chi_e\), common scene points, and left/right correspondence rule;
4. refractive surfaces / ray-tracing prescription and wavelength;
5. Double-Zernike index sets and normalization convention for each eye;
6. sample quadrature matrices \(W_e\), conditioning of \(G_L\), and rank;
7. \(T_{DZ}\), residual, leakage \(\mathcal L_{LR}\), and uncertainty / repeatability.

No calibration values are assumed in this dossier.

## 7. Epistemic ledger

| Claim | Status |
|---|---|
| Common scene point induces distinct left/right field directions | PROVED geometrically for nonzero baseline |
| Weighted least-squares formula for \(T_{DZ}\) | PROVED |
| Exact retained-space plus leakage decomposition | PROVED |
| Covariance of projected transport | PROVED under stated sample/modal transformation hypotheses |
| Physical ray-transfer operator \(R_{LR}\) | OPEN pending optical prescription/calibration |
| Actual binocular Double-Zernike coefficient tensors | OPEN |
| Numerical \(T_{DZ}\), leakage and uncertainty | OPEN |
| Fano-equivariance of calibrated ocular data | OPEN |
| Compatibility with the 24 Pauli fibres | OPEN pending induced operator |

## 8. Reproduction

~~~bash
python scripts/audit_q6_binocular_dz_projection.py
python scripts/audit_q6_double_zernike_equivariance.py
~~~

No merge is requested.

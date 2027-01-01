# GEOM-BB-18 — Double-Zernike binocular transport and Fano equivariance

**Parent:** PR #2020 (stacked on PR #2019).  
**Purpose:** make the optical interface mathematically well-typed before any numerical calibration is inserted.  
**Status:** exact algebraic covariance criterion and exact low-order rotation audit; calibrated optical transport and measured Fano equivariance remain OPEN.

## 1. One Double-Zernike expansion per optical channel

A Double-Zernike expansion describes the dependence of one optical wave-aberration function on **pupil coordinates and field coordinates**. It does not mean “one Zernike expansion for each eye”, and it is not itself a left-eye/right-eye tensor product.

For each eye/channel \(e\in\{L,R\}\), use its own function
\[
W_e(\rho_e,\theta_e;h_{x,e},h_{y,e})
=\sum_{\alpha\in\mathcal I_p}
 \sum_{\beta\in\mathcal I_f}
 C^e_{\alpha\beta}\,
 Z_{\alpha}(\rho_e,\theta_e)\,
 Z_{\beta}(h_{x,e},h_{y,e}).
\]
Here \(\alpha=(n,m)\) and \(\beta=(N,M)\) obey the usual Zernike parity/range conditions. The first pair indexes the pupil disk; the second indexes the normalized field disk. Each eye has its own coefficient tensor \(C^L,C^R\), its own pupil/field coordinate charts, and potentially different truncation orders. Flattening \(C^e\) gives a coefficient vector \(a_e\in V_e\).

This is the correct meaning of “double” in Double Zernike: four scalar coordinates for one optical channel, not the two eyes.

## 2. What a local three-dimensional frame change does to Zernike modes

The Fano cocycle supplies local proper rotations \(A_e\in S_4\hookrightarrow SO(3)\). A three-dimensional rotation does **not** automatically act as a planar rotation on a fixed pupil disk. There are two distinct cases:

1. If the eye frame, optical axis, pupil chart and field chart are transported together, the induced coordinate change is obtained by pulling back the calibrated optical chart.
2. If the optical axis or chart is held fixed while the 3D frame changes, the induced pupil/field map must be computed by projection and may mix radial and angular orders. A finite Zernike truncation need not be invariant; the discarded-mode leakage must be recorded.

Write the induced coefficient actions, obtained from those chart maps and the chosen projection/inner products, as
\[
U_e(A_e):V_e\to V_e.
\]
For the special subgroup preserving a disk axis, angular blocks have the familiar real two-dimensional form
\[
D_m(\phi)=
\begin{pmatrix}
\cos(m\phi)&\sin(m\phi)\\
-\sin(m\phi)&\cos(m\phi)
\end{pmatrix},
\qquad
D_m(\phi_1)D_m(\phi_2)=D_m(\phi_1+\phi_2).
\]
For a Double-Zernike mode, pupil and field actions combine as a tensor-product action on the two index factors. This formula is a checkable special case, **not** a substitute for deriving \(U_e(A_e)\) for all 24 local S4 frames from the actual optical calibration.

## 3. Calibrated cross-eye transport

The right-eye coefficient vector cannot be subtracted from the left-eye vector until both are expressed in a common modal space. Introduce a calibrated linear transport
\[
T_{DZ}(Q,b,\mathcal C):V_R\longrightarrow V_L,
\]
where \(Q=R_L^{-1}R_R\) is the relative eye-frame orientation, \(b\) is the baseline, and \(\mathcal C\) denotes the optical calibration (pupil geometry, field mapping, wavelength, refractive model, and chosen modal inner products).

The transport is to be derived from ray tracing / wavefront transfer and projection into the two Double-Zernike bases. It is not to be guessed from Fano incidence, and it is not assumed orthogonal. Under local frame changes its required covariance law is
\[
\boxed{T'_{DZ}=U_L(A_L)\,T_{DZ}\,U_R(A_R)^{-1}.}
\]
If the two truncated modal spaces have unequal dimensions, \(T_{DZ}\) is rectangular; the same equation still makes sense with the corresponding domain and codomain actions. Calibration residuals and out-of-truncation leakage must be carried as explicit error terms.

## 4. Residuals on the 64 binocular Q6 states

For \(q=(l,r)\in\mathbb F_2^3_L\oplus\mathbb F_2^3_R\), let \(a_L(l)\in V_L\) and \(a_R(r)\in V_R\) be state-indexed coefficient vectors (or calibrated predictions assigned to those states). Define
\[
e_q=a_L(l)-T_{DZ}(Q_q,b_q,\mathcal C)a_R(r)\in V_L.
\]
Stack the transposed residuals as rows of \(E\in\mathbb R^{64\times d_L}\). The natural positive semidefinite state kernel is
\[
\boxed{K_{DZ}=E\,G_L\,E^T\succeq0,}
\]
where \(G_L\) is the positive-definite coefficient-space Gram/metric matrix. If the left basis is orthonormal under the chosen pupil-field measure, \(G_L=I\) and this reduces to \(EE^T\). Keeping \(G_L\) explicit prevents a non-orthonormal or differently normalized truncation from being silently treated as Euclidean.

Let \(g=(g_L,g_R)\) act on Q6 states by the induced permutation matrix \(P_g\). The exact intertwining condition is
\[
e_{gq}=U_L(A_L)e_q,
\qquad
U_L(A_L)^T G_L U_L(A_L)=G_L.
\]
In matrix form, \(E'=P_g E U_L(A_L)^T\), and hence
\[
\boxed{K'_{DZ}=P_g K_{DZ}P_g^T.}
\]
A fixed-fibre invariance claim is stronger: it requires \(P_gK_{DZ}P_g^T=K_{DZ}\). These two statements must not be conflated. The first is bundle covariance; the second is invariance of one selected kernel.

## 5. Coupling to the existing Q6 operator

Once coefficient data and calibration exist, the candidate state-space operator is
\[
H_{\lambda,\eta}=L_{Q6}+\lambda P_{eq}+\eta K_{DZ},
\qquad \lambda,\eta\ge0,
\]
where \(L_{Q6}\) is the existing Q6 graph Laplacian and \(P_{eq}\) is the already-defined equality-sector penalty. Since all three terms are positive semidefinite for nonnegative parameters, \(H_{\lambda,\eta}\succeq0\).

The Fano/Singer question is then finite and testable:
- bundle covariance: \(H' =P_g H P_g^T\);
- fixed symmetry: \([H,P_g]=0\);
- compatibility with a 24-fibre Pauli stabilizer: test the induced operator on each fibre, not a generic continuous \(Q\) as if it were a single Pauli word.

No measured optical coefficients are currently supplied, so no numerical spectrum, commutator, or biological inference is claimed.

## 6. Relation to Vieth–Müller, Panum and Pascal

The Vieth–Müller locus constrains ideal zero-disparity geometry; Panum's region constrains tolerated disparity and should include disparity-gradient effects when matching extended objects. Pascal incidence is a projective consistency constraint for six points on a conic. None of these by itself supplies the calibrated map \(T_{DZ}\), a retinal correspondence rule, or a neural implementation. Those remain separate inputs to the optical calibration.

The classical Vieth–Müller circle is an ideal isovergence construction; anatomically corrected horopters need not be one universal circle. Panum tolerance is empirical and condition-dependent, not a universal constant.

## 7. Exact executable checks and epistemic ledger

The companion script checks:
- the exact real angular Zernike rotation block and its composition law;
- the pupil/field tensor-product representation law;
- covariance of a calibrated transport under independent orthogonal modal-frame changes;
- positive semidefiniteness and state-permutation covariance of the Gram kernel.

It uses exact symbolic/algebraic test matrices. It does **not** manufacture optical measurements, derive the physical transport from a guessed formula, or certify the full S4 optical action.

| Claim | Status |
|---|---|
| Double Zernike is pupil × field for each optical channel | LITERATURE-DEFINED |
| Two eye-specific coefficient tensors are required | PROVED by model definition |
| Covariance law for calibrated \(T_{DZ}\) | PROVED algebraically, conditional on calibrated actions |
| Gram kernel positivity and covariance | PROVED algebraically under metric-isometry condition |
| Angular rotation block for axis-preserving planar rotations | EXACT_CERTIFICATE |
| Induced coefficient action for all 24 Fano-local S4 frames | OPEN pending optical chart/calibration |
| Measured \(C^L,C^R\), baseline and \(T_{DZ}\) | OPEN |
| Fano-equivariance of measured binocular aberrations | OPEN |
| Compatibility with the 24 rank-191 Pauli fibres | OPEN pending the induced optical operator |
| Biological interpretation of Q6 channels as eyes | CONDITIONAL |

## 8. Reproduction

~~~bash
python scripts/audit_q6_double_zernike_equivariance.py
python scripts/audit_q6_binocular_hodge_fano_torsion.py
~~~

No merge is requested.

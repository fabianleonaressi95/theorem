# Integrated binocular Citti–Sarti benchmark: separate retinal lifts and Panum gate

**Epistemic status: NUMERIC for the finite-grid experiment; PROPOSAL for the binocular coupling.**

## 1. Question

After validating the finite-time monocular SE(2) kernel under independent spatial, angular, and temporal refinement, compare:
1. the product of two separately evaluated monocular association kernels;
2. the same product after applying a symmetric Panum compatibility gate at both scene-feature endpoints.

The benchmark must not replace the two monocular computations with a single binocular Gaussian.

## 2. Retinal lifts

For eye centres
\`E_L=(-a,0,0)\`, \`E_R=(a,0,0)\` and fixation \`F=(0,0,f)\`, each eye has its own tangent frame at the fixation direction. A scene point \`X\` is mapped to a gnomonic retinal coordinate
\[
\xi_e(X)=\left(
\frac{\langle d_e(X),r_e\rangle}{\langle d_e(X),f_e\rangle},
\frac{\langle d_e(X),u_e\rangle}{\langle d_e(X),f_e\rangle}
\right),
\quad d_e(X)=\frac{X-E_e}{\|X-E_e\|}.
\]
For a scene segment joining source \(X\) to target \(Y\), its tangent is projected onto the tangent plane perpendicular to each eye ray. The resulting angle in that eye's retinal frame supplies the SE(2) orientation coordinate. Thus
\[
p_e(X;Y)=(\xi_e(X),\theta_e(X;Y)),\qquad
p_e(Y;X)=(\xi_e(Y),\theta_e(Y;X)).
\]
The two eyes are lifted independently; no equality of their cortical orientations is imposed.

## 3. Monocular and binocular scores

The script solves the finite-time regularized Citti–Sarti Fokker–Planck kernel once on relative SE(2), then evaluates it at each eye's own pair of retinal poses:
\[
K_e=K_{V1,t}(p_e(X;Y),p_e(Y;X))
=\Gamma_t(p_e(X;Y),p_e(Y;X))+
\Gamma_t(p_e(Y;X),p_e(X;Y)).
\]
The no-gate baseline is
\[
K_{\mathrm{mono-prod}}=K_LK_R.
\]
At each endpoint, the disparity is the difference of the two gnomonic retinal coordinates:
\[
\delta(X)=\xi_L(X)-\xi_R(X),\quad
\delta(Y)=\xi_L(Y)-\xi_R(Y).
\]
For a positive-definite covariance \(\Sigma\), the candidate Panum-gated score is
\[
K_{\mathrm{bin}}=K_LK_R
\sqrt{W_\Sigma(\delta(X))W_\Sigma(\delta(Y))},\quad
W_\Sigma(\delta)=e^{-\frac12\delta^T\Sigma^{-1}\delta}.
\]
The ratio \(K_{\mathrm{bin}}/(K_LK_R)\) isolates the effect of binocular gating from the monocular association strength.

## 4. Controlled geometric contrast

The benchmark compares a pair whose target lies on the ideal symmetric Vieth–Müller circle with a target at the same horizontal eccentricity but displaced in depth off that circle (target depth 0.95 m versus approximately 1.00 m on the horopter). The source is the fixation point. The Panum width is set to an explicitly illustrative 5 arcmin in both tangent-chart coordinates; this is a numerical demonstration parameter, not a universal or empirically calibrated tolerance.

Reported quantities include each eye's monocular kernel, their product baseline, source/target disparities and gate weights, gated score, attenuation ratio, raw inter-eye orientation differences, solver mass error, minimum density, and boundary occupancy. Eye-swap and gate-ratio identities are tested.

## 5. Reproduction

\`\`\`bash
python scripts/audits/binocular_citti_sarti_integrated_benchmark.py
pytest -q tests/test_binocular_citti_sarti_panum_gate.py tests/test_binocular_citti_sarti_integrated_benchmark.py
\`\`\`

The Citti–Sarti Actions workflow now runs this integrated benchmark and its focused tests alongside the monocular kernel and refinement audits.

## 6. Interpretation and limits

- The no-gate product is a baseline built from two eye-specific numerical monocular kernels.
- The Panum gate is a proposed cross-eye coupling, not an equation from the original Citti–Sarti model.
- The horopter/off-horopter contrast is a controlled geometry test, not psychophysical evidence.
- The 5 arcmin covariance must be replaced by task- and subject-specific measured data before physiological interpretation.
- Raw inter-eye orientation disagreement is recorded but not used as a gate. A calibrated orientation-transport law between the two retinal tangent frames remains **OPEN**.
- The finite-grid kernel is still **NUMERIC**, not an exact Green function. The benchmark does not establish a continuum limit, neural dynamics, or a clinical/physiological Panum law.


## 7. Measured outcome (GitHub Actions run 52725712470)

**PASS:** the workflow completed successfully on commit
\`48e53d97cecb2b4753699904b7f1bee5f6c4f20f\`; the focused suite reports
19 tests passed.

The controlled comparison used a 64 mm interocular baseline, fixation at
1.0 m, target horizontal coordinate 0.015 m, and illustrative Panum sigma
5 arcmin. The horopter target is at depth 0.999775 m; the moderate
off-horopter target is at depth 0.95 m.

| Quantity | Vieth–Müller horopter | Moderate off-horopter |
|---|---:|---:|
| Left monocular kernel | 14.04643180 | 13.96889188 |
| Right monocular kernel | 14.04643180 | 14.07453343 |
| Monocular product baseline | 197.30224638 | 196.60563568 |
| Target horizontal disparity | approximately 0 | 0.003348874 rad |
| Target Panum gate | 1.000000 | 0.0705954 |
| Gated / baseline ratio | 1.000000 | 0.2656980 |
| Binocular gated score | 197.30224638 | 52.23772675 |

The moderate off-horopter disparity is about 11.52 arcmin. Since the source
is the fixation point, its gate is 1; the endpoint formula therefore gives
\(\sqrt{0.0705954}=0.2656980\). The proposed gate reduces the product score
by about 73.43% in this illustrative case, while leaving the horopter pair
unchanged to numerical precision.

The underlying monocular solve uses a 41 x 41 x 32 grid, 14 time steps,
mass error \(3.33\times10^{-16}\), and boundary-cell mass fraction
\(9.80\times10^{-28}\). Eye-swap residual and endpoint-ratio formula residual
are both zero at the reported precision.

**Interpretation: NUMERIC.** This demonstrates, within the implemented
finite-grid model, that the two-eye retinal lifts can be evaluated separately
and that an endpoint Panum gate can attenuate the binocular product in a
controlled, moderate-disparity case. It does not show that the illustrative
5 arcmin covariance is physiologically correct. The two eyes' raw orientation
disagreement is zero in this horizontal planar test; a nontrivial oblique
scene and a calibrated inter-eye orientation transport remain the next
geometric audit. No neural or psychophysical validation is claimed.

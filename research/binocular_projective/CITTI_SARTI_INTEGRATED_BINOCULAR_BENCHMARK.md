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


## 8. Oblique segment and spherical orientation transport

For an oblique scene segment, compare the two retinal orientation vectors only
after identifying their tangent spaces. At a scene endpoint \(P\), let
\(r_L(P)\) and \(r_R(P)\) be the unit eye rays and let \(v_L(P)\) be the
left-eye projected segment tangent. The proposed identification is the
Levi-Civita parallel transport on the unit sphere along the shortest great
circle from \(r_L(P)\) to \(r_R(P)\). It is implemented as the unique minimal
3D rotation taking \(r_L\) to \(r_R\), applied to \(v_L\), followed by
measurement in the right retinal tangent frame.

The transported angular residual is
\[
\epsilon_\theta(P)=\operatorname{wrap}
\left(\theta_{L\to R}^{\rm PT}(P)-\theta_R(P)\right).
\]
The reverse transport is also computed. Its signed residual should be the
negative of the forward residual (up to numerical precision); this is tested
as a reciprocity identity. This is a geometric convention, not a claim that
the visual cortex implements this connection.

A second, explicitly proposed gate is
\[
A_\theta(P)=\exp\left[-\frac{\epsilon_\theta(P)^2}
{2\sigma_\theta^2}\right],
\quad
R_\theta=\sqrt{A_\theta(X)A_\theta(Y)}.
\]
The combined candidate score is
\[
K_{\rm bin}^{\rm combined}
=K_LK_R\sqrt{W_\Sigma(\delta(X))W_\Sigma(\delta(Y))}
R_\theta.
\]
The benchmark uses a deliberately illustrative \(\sigma_\theta=3^\circ\).
It reports the Panum-only ratio and orientation-only ratio separately so the
effect of the added angular factor is identifiable.

The new oblique scene target is \((0.015,0.012,0.95)\) m, with the same
64 mm baseline and 1 m fixation. Tests require a nonzero transported
orientation residual, reciprocal transport, eye-swap invariance of the
combined score, and attenuation by the angular gate. The numerical result
and its epistemic status are appended after the next Actions run.


## 9. Oblique benchmark outcome (Actions run 52726526799)

**PASS:** the Citti–Sarti workflow completed successfully on commit
\`3877fc3e902faf90b26eeea833a6d1d5742a1240\`; 22 focused tests passed.

For the oblique target \(Y=(0.015,0.012,0.95)\) m, the two monocular
orientation directions differ by about \(0.10442\) rad (\(5.98^\circ\)).
After Levi-Civita transport along the shortest great-circle arc, the
left-to-right residual is:
- source endpoint: \(-0.1044223162\) rad;
- target endpoint: \(-0.1035932397\) rad.

The reverse residuals have the opposite signs, and the maximum reported
transport-reciprocity residual is exactly zero at the displayed precision.
The illustrative angular width is \(\sigma_\theta=3^\circ\).

| Oblique case quantity | Measured value |
|---|---:|
| Left monocular kernel | 13.84003328 |
| Right monocular kernel | 13.92214446 |
| Monocular product baseline | 192.68294257 |
| Panum-only ratio | 0.26569291 |
| Orientation-only ratio | 0.13904909 |
| Combined ratio | 0.03694436 |
| Panum-only score | 51.19449243 |
| Panum + orientation score | 7.11854742 |
| Eye-swap residual (combined score) | below \(10^{-9}\) |
| Transport reciprocity residual | 0 |

Thus the added orientation gate multiplies the Panum-only score by about
0.13905, giving a combined attenuation of about 96.31% relative to the
monocular product. The horopter and horizontal off-horopter controls retain
orientation ratio 1, as expected for this planar configuration.

**Interpretation: NUMERIC / CONDITIONAL.** The experiment verifies the
geometry and internal symmetries of the *chosen* Levi-Civita transport and
Gaussian angular gate on this finite example. It does not prove that the
visual system uses Levi-Civita transport, that a Gaussian gate is
physiologically correct, or that \(3^\circ\) is a measured tolerance.
The next scientific requirement is to compare this connection with
alternative identifications of the two retinal tangent planes (e.g. direct
projection and a chart-induced connection) and test stability across
oblique scene orientations and depths before selecting a binocular law.


## 10. Three tangent-plane identifications: comparison protocol

The binocular orientation comparison now distinguishes three maps; they are
not interchangeable definitions of the same transport.

1. **Levi-Civita (LC):** shortest-great-circle parallel transport on \(S^2\),
   implemented by the minimal rotation taking the left ray to the right ray.
2. **Direct ambient projection (DP):** project the left tangent vector in
   \(\mathbb R^3\) onto the right ray's tangent plane, then compare in the
   right local orthonormal frame. This is not generally an isometry and is
   direction-dependent.
3. **Gnomonic chart differential (GC):** apply the differential of each
   eye's own gnomonic chart to the same scene tangent, then compare the
   resulting 2D chart angles. This identifies chart-coordinate directions,
   not physical tangent vectors.

For each method the code computes both left-to-right and right-to-left
residuals. Because direct projection is not generally reciprocal, the
reported method gate is explicitly symmetrized: it is the geometric mean of
the forward and reverse endpoint-gate ratios. This prevents eye ordering from
silently selecting a preferred direction. The LC method has a genuine
isometric transport; DP and GC are alternative comparison conventions.

The finite benchmark also sweeps six oblique targets: four lateral
orientations (including a sign reversal) and three depths (0.90, 0.95,
1.05 m). For every target it records the three orientation residuals and
the corresponding symmetrized gate ratios. This is a stability/contrast
audit over a small designed sample, not a statistical or physiological
validation. The 3-degree angular width remains illustrative.

The three candidates must be judged by their geometric properties, their
sensitivity across this sweep, and eventually psychophysical data. No one
is selected as the biological law by the numerical comparison alone.


## 11. Three-way comparison: measured finite-sample results

**Actions PASS:** run 52727140745 completed successfully on
\`ffa0ec94b289af50f48f463c876fd0847f8a41ce\`; the integrated benchmark
and all focused tests passed. The solver's mass error remained
\(3.33\times10^{-16}\).

For the principal oblique target \((0.015,0.012,0.95)\) m, the endpoint
residuals are:

| Identification | Source residual | Target residual |
|---|---:|---:|
| Levi-Civita | -0.1044223 rad | -0.1035932 rad |
| Direct projection | -0.1034495 rad | -0.1025156 rad |
| Gnomonic chart differential | -0.1044223 rad | -0.1044223 rad |

With the same illustrative \(\sigma_\theta=3^\circ\), the symmetrized
orientation gate ratios for this target are:
- Levi-Civita: 0.13904909;
- direct projection: 0.13889636;
- gnomonic chart: 0.13687943.

The corresponding combined scores are close (the Panum-only score is
51.19449): the three-way spread is small for this particular depth and
orientation. The difference is not identically zero, so the methods should
not be conflated.

The six-target sweep produced:

| Target (m) | LC gate | Direct projection gate | Gnomonic chart gate |
|---|---:|---:|---:|
| (0.015, 0.006, 0.95) | 0.368596 | 0.367988 | 0.366540 |
| (0.015, 0.012, 0.95) | 0.139049 | 0.138896 | 0.136879 |
| (0.015, 0.024, 0.95) | 0.192522 | 0.192791 | 0.187068 |
| (0.015, -0.012, 0.95) | 0.139049 | 0.138896 | 0.136879 |
| (0.015, 0.012, 0.90) | 0.000310 | 0.000309 | 0.000300 |
| (0.015, 0.012, 1.05) | 0.135026 | 0.134892 | 0.136879 |

The sign reversal in lateral orientation preserves the symmetrized gate
ratios, while changing depth from 0.95 m to 0.90 m produces a much stronger
attenuation in all three models. The three conventions remain numerically
close in this designed sweep, but their ordering can change with geometry:
there is no universal winner by score magnitude.

**Conclusion: NUMERIC, not a model selection theorem.** Levi-Civita has the
cleanest intrinsic geometric characterization: it is an isometry and is
defined without privileging a retinal chart. Direct projection is simpler
but not norm-preserving and must be symmetrized across eye order. The
gnomonic differential is natural if the chart coordinates themselves are
the intended representational variables, but it is chart-dependent. The
current small sweep does not discriminate a biological law. A defensible
choice requires a declared modelling principle (intrinsic geometry versus
chart-coordinate encoding) and psychophysical calibration.


## 12. Field-level binocular orientation audit (Actions run 52727991456)

The single-segment comparison has been extended to a finite retinal patch at
depth 0.95 m. A 5 x 5 grid samples
\(x\in[-0.025,0.025]\) m and \(y\in[-0.020,0.020]\) m. Three smooth
scene-tangent fields are used as controlled inputs:

- **constant:** a uniform horizontal tangent;
- **radial:** tangent direction proportional to the position vector (with a
  small nonzero central regularizer);
- **swirl:** tangent direction orthogonal to the position vector (with the
  same central regularizer).

At each of the 25 points, the audit computes left-to-right and
right-to-left orientation residuals under Levi-Civita transport, direct
ambient projection, and the gnomonic-chart differential. The angular gate
uses the geometric mean of the two directional weights. It is multiplied
by the endpoint Panum gate. Spatial aggregation uses a fixed Gaussian
weight centred on the patch. The eye-swapped experiment is run independently.

**Actions PASS:** run 52727991456 completed on commit
46889a91596c62393c2f89b385d8cb0fea9c6796. The focused kernel and
binocular test suite reports **30 passed in 0.73 s**. Both the integrated
benchmark and the new field benchmark completed successfully.

Weighted mean combined gates (Panum times orientation) were:

| Scene tangent field | Levi-Civita | Direct projection | Gnomonic chart |
|---|---:|---:|---:|
| Constant | 0.07109089 | 0.07109089 | 0.07107980 |
| Radial | 0.07107863 | 0.07107045 | 0.07109089 |
| Swirl | 0.07109087 | 0.07108272 | 0.07107982 |

The corresponding mean orientation-only gates are all very close to one
(approximately 0.9997--1.0000); in this patch, the disparity/Panum factor
dominates the combined attenuation. The three tangent-plane conventions
remain close, and their relative ordering changes across fields. Therefore
this finite patch does not select a preferred binocular connection.

The maximum aggregate eye-swap residual is exactly zero at the reported
precision for all three fields and all three methods. This is a symmetry
check of the symmetrized construction, not evidence that the biological
visual system implements any one of these maps.

**Epistemic status: NUMERIC / CONDITIONAL.** The field extension verifies
finite-sample consistency, smooth-field handling, bounded gates, and
eye-order symmetry in the implemented geometry. The inputs are analytic
test fields, not measured cortical orientation maps. The 5 arcmin and
3 degree widths remain illustrative. This is not a full Citti-Sarti
cortical PDE, a neural-dynamics model, a continuum convergence theorem,
or psychophysical validation.


## Texture-induced orientation lift (scene differential)

This follow-up replaces prescribed constant/radial/swirl tangent fields with
orientations induced by one shared smooth synthetic 3-D scene texture. Its
differential is the sum of three nonseparable plane-wave gradients. At each
scene point P and for each eye ray r_e(P), the retinal isophote direction is
\[
v_e(P)=\frac{r_e(P)\times\nabla I(P)}
{\|r_e(P)\times\nabla I(P)\|}.
\]
Thus each eye's local retinal orientation is derived from the same scene
stimulus through its own viewing ray.

The audit samples a 5 x 5 patch at depth 0.95 m, computes eye-specific
isophote tangents, and compares Levi-Civita, direct-projection, and
gnomonic-chart tangent-plane identifications. It retains illustrative
5 arcmin Panum and 3 degree angular widths and tests eye-order invariance.

**Epistemic boundary:** NUMERIC only. The texture is synthetic, not a measured
image or cortical orientation map. This does not solve the full Citti-Sarti
cortical sub-Riemannian PDE, derive neuronal dynamics, calibrate psychophysical
widths, or establish which connection is biological.

Reproduction:
```bash
python scripts/audits/binocular_citti_sarti_texture_lift.py
python -m pytest -q tests/test_binocular_citti_sarti_texture_lift.py
```


## 14. Texture-induced cortical SE(2) lift

The synthetic scene texture now drives an actual finite-grid SE(2) kernel
evaluation. For each eye, the local scene isophote is intersected with that
eye's viewing tangent plane, differentiated through its own gnomonic retinal
chart, and represented as a line angle \(\theta\in[0,\pi)\). Neighboring
line angles are aligned by choosing the representative modulo \(\pi\) with
smallest angular difference. The resulting retinal poses
\((x,y,\theta)\) are evaluated with the repository's finite-time
hypoelliptic kernel for \(FP=X_1+X_2^2\), where
\(X_1=\cos\theta\,\partial_x+\sin\theta\,\partial_y\) and
\(X_2=\partial_\theta\). A Panum endpoint gate couples the left/right
edge-kernel scores.

This is a stronger cortical-lift benchmark than comparing tangent-plane
identifications alone: the texture-induced orientation field now enters the
SE(2) transition kernel itself. The test covers all 40 horizontal/vertical
nearest-neighbor edges of a 5 x 5 patch and checks eye-swap invariance and
kernel mass.

**Limits:** NUMERIC only. The texture and Panum width are synthetic/
illustrative; the kernel is finite-grid, finite-time, and uses the existing
FP operator. It does not derive neuronal boundary conditions, fit
psychophysics, prove a continuum Green function, or identify the biological
connection.

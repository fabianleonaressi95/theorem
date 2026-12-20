# Issue #398 — Identifiability of the Vesica-phase to Gray-parameter law

**Status:** exact non-identifiability result from unsynchronised data; experimental/calibration law OPEN.

## 1. The question

T101 supplies two angular phase observables on opposite circles, denoted
\[
(\theta_t^+,\theta_t^-),\qquad t\in\{0,\ldots,7\}.
\]
The Gray mechanism audit supplies a path parameter \(s\), chosen as numerical pseudo-arclength, and a configuration/frame field
\[
s\longmapsto \big(X(s),F_0(s),\ldots,F_7(s)\big).
\]
The missing object is a calibrated map from the measured phase data to the mechanical path parameter. A discrete trigram label selects a panel, but does not itself specify where that panel lies along the moving branch.

## 2. Exact identifiability obstruction

A finite set of phase observations without synchronized mechanical configurations cannot identify a function \(s\mapsto\theta_t^\pm(s)\), nor its inverse.

Even if a finite synchronized sample \((s_i,\theta_i)\) were supplied, it would not identify an unrestricted smooth interpolation uniquely. If \(p(s)=\prod_i(s-s_i)^2\), then \(p(s_i)=0\) for every observation. Whenever a candidate interpolant \(f\) is strictly monotone and its derivative is bounded away from zero on the compact interval, sufficiently small nonzero \(c\) makes
\[
f_c(s)=f(s)+c p(s)
\]
a distinct interpolant with the same sampled values and the same monotonicity. Thus a finite sample identifies a calibration only after a model class (e.g. affine, a specified trigonometric family, or a mechanically derived constraint) and an error model are declared.

For completely unsynchronised data the ambiguity is stronger: any increasing reparameterisation \(h\) of the Gray path gives the same unparameterised geometric path \(X(h(s))\), while changing its coordinate speed. No static set of trigram labels or circle phases selects one such parameterisation.

This is an identifiability statement, not a negative result about the existence of a physical calibration.

## 3. What is actually in the current repository evidence

- T101: exact eight-trigram to eight-panel sign-label bijection; no synchronized phase-versus-Gray-path table is included in that audit.
- T142: exact six-state C6 restriction.
- Gray kinematics: numerical constraint continuation and panel frames indexed by pseudo-arclength; it is not physical time.
- T142-to-Gray PR #1643: CI-verified sampled continuation of all eight panel frames.
- The tangent-bundle audit: a canonical shortest-geodesic normal connection with trivial C6 loop holonomy; it is not the physical hinge connection.

Therefore no numerical fit, golden-ratio coefficient, phase offset, or equality between \(\theta_t^\pm\), Gray \(\gamma\), Stachel \(\tau\), and physical time is justified by the present evidence.

## 4. Minimal calibration data contract

A calibration dataset must contain, for each tracked configuration index \(k\):

1. A unique branch identifier and monotone continuation coordinate \(s_k\), with the convention and units recorded.
2. The 12 joint coordinates \(X_a(s_k)\), or an equivalent independently measured mechanical configuration sufficient to reconstruct the Gray parameter.
3. The eight panel labels and a fixed vertex ordering/orientation convention.
4. Both circle phases \(\theta_{t,k}^+\) and \(\theta_{t,k}^-\), with angular units, wrapping convention, and uncertainty.
5. The registration convention between the two circles (orientation sign \(\sigma\) and offset \(\chi\)), fitted on training observations only.
6. Repeated observations or independent uncertainty estimates, plus held-out configurations for validation.

The data must cover more than one configuration on the same continuous mechanical branch. A single static phase snapshot can establish label association, not motion calibration.

## 5. Proposed calibration sequence

1. Reconstruct \(s_k\) from the independently measured 12-joint coordinates by projection onto the constraint branch; do not infer it from the phase being calibrated.
2. Unwrap each \(\theta_{t,k}^\pm\) continuously along the branch, preserving branch labels and reporting phase-slip events.
3. Estimate \((\sigma,\chi)\) for opposite-circle registration on training data.
4. Test the simplest preregistered model first, for example
   \[
   \theta_{t,k}^+ = a_+s_k+b_{t,+}+\varepsilon_{t,k}^+,
   \qquad
   \theta_{t,k}^- = a_-s_k+b_{t,-}+\varepsilon_{t,k}^-,
   \]
   and only then compare a justified nonlinear model.
5. Report parameter uncertainty, residuals, branch dependence, and held-out prediction error.
6. Test antipodal constraints \(t\mapsto t\mathbin{\mathrm{xor}}7\) separately from the six-cycle adjacency constraint. Do not force them to be the same symmetry.
7. Only after independent validation may the calibrated phase be used as a coordinate on the Gray path. Physical time additionally requires a clock/actuator measurement.

## 6. Evidence ledger

| Statement | Status |
|---|---|
| T101 label-to-panel bijection | **EXACT_COMBINATORIAL** |
| T142 six-state induced C6 | **EXACT_COMBINATORIAL** |
| Gray panel frames at sampled pseudo-arclength values | **NUMERIC / CI PASS** |
| Unsynchronised static phase labels determine a Gray parameter | **REFUTED (identifiability)** |
| Finite samples uniquely determine an unrestricted smooth calibration | **REFUTED (identifiability)** |
| Existence of a useful low-dimensional physical calibration | **OPEN** |
| Identification of pseudo-arclength with physical time | **OPEN** |

## 7. Next evidence required

The next input is not another algebraic ansatz: it is a synchronized table of phase and joint-configuration observations on one branch. Until that is available, the scientifically correct result is the exact discrete/frame bridge plus this identifiability boundary.

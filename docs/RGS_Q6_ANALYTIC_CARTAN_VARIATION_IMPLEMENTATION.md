# Analytic Q6 Cartan variation: implementation and theorem boundary

**Date:** 3 December 2026  
**Status:** CI PASS on commit `f3efa1f30273df8ad825d42cd77e11ee3b329e16` (workflow run #18). Four focused analytic-variation tests pass, together with the existing Q6 scalar/rank-two checks. The tests cover one representative coordinate 4-cell, not the exhaustive 60-cell gradient arrays.

## 1. What changed

The new module \`audits/rgs_q6_cartan_analytic_variation.py\` differentiates the implemented cell action by forward-mode directional differentiation. It does not perturb fields by a finite step to estimate a derivative.

For a canonical edge link, the tangent convention is
\[
U_e(t)=\exp(tX)U_e,\qquad \dot U_e(0)=XU_e.
\]
For its reverse,
\[
\frac{d}{dt}U_e(t)^{-1}\big|_{0}=-U_e^{-1}X.
\]
The implementation propagates these tangents through:
- ordered face products \(H_f\);
- path transports \(P\);
- transported coframes \(\operatorname{Ad}_P E\);
- based face logarithms;
- cell-averaged Lorentz curvature;
- the full one-point cell Palatini contraction.

The coframe variation is also propagated directly as a matrix tangent. Both the link and coframe variations remain independent variables.

## 2. Important logarithm qualification

The existing action uses an 80-term series
\[
\operatorname{Log}(I+Z)\approx
\sum_{n=1}^{80}(-1)^{n+1}\frac{Z^n}{n}.
\]
The new derivative is the exact derivative of this *implemented polynomial*, obtained by
\[
D(Z^n)[\dot Z]=\sum_{k=0}^{n-1}Z^k\dot Z Z^{n-1-k}.
\]
It is therefore analytic for the finite polynomial, but it is not a claim that the truncated series equals the untruncated principal matrix logarithm for every field. Branch regularity, convergence control, error bounds and a robust principal-log implementation remain separate obligations.

## 3. Gauge and Noether tests

The test module compares analytic directional derivatives with central-difference step sweeps for representative link and coframe directions. These finite differences are test oracles only; they are not used to produce the gradients.

The link-gradient covariance test applies a vertex gauge transformation and transforms the left-trivialized generator at the source by
\[
X\mapsto g_uXg_u^{-1}.
\]
It compares the scalar directional derivative before and after the gauge transformation.

The vertex Noether contraction uses the infinitesimal gauge orbit. For a canonical edge \(e=(u,v)\),
\[
\delta U_e=\epsilon_uU_e-U_e\epsilon_v,\qquad
X_e=\epsilon_u-\operatorname{Ad}_{U_e}\epsilon_v,
\]
and the source-based coframe transforms as
\[
\delta E_e=\epsilon_uE_e+E_e\epsilon_u^\dagger.
\]
The sum of the link and coframe directional derivatives incident at a vertex must vanish. This is a finite-dimensional Noether identity for the implemented gauge-invariant action, subject to the same logarithm approximation and floating-point tolerances.

## 4. What this does not yet prove

Even if the tests pass, the following remain open:
1. the full analytic gradient arrays have not yet been exhaustively audited over all 192×4 coframe and 192×6 link components in CI;
2. the principal-log branch and truncation error have not yet been bounded uniformly over an admissible field domain;
3. the connection Euler–Lagrange equation has not been proved equivalent to an incidence-weighted transported-torsion equation;
4. the coframe equation has not been proved equivalent to a discrete Einstein–Cartan equation;
5. Bianchi identities, degeneracy/null-mode classification, and boundary terms have not been completed;
6. no 6D-to-4D cut-and-project refinement or continuum convergence theorem is claimed.

In particular, a nonzero face closure defect \(\mathcal T_f\) is not automatically the derivative of the action with respect to a link. The comparison must be derived from the actual Euler–Lagrange residual and a declared discrete test-space pairing.

## 5. Reproduction

\`\`\`bash
python -m pytest -q tests/test_rgs_q6_cartan_analytic_variation.py
python audits/rgs_q6_cartan_analytic_variation.py
\`\`\`

The focused GitHub Actions workflow also retains the earlier Q6 scalar and rank-two operator checks. Record the exact commit and workflow result before promoting any test status.

# Coupled PSU–Anti-Twin bimetric field equations: exact radial reduction

## Purpose

This audit advances beyond the radial-null sign identity (#1543) and radial Bianchi constraint (#1544). It evaluates both diagonal spherical metric equations under an explicit Hassan–Rosen convention. It does **not** solve the resulting coupled differential system.

## Metric ansatz

The physical metric is in proper-radial gauge,
\[
ds_g^2=-N(l)^2dt^2+dl^2+R_g(l)^2d\Omega_2^2,
\]
and the second metric is
\[
ds_f^2=-N_f(l)^2dt^2+L_f(l)^2dl^2+R_f(l)^2d\Omega_2^2.
\]
The positive principal square-root eigenvalues are
\[
X=\sqrt{g^{-1}f}=\operatorname{diag}(x_t,x_l,x_\Omega,x_\Omega),\quad
x_t=N_f/N,\quad x_l=L_f,\quad x_\Omega=R_f/R_g.
\]

## Einstein tensor

For a general diagonal spherical metric
\[
ds^2=-N^2dt^2+L^2dl^2+R^2d\Omega_2^2,
\]
the mixed components used by the evaluator are
\[
G^t{}_t=\frac{2R''}{L^2R}-\frac{2L'R'}{L^3R}
+\frac{R'^2}{L^2R^2}-\frac1{R^2},
\]
\[
G^l{}_l=\frac{2N'R'}{NL^2R}+\frac{R'^2}{L^2R^2}-\frac1{R^2},
\]
\[
G^\theta{}_\theta=G^\phi{}_\phi=
\frac{N''}{NL^2}-\frac{N'L'}{NL^3}
+\frac{N'R'}{NL^2R}+\frac{R''}{L^2R}
-\frac{L'R'}{L^3R}.
\]
The physical sector has \(L_g=1\); the f-sector retains \(L_f\).

## Interaction convention and coupled residuals

The code fixes
\[
G^\mu{}_{\nu}(g)+\mu_g^2 V^\mu{}_{\nu}(X)=0,
\qquad
G^\mu{}_{\nu}(f)+\mu_f^2 \widetilde V^\mu{}_{\nu}(X^{-1})=0.
\]
For a diagonal eigenvalue \(x_i\), the component convention inherited from #1543–#1544 is
\[
V_i=\sum_{n=0}^{3}(-1)^n\beta_n e_n(X_{\ne i}),
\]
where \(e_n\) is the degree-n elementary symmetric polynomial of the other three eigenvalues. The exchanged f-sector uses \(\widetilde\beta_n=\beta_{4-n}\). The two positive coupling scales \(\mu_g^2,\mu_f^2\) are explicit inputs; no normalization is inferred from PSU.

The audit returns all three independent diagonal residuals in both sectors. A candidate solution must make all six vanish, while also satisfying the radial Bianchi constraint from #1544 and regularity/asymptotic boundary conditions. Satisfying only one sector or only the null-energy sign is insufficient.

## Checks and results

- Schwarzschild vacuum in areal coordinate: all three Einstein components vanish to floating-point tolerance.
- Ellis throat with \(N=L=1\), \(R(0)=b\), \(R'(0)=0\), \(R''(0)=1/b\): \((G^t{}_t,G^l{}_l,G^\theta{}_\theta)=(+b^{-2},-b^{-2},+b^{-2})\), matching the known phantom-supported Ellis stress pattern.
- Proportional square-root branch \(X=cI\): the interaction potential is isotropic.
- Radial-temporal potential difference reproduces \((x_t-x_l)(-\beta_1+2\beta_2x_\Omega-\beta_3x_\Omega^2)\).

## CI verification

- GitHub Actions run: https://github.com/fabianleonaressi95/theorem/actions/runs/50482783424
- Tested merge ref: `d96e9c304ff1a97eba898931bc21895247c942a8` (PR #1550 head `8fcf5f3be856cda2a2899d70dec2551a6e3d492b`).
- Dedicated suite: **6 passed in 0.12 s**.
- Standalone audit completed; Schwarzschild residuals are at most `1.74e-18`, Ellis throat components match `(0.25, -0.25, 0.25)` for `b=2`, proportional-branch isotropy spread is `0.0`.
- Artifact ID: `17307623270`; SHA256 zip digest `b8f7d09bad4879ecd8ee96fbf680443a32e7e6b060bf8509d106bd6c9376e3e2`.

## Epistemic status

- **EXACT_FORMULA:** diagonal Einstein tensor and finite-dimensional interaction component evaluator under the declared ansatz/convention.
- **NUMERICALLY_CROSS_CHECKED:** Schwarzschild, Ellis-throat, proportional-branch and factorization regression checks.
- **OPEN:** coupled ODE existence, two-ended asymptotic flatness, throat regularity for both metrics, PSU derivation of \(\beta_n\), and perturbative stability.
- **NOT CLAIMED:** no numerical wormhole solution, no PSU matter action, no proof that bimetric interaction supplies the complete required source.

Next stage after this reduction: formulate a boundary-value problem with throat series data and asymptotically flat conditions, then test whether the coupled equations and Bianchi constraint admit any regular branch for explicitly declared illustrative coefficients.

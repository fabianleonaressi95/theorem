# PSU–Anti-Twin bimetric throat and asymptotic boundary constraints

## Scope

This audit adds local boundary data to the pointwise field-equation reduction in PR #1550. It assumes the simultaneous reflection-symmetric throat branch for both metrics. It is not a global boundary-value solver.

## Asymptotically flat ends

Suppose the square-root matrix tends to a proportional constant,
\[
X\longrightarrow c_\pm I,\qquad c_\pm>0,
\]
at the two ends. Since the Einstein tensors vanish asymptotically, both interaction cosmological terms must vanish:
\[
C_g(c)=\beta_0-3\beta_1c+3\beta_2c^2-\beta_3c^3=0,
\]
\[
C_f(c)=\beta_4-\frac{3\beta_3}{c}
+\frac{3\beta_2}{c^2}-\frac{\beta_1}{c^3}=0.
\]
The conditions are imposed separately at \(c_+\) and \(c_-\). For \(X\to I\) at both ends:
\[
\boxed{\beta_0-3\beta_1+3\beta_2-\beta_3=0,\quad
\beta_4-3\beta_3+3\beta_2-\beta_1=0.}
\]
These are vacuum conditions for the declared interaction convention, not predictions of PSU.

## Simultaneous reflection-symmetric throat

At \(l=0\), assume
\[
R_g(0)=b_g>0,\quad R_g'(0)=0,\quad
R_f(0)=b_f>0,\quad R_f'(0)=0,
\]
and \(N_g',N_f'=0\). The f radial lapse at the throat is \(L_f(0)=L_0>0\). Then
\[
G^t{}_t(g)=\frac{2R_g''}{b_g}-\frac1{b_g^2},\quad
G^l{}_l(g)=-\frac1{b_g^2},\quad
G^\theta{}_\theta(g)=\frac{N_g''}{N_g}+\frac{R_g''}{b_g},
\]
\[
G^t{}_t(f)=\frac{2R_f''}{L_0^2b_f}-\frac1{b_f^2},\quad
G^l{}_l(f)=-\frac1{b_f^2},\quad
G^\theta{}_\theta(f)=\frac{N_f''}{N_fL_0^2}+\frac{R_f''}{L_0^2b_f}.
\]

The two radial field equations are algebraic throat compatibility conditions:
\[
\boxed{\mu_g^2V^l{}_l=\frac1{b_g^2},\qquad
\mu_f^2\widetilde V^l{}_l=\frac1{b_f^2}.}
\]
They cannot be repaired by adjusting second derivatives. The temporal and angular equations determine the candidate second-derivative data:
\[
R_g''=\frac{b_g}{2}\left(\frac1{b_g^2}-\mu_g^2V^t{}_t\right),\quad
\frac{N_g''}{N_g}=-\mu_g^2V^\theta{}_\theta-\frac{R_g''}{b_g},
\]
\[
R_f''=\frac{L_0^2b_f}{2}\left(\frac1{b_f^2}-\mu_f^2\widetilde V^t{}_t\right),\quad
\frac{N_f''}{N_f}=-\mu_f^2L_0^2\widetilde V^\theta{}_\theta-\frac{R_f''}{b_f}.
\]
A simultaneous two-throat branch requires \(R_g''>0\) and \(R_f''>0\). The radial Bianchi constraint from #1544 is automatic at the reflection-symmetric point, but remains a differential constraint away from it.

## Conditional no-go on the identity branch

If \(X=I\) at a finite throat and the same coefficients satisfy both asymptotically-flat \(X\to I\) vacuum conditions, then \(V_g=\widetilde V_f=0\) at the throat. The radial equations would require \(1/(\mu_g^2b_g^2)=1/(\mu_f^2b_f^2)=0\), impossible for finite positive radii and couplings.

Thus any finite throat in this vacuum interaction-only model must leave the identity branch at the throat (or introduce additional source terms / modify the assumptions). This is a conditional algebraic obstruction, not a no-go for all bimetric or PSU models.

## CI verification

- GitHub Actions run: https://github.com/fabianleonaressi95/theorem/actions/runs/50483159371
- Tested merge ref: `5e491656c360be0e2aa707806c67ee7f28f50e67` (PR head `503429421b95efacbe08742347b87cc373a35499`).
- Dedicated suite: **6 passed in 0.11 s**.
- Standalone audit completed; both identity-asymptotic vacuum polynomials evaluate to zero for the regression coefficients; identity-branch throat radial residuals are `-1` in both sectors for `b_g=b_f=1`, `mu_g^2=mu_f^2=1`.
- Artifact ID: `17307688397`; SHA256 zip digest `8ed310aa7e8799c5373580a4f78314bbfa0ca52ad20d24b9dea955626db0fdf1`.

## CI and epistemic status

The tests verify the asymptotic polynomials, throat Einstein components, radial compatibility, and flare-out formulas. They do not solve the global ODE system.

- **EXACT_FORMULA:** local throat equations and proportional asymptotic vacuum polynomials under the declared convention.
- **NUMERICALLY_CROSS_CHECKED:** finite regression examples in CI.
- **CONDITIONAL_NO_GO:** identity square-root branch at a finite throat with both identity-asymptotic vacuum conditions and no additional source.
- **OPEN:** non-proportional global two-ended solution, PSU-derived coefficients, stability, and full BVP existence.

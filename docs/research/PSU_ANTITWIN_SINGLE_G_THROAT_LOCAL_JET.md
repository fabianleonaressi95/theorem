# PSU–Anti-Twin: single physical g-throat local jet

## Purpose

This audit tests the branch left open by the simultaneous-throat flare-out obstruction in #1553. At the selected point \(l=0\), the physical \(g\) metric has a strict areal-radius minimum, while the auxiliary \(f\) metric is regular and has a nonzero areal-radius slope. No condition \(R_f'(0)=0\) or \(R_f''(0)>0\) is imposed.

Metrics and convention:
\[
ds_g^2=-N_g(l)^2dt^2+dl^2+R_g(l)^2d\Omega^2,
\]
\[
ds_f^2=-N_f(l)^2dt^2+L_f(l)^2dl^2+R_f(l)^2d\Omega^2,
\]
\[
G(g)+\mu_g^2V(X)=0,\qquad
G(f)+\mu_f^2\widetilde V(X^{-1})=0,
\]
with positive principal square-root eigenvalues
\[
X=\operatorname{diag}(x_t,x_l,x_\Omega,x_\Omega),\qquad
\widetilde\beta_n=\beta_{4-n}.
\]

## Bianchi constraint at a nonstationary f-sector crossing

At a reflection-symmetric \(g\)-throat, \(N_g'=R_g'=0\). The radial Bianchi identity from #1544 becomes
\[
P x_t\frac{N_f'}{N_f}+2Q\frac{R_f'}{R_g}=0,
\]
where
\[
P=-\beta_1+2\beta_2x_\Omega-\beta_3x_\Omega^2,\qquad
Q=-\beta_1+\beta_2(x_t+x_\Omega)-\beta_3x_tx_\Omega.
\]
For \(P x_t\ne0\), this fixes the logarithmic lapse slope \(N_f'/N_f\) in terms of \(R_f'\). Crucially, it does not force \(R_f'=0\).

The \(f\)-sector radial Einstein equation must retain its nonstationary terms:
\[
G^l{}_l(f)=
\frac{2N_f'R_f'}{N_fL_f^2R_f}
+\frac{(R_f')^2}{L_f^2R_f^2}
-\frac1{R_f^2}.
\]
It is not the simultaneous-throat expression \(-1/R_f^2\).

## Explicit local data

The audit uses
\[
x_t=\frac12,\quad x_l=1,\quad x_\Omega=\frac12,\quad
(\beta_0,\ldots,\beta_4)=(1,0,-1,-2,1),
\]
\[
b_g=1,\quad L_f=1,\quad \mu_g^2=2,\quad \mu_f^2=5,\quad
R_f'=\frac1{2\sqrt3}.
\]
The Bianchi identity gives
\[
\frac{N_f'}{N_f}=-\frac2{\sqrt3}.
\]
The second derivatives fixed by the temporal/angular equations are
\[
R_g''=\frac14,\qquad \frac{N_g''}{N_g}=-\frac34,
\]
\[
R_f''=-\frac{17}{6},\qquad \frac{N_f''}{N_f}=-\frac{26}{3}.
\]
At the same point:
\[
R_g'=0,\quad R_g''>0;\qquad R_f'=\frac1{2\sqrt3}\ne0.
\]
All six diagonal field-equation residuals (three per metric), the independent \(f\)-radial constraint, the \(g\)-radial throat balance, and the radial Bianchi residual vanish to numerical floating-point tolerance in the audit.

## CI verification

- GitHub Actions run: https://github.com/fabianleonaressi95/theorem/actions/runs/50484205434
- Dedicated suite: **5 passed in 0.11 s**.
- Standalone audit succeeded.
- All six diagonal field-equation residuals, both radial compatibility residuals, and the radial Bianchi residual were exactly zero in the emitted audit JSON.
- Artifact ID: 17307409624.
- Artifact ZIP SHA256: ddcf659738edb95a1516aec23e829cd8d061875c89be1a30cccd4deac0fa8b77.
- Tested commit: 30c8a9dc6a9534eb33a00cf3c438f1ae19580387.

## Epistemic status

**EXACT_LOCAL_ALGEBRAIC_CONSTRUCTION / CI_VERIFIED** for the declared finite Taylor jet and convention. The rational input data and closed-form derivatives give an explicit local consistency witness. The Python tests check the component evaluator and residuals.

**OPEN:** existence of a global solution obtained by integrating away from this point; regularity up to both asymptotic ends; asymptotic vacuum conditions; geodesic completeness; perturbative stability; derivation of \(\beta_n\) and \(\mu_{g,f}\) from PSU; and a continuum lift of the finite Q6 Anti-Twin connection.

This is not a global PSU wormhole solution and does not invalidate the simultaneous-throat no-go in #1553. It realizes a different branch: only the physical \(g\) metric has a throat at this point.

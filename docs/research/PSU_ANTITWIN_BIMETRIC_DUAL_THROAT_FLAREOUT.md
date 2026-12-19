# Anti-Twin bimetric simultaneous-throat flare-out obstruction

## Scope and assumptions

This result concerns the same diagonal spherical Hassan–Rosen setup used in #1543–#1551:
\[
ds_g^2=-N_g(l)^2dt^2+dl^2+R_g(l)^2d\Omega_2^2,
\]
\[
ds_f^2=-N_f(l)^2dt^2+L_f(l)^2dl^2+R_f(l)^2d\Omega_2^2.
\]
At a common candidate throat, assume \(R_g'=R_f'=0\), positive radii, \(L_f=L_0>0\), positive principal square-root eigenvalues
\[
X=\operatorname{diag}(x_t,x_l,x_\Omega,x_\Omega)
=\operatorname{diag}(N_f/N_g,L_f,R_f/R_g,R_f/R_g),
\]
positive interaction scales \(\mu_g^2,\mu_f^2>0\), and the same signed field-equation convention in both sectors:
\[
G(g)+\mu_g^2V(X)=0,\qquad
G(f)+\mu_f^2\widetilde V(X^{-1})=0,
\]
with \(\widetilde\beta_n=\beta_{4-n}\).

## Exact algebra

Define
\[
P=-\beta_1+2\beta_2x_\Omega-\beta_3x_\Omega^2.
\]
The potential-component difference from #1543 is
\[
V^l{}_l-V^t{}_t=(x_t-x_l)P.
\]
For the exchanged f-sector,
\[
\widetilde P=-\beta_3+\frac{2\beta_2}{x_\Omega}
-\frac{\beta_1}{x_\Omega^2}
=\frac{P}{x_\Omega^2}.
\]
Consequently,
\[
\widetilde V^l{}_l-\widetilde V^t{}_t
=\left(\frac1{x_t}-\frac1{x_l}\right)\widetilde P
=-\frac{(x_t-x_l)P}{x_tx_lx_\Omega^2}.
\]

At a stationary areal radius, the radial Einstein equations are
\[
G^l{}_l(g)=-\frac1{b_g^2},\qquad
G^l{}_l(f)=-\frac1{b_f^2},
\]
so the radial field equations require
\[
\mu_g^2V^l{}_l=\frac1{b_g^2},\qquad
\mu_f^2\widetilde V^l{}_l=\frac1{b_f^2}.
\]
Subtracting the temporal equation from the radial equation gives the two throat accelerations:
\[
R_g''=\frac{\mu_g^2b_g}{2}(V^l{}_l-V^t{}_t)
=\frac{\mu_g^2b_g}{2}(x_t-x_l)P,
\]
\[
R_f''=\frac{\mu_f^2L_0^2b_f}{2}
(\widetilde V^l{}_l-\widetilde V^t{}_t)
=-\frac{\mu_f^2L_0^2b_f}{2}
\frac{(x_t-x_l)P}{x_tx_lx_\Omega^2}.
\]
Therefore the product is
\[
\boxed{
R_g''R_f''=
-\frac{\mu_g^2\mu_f^2L_0^2b_gb_f}{4}
\frac{(x_t-x_l)^2P^2}{x_tx_lx_\Omega^2}
\le0.}
\]

## Consequence

**Both metrics cannot have strict flare-out minima at the same regular throat** under these assumptions. If the product is negative, one areal radius has a minimum and the other a maximum. If it vanishes, at least one second derivative is zero, so the common point is not a strict quadratic minimum for both.

This obstruction is independent of the asymptotic vacuum polynomial conditions. It is an exact algebraic result for the declared two-sector interaction convention.

## What it does not rule out

- A wormhole throat in the physical \(g\) metric while the auxiliary \(f\) metric has no throat there.
- Two non-coincident throats, one in each metric.
- Additional matter/source terms, modified interactions, non-positive or different square-root branches, or a different relative sign in the f-sector equations.
- A full global solution satisfying the Bianchi constraint and asymptotic conditions.

Thus the result is not a no-go for all PSU–Anti-Twin constructions. It tells us that the simple picture of two coincident, simultaneously flaring metric sheets is incompatible with this interaction-only Hassan–Rosen ansatz.

## CI verification

- GitHub Actions run: https://github.com/fabianleonaressi95/theorem/actions/runs/50483712197
- Tested commit: `963082c513ce042cb9113d606b77c5fa9a789d4e`.
- Dedicated suite: **5 passed in 0.11 s**.
- Standalone audit completed; all three deterministic samples satisfy the potential-difference identities and the non-positive product identity to floating-point precision.
- Maximum absolute product-identity residual in the three samples: `1.3877787807814457e-17`.
- Artifact ID: `17307249657`; SHA256 zip digest `b44d2f5a2919c1653cd8c1600d5439d8aef86219056e728b92a9e0ab0b467a17`.

## Verification and epistemic status

The accompanying script evaluates the two potential differences independently from elementary symmetric polynomials, checks \(\widetilde P=P/x_\Omega^2\), and verifies the non-positive product identity on deterministic parameter samples.

- **EXACT_ALGEBRAIC:** flare-out complementarity under the stated assumptions.
- **CI_REGRESSION:** numerical identities checked at finite test points.
- **OPEN:** global non-coincident-throat solutions, physical source, PSU derivation, and stability.

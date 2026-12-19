# PSU–Anti-Twin: radial Bianchi identity at a spherical throat

## Scope and conventions

Take a common manifold with two diagonal Lorentzian metrics in a shared proper-radial coordinate for the physical metric:
\[
ds_g^2=-N(l)^2dt^2+dl^2+r(l)^2d\Omega_2^2,
\qquad
ds_f^2=-N_f(l)^2dt^2+L_f(l)^2dl^2+R_f(l)^2d\Omega_2^2.
\]
On the real positive principal square-root branch,
\[
X=\sqrt{g^{-1}f}=\operatorname{diag}(x_t,x_l,x_\Omega,x_\Omega),
\quad
x_t=N_f/N,\quad x_l=L_f,\quad x_\Omega=R_f/r.
\]
Use
\[
V^\mu{}_\nu=\sum_{n=0}^{3}(-1)^n\beta_nY_{(n)}(X)^\mu{}_\nu.
\]
The overall sign and normalization in the physical interaction stress tensor do not affect the conservation equation \(\nabla^{(g)}_\mu V^\mu{}_\nu=0\).

## Exact radial identity

The diagonal components are
\[
\begin{aligned}
V^t{}_t&=\beta_0-\beta_1(x_l+2x_\Omega)
 +\beta_2(2x_lx_\Omega+x_\Omega^2)-\beta_3x_lx_\Omega^2,\\
V^l{}_l&=\beta_0-\beta_1(x_t+2x_\Omega)
 +\beta_2(2x_tx_\Omega+x_\Omega^2)-\beta_3x_tx_\Omega^2,\\
V^\theta{}_\theta&=V^\phi{}_\phi
=\beta_0-\beta_1(x_t+x_l+x_\Omega)
 +\beta_2(x_tx_l+x_tx_\Omega+x_lx_\Omega)
 -\beta_3x_tx_lx_\Omega.
\end{aligned}
\]
Define
\[
P(x_\Omega)=-\beta_1+2\beta_2x_\Omega-\beta_3x_\Omega^2,
\quad
Q(x_t,x_\Omega)=-\beta_1+\beta_2(x_t+x_\Omega)-\beta_3x_tx_\Omega.
\]
Then
\[
V^l{}_l-V^t{}_t=(x_t-x_l)P,
\qquad
V^l{}_l-V^\theta{}_\theta=(x_\Omega-x_l)Q,
\]
and direct evaluation of the covariant divergence gives
\[
\boxed{
\nabla^{(g)}_\mu V^\mu{}_l
=P\left(x_t'+(x_t-x_l)\frac{N'}N\right)
+2Q(x_\Omega-x_l)\frac{r'}r=0.
}
\]
This is the radial Bianchi/conservation constraint for this diagonal static ansatz. It is not a substitute for either metric equation.

## Consequence at the throat

At a regular areal-radius throat, \(r'(0)=0\), so
\[
P(x_\Omega(0))
\left[x_t'(0)+(x_t(0)-x_l(0))\frac{N'(0)}{N(0)}\right]=0.
\]
For a reflection-symmetric smooth configuration, \(N\) and \(x_t\) are even, hence \(N'(0)=x_t'(0)=0\). The radial Bianchi identity is then automatically satisfied at the throat. It does **not** choose the sign of the radial null contraction.

The same factor \(P\) controls the interaction null difference from the preceding audit:
\[
T_{kk}^{\rm int}=-m^2M_{\rm eff}^2(x_t-x_l)P.
\]
Thus the Bianchi identity and the null sign share a polynomial factor, but the throat regularity condition alone does not determine the remaining eigenvalue difference or the sign.

## CI

A dedicated Python audit checks the direct covariant-divergence expression against its factorized form and tests the throat specialization. The audit is an algebraic consistency check for the stated ansatz, not a numerical solution of the coupled radial ODEs.

## Epistemic status

- **EXACT_ALGEBRAIC_IDENTITY:** component differences and factorized radial divergence for the stated diagonal principal-branch ansatz.
- **NUMERICALLY_CROSS_CHECKED:** sample residuals in the accompanying executable audit.
- **OPEN:** both bimetric metric equations, global two-ended regularity, PSU-derived \(\beta_n\), stability, and any continuum Q6-to-bimetric lift.

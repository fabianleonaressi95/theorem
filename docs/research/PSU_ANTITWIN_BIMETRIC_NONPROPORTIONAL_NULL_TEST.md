# PSU–Anti-Twin: non-proportional bimetric radial-null test

**Status:** EXACT_ALGEBRAIC_IDENTITY / DYNAMICAL_REALIZATION_OPEN  
**Parent:** PR #1542 (merged into the research branch for PR #1541).

## 1. Setup and conventions

Take the Hassan–Rosen interaction as a *conditional test class*, not as a derived PSU action. Assume a common manifold, diagonal spherical metrics, and the principal real square-root branch. In a $g_+$-orthonormal frame let
\[
X=\sqrt{g_+^{-1}g_-}
=\operatorname{diag}(x_t,x_l,x_\Omega,x_\Omega),
\qquad x_t,x_l,x_\Omega>0.
\]
Use
\[
V^\mu{}_\nu=\sum_{n=0}^4(-1)^n\beta_n
Y_{(n)}(X)^\mu{}_\nu,\qquad
T^\mu{}_{\nu,\mathrm{int}}=-m^2M_{\mathrm{eff}}^2V^\mu{}_\nu.
\]
For a diagonal matrix, the $i$th eigenvalue of $Y_{(n)}$ equals the elementary symmetric polynomial $e_n$ of the other three eigenvalues. Therefore the difference of the radial and temporal eigenvalues is
\[
V^l{}_l-V^t{}_t
=(x_t-x_l)(-\beta_1+2\beta_2x_\Omega-\beta_3x_\Omega^2).
\]
A unit radial null vector in the orthonormal frame gives $T_{kk}=T^l{}_l-T^t{}_t$. Hence
\[
\boxed{
T_{kk}^{\mathrm{int}}
=-m^2M_{\mathrm{eff}}^2(x_t-x_l)
(-\beta_1+2\beta_2x_\Omega-\beta_3x_\Omega^2)
}.
\]

## 2. What follows

- If $x_t=x_l$, the interaction has zero radial null contraction, even when the angular eigenvalue differs.
- If $x_t\ne x_l$, the interaction is anisotropic and its null contraction can be negative or positive depending on the product
\[
(x_t-x_l)(-\beta_1+2\beta_2x_\Omega-\beta_3x_\Omega^2).
\]
With the sign convention above, negativity requires this product to be strictly positive.
- The illustrative coefficients in the audit demonstrate algebraic sign possibility only. They are not fitted, derived, or physically selected.

This is the next conditional result beyond the proportional-branch obstruction. It does **not** show that the full bimetric equations admit the required radial profiles, that a regular throat exists, or that perturbations are healthy.

## 3. What remains necessary

1. Solve both metric equations and the Bianchi constraint for $x_t(l),x_l(l),x_\Omega(l)$ and the two lapse/radial profiles.
2. Impose regularity, two asymptotically flat ends, and the desired throat conditions.
3. Compute the complete effective source in the declared physical metric; do not identify one interaction term with the total source without justification.
4. Derive the $β_n$ from a PSU microphysical action, rather than choosing them to make $T_{kk}<0$.
5. Derive the quadratic perturbation action and test ghost, gradient and strong-coupling conditions.
6. Establish how the finite Q6 Anti-Twin cochain lifts to the continuum fields, if it is to participate in the action.

## 4. Epistemic ledger

- **EXACT_ALGEBRAIC:** closed expression for the interaction radial-null contraction under the stated diagonal ansatz and sign convention.
- **NUMERICALLY_CROSS_CHECKED:** direct symmetric-polynomial evaluation agrees with the closed expression in the audit test cases.
- **CONDITIONAL:** negative sign is algebraically possible for non-proportional temporal/radial eigenvalues and suitable coefficients.
- **OPEN:** bimetric throat solution, PSU origin of coefficients, stability, continuum Q6 lift, and physical realization.

No phantom kinetic term is added. No claim of a PSU wormhole solution is made.

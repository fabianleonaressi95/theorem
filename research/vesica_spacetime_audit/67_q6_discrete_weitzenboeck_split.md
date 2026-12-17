# Independent discrete Weitzenboeck split: first diagnostic

## Purpose

This audit is the first attempt to compare the weighted six-dimensional
cubical Hodge Laplacian with a separately assembled rough covariant
Laplacian and curvature action. Neither term on the right is defined as a
difference from the Hodge operator.

## Three independently constructed operators

1. **Weighted Hodge side.** Reuse the weighted DEC star and assemble
   \(\Delta_1=D_0\delta_0+\delta_1D_1\).
2. **Rough side.** Regard each oriented edge direction \(i\) as a component
   of a sampled one-form. Connect neighbouring parallel \(i\)-edges by
   SO(3) parallel transport between their target vertices. Each pair
   contributes the positive energy
   \[
   \frac{\sqrt{w_e w_f}}{h^2}\|u_f-U_{ef}u_e\|^2.
   \]
   The resulting energy matrix B is positive semidefinite and the
   operator is \(M_1^{-1}B\).
3. **Curvature side.** For each available oriented \((i,j)\)-plaquette,
   compute the logarithm of its holonomy divided by \(h^2\), transport the
   \(j\)-component to the plaquette base, apply \(\Omega_{ji}\), and transport
   the result to the target of the \(i\)-edge. A square-root mass ratio
   makes the block endomorphism self-adjoint in the declared \(M_1\) metric.

All three are transformed to symmetric \(M_1\)-coordinates before comparison.

## Boundary convention

The rough graph uses a Neumann-type omission of missing neighbour pairs.
The curvature action is included only when the corresponding plaquette
exists. This is a declared first choice, not a derivation of the exact
boundary conditions associated with the weighted Hodge Laplacian. The
boundary mismatch is therefore one possible source of a nonzero residual.

## Reproduction

\`\`\`bash
python -m pytest -q tests/test_q6_discrete_weitzenboeck.py
\`\`\`

The CI workflow emits the full Frobenius residuals and symmetry diagnostics
for K1 and K2.

## Epistemic status

- Matrix assembly follows the declared finite-dimensional conventions.
- Rough energy positivity and mass self-adjointness are tested.
- The full split residual is **NUMERIC** and is not assumed to be small.
- A compatible discrete Weitzenboeck identity remains **OPEN**.
- This diagnostic does not establish operator-norm, strong-resolvent,
  Mosco, or spectral convergence.
- No Lorentzian, Spin(1,3), or TEGR conclusion follows.

A large residual is not to be hidden: it indicates that the current
discretizations do not yet constitute a compatible discrete Weitzenboeck
pair.

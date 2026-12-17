# Independent discrete Weitzenboeck split: first diagnostic

## Purpose

This audit compares the weighted six-dimensional cubical Hodge Laplacian
with a separately assembled rough covariant Laplacian and curvature action.
Neither term on the right is defined as a difference from the Hodge operator.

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
   the result to the target of the \(i\)-edge. The block action is
   self-adjoint in the declared \(M_1\) metric.

All three are transformed to symmetric \(M_1\)-coordinates before comparison.

## Boundary convention

The rough graph uses a Neumann-type omission of missing neighbour pairs.
The curvature action is included only when the corresponding plaquette
exists. This is a declared first choice, not a derivation of the exact
boundary conditions associated with the weighted Hodge Laplacian.

## CI reproduction and measured result

The GitHub Actions workflow completed successfully on commit
efa6d79bd8f498606e299540b6b1748a9ef4d3ef.

- Pytest: **3 passed**.
- The independent operator report completed for K1 and K2.
- Symmetry residuals:
  - Hodge: 0 at both levels.
  - Rough: 0 at K1 and \(1.52\times10^{-13}\) at K2.
  - Curvature: \(3.53\times10^{-15}\) at K1 and \(6.46\times10^{-14}\) at K2.
- The rough minimum eigenvalue was positive at both sampled levels:
  \(2.66\times10^{-4}\) (K1) and \(5.32\times10^{-3}\) (K2).

| Quantity | K1 (n=1) | K2 (n=2) |
|---|---:|---:|
| Vertices | 64 | 729 |
| Edges | 192 | 2916 |
| Squares | 240 | 4860 |
| Hodge Frobenius norm | 352.7315 | 5065.7358 |
| Rough plus curvature Frobenius norm | 131.4568 | 3192.3811 |
| Absolute split residual | 222.5847 | 1887.5779 |
| Relative split residual | **0.63103** | **0.37262** |
| Curvature-action Frobenius norm | 0.93984 | 19.86469 |

The relative residual decreases between these two coarse levels, but remains
large. Two levels do not establish an asymptotic rate and cannot be used to
claim convergence or an identity. The observed decrease may reflect scaling
of the operators rather than genuine convergence of the split.

## Interpretation and next mathematical issue

This is a **negative compatibility result** for the current proposed pair:
the independent rough graph stencil plus plaquette curvature action does
not reproduce the weighted cubical Hodge Laplacian at either tested level.

Likely issues to investigate separately are:

- the graph-Neumann boundary treatment versus the boundary conditions
  induced by the weighted cochain adjoints;
- whether the edge-target stalk convention is compatible with the
  chosen discrete rough connection Laplacian;
- the face-basepoint transports and the placement/sign of the
  curvature action;
- the fact that the cubical Hodge star is diagonal DEC-style and may need
  a compatible discrete connection Laplacian rather than a naive graph
  stencil.

Do not tune the curvature term as the Hodge residual. The next revision
must derive the boundary domain and the discrete connection Laplacian
independently, then repeat the comparison on at least three refinement
levels. If necessary, first test the flat-connection case to isolate
boundary/operator mismatch from curvature mismatch.

## Epistemic status

- Matrix assembly follows the declared finite-dimensional conventions.
- Rough energy positivity and mass self-adjointness are tested.
- The full split residual is **NUMERIC** and large.
- The current rough-plus-curvature pair is **NOT COMPATIBLE** with the
  weighted Hodge operator at K1/K2 under the tested conventions.
- A compatible discrete Weitzenboeck identity remains **OPEN**.
- This diagnostic does not establish operator-norm, strong-resolvent,
  Mosco, or spectral convergence.
- No Lorentzian, Spin(1,3), or TEGR conclusion follows.

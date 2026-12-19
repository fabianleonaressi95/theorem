# Six-dimensional continuum Weitzenboeck audit

## Scope

This audit checks the Euclidean bundle-valued Weitzenboeck identity
pointwise for one explicit smooth non-Abelian field pair in six dimensions.
It is separate from the finite cubical Q6 operator: it does not claim that
the current weighted discrete Hodge matrix already has a verified discrete
rough-plus-curvature decomposition.

## Identity and conventions

Let E be the trivial rank-three Euclidean bundle over a domain in R^6, with
a smooth so(3)-connection omega. On R^3-valued components,

\[
D_\mu = \partial_\mu + \omega_\mu,\qquad
\Omega_{\mu\nu}=\partial_\mu\omega_\nu-
\partial_\nu\omega_\mu+[\omega_\mu,\omega_\nu].
\]

For an E-valued one-form alpha=(alpha_i), use

\[
(d_\omega\alpha)_{ij}=D_i\alpha_j-D_j\alpha_i,\qquad
\delta_\omega\alpha=-\sum_jD_j\alpha_j.
\]

The independently compared expressions are

\[
\Delta_\omega\alpha=d_\omega\delta_\omega\alpha+
\delta_\omega d_\omega\alpha
\]

and

\[
(\nabla_\omega^*\nabla_\omega\alpha)_i+
(\mathcal R_\Omega\alpha)_i
=-\sum_jD_jD_j\alpha_i+\sum_j\Omega_{ji}\alpha_j.
\]

The base metric is Euclidean, so its Ricci action vanishes. The bundle
curvature action is shown with the declared conventions. The algebraic
identity follows by expanding the exterior terms and using
[D_j,D_i]=Omega_{ji}; it is not inferred from numerical output.

## Independent numerical assembly

- LHS: exterior derivative and codifferential.
- RHS: rough covariant Laplacian and independently differentiated curvature.
- Smooth spatially varying so(3) connection and six-component
  R^3-valued one-form.
- Nested central differences with inner step h and outer step 0.73h.
- Three fixed interior points; levels n=8,16,32,64.

The curvature action is not defined as the difference of the two operators.

## Reproduction

Run:
python -m pytest -q tests/test_q6_continuum_weitzenboeck.py

The GitHub Actions workflow also emits the JSON refinement report.

## Epistemic status

- Continuum identity: EXACT under the stated Euclidean metric, bundle
  connection, and sign conventions.
- Finite-difference residual and observed order: NUMERIC for this field pair.
- This is a six-dimensional continuum pointwise audit, not the discrete Q6
  cubical/sheaf operator.
- The weighted discrete Q6 Weitzenboeck split remains OPEN until a discrete
  rough operator and curvature action are independently built and compared.
- Operator-norm, strong-resolvent, Mosco, and spectral convergence remain OPEN.
- No Lorentzian, Spin(1,3), or TEGR conclusion follows.

# Q6 smooth twisted Hodge–Weitzenböck consistency audit

## Scope

This is the next local continuum experiment after the smooth Cartan Bianchi
refinement. It uses the same explicit smooth, spatially varying, non-Abelian
\(\mathfrak{so}(3)\) connection and \(\mathbb R^3\)-valued coframe on the
non-periodic Euclidean cube \([0,1]^3\).

It is deliberately described as a **3D local continuum test**. It is not yet
the six-dimensional cubical Q6 operator on \([0,1]^6\), nor does it identify
the finite Q6 binocular sheaf Laplacian with a geometric Hodge Laplacian.

## Twisted differential operators

For an \(\mathbb R^3\)-valued one-form \(\alpha=(\alpha_i)\), with
\(D_i=\partial_i+\omega_i\), define

\[
(d_\omega\alpha)_{ij}=D_i\alpha_j-D_j\alpha_i,
\qquad
\delta_\omega\alpha=-\sum_jD_j\alpha_j,
\]

and

\[
\Delta_\omega\alpha
=d_\omega\delta_\omega\alpha+\delta_\omega d_\omega\alpha.
\]

With Euclidean base metric, the twisted Weitzenböck identity is

\[
(\Delta_\omega\alpha)_i
=-\sum_jD_jD_j\alpha_i
+\sum_j\Omega_{ji}\alpha_j,
\]

where \(\Omega_{ji}=[D_j,D_i]\) is the bundle-curvature action in the
defining representation. The ordinary base Ricci term vanishes in this
Euclidean test. The sign convention is fixed by
\(\Omega_{ji}=\partial_j\omega_i-\partial_i\omega_j+
[\omega_j,\omega_i]\).

## Numerical method

All covariant derivatives are approximated by nested centred differences
with mesh step \(h=1/n\). The Hodge expression and the rough-Laplacian plus
curvature expression are evaluated independently. Three fixed interior
points are sampled at \(n=8,16,32,64\). Nonzero curvature, \(d_\omega\alpha\),
\(\delta_\omega\alpha\), and both Laplacian expressions are required by tests.

## Epistemic status

- Differential-operator definitions and continuum identity: **EXACT mathematical identity** under the stated smoothness, Euclidean metric, and connection conventions.
- Finite-difference residual and observed order: **NUMERIC**, for one explicit field pair and one test one-form.
- General operator-norm / strong-resolvent / Mosco / spectral convergence: **OPEN**.
- A stable FEEC covariant complex is not established; in particular
  \(d_\omega^2\neq0\) for a curved connection.
- Six-dimensional Q6 cubical realization, Lorentzian signature,
  \(\mathrm{Spin}(1,3)\), and TEGR: **OPEN**.

## Reproducibility

Run:

\`\`\`bash
python -m pytest -q tests/test_q6_smooth_weitzenboeck.py
\`\`\`

The CI workflow emits the full JSON report.

# Finite-band Q6 / spherical Dirichlet energy comparison

**Status:** NUMERIC diagnostic for the explicit 64-point map and the unweighted Q6 graph energy. No exact or interval-certified form comparison is claimed.

## 1. Fixed conventions

Use the explicit antipodal map \(\Phi(s)=As/\|As\|\) from `EXPLICIT_SPHERE_SAMPLING.md`, with the 64 sign vectors in lexicographic product order.

Let \(Y_6\in\mathbb C^{64\times49}\) be the evaluation matrix of the orthonormal complex spherical harmonics \(Y_{\ell m}\), \(0\leq\ell\leq6\), normalized in the area measure on the unit sphere. The columns are ordered by increasing \(\ell\), then increasing \(m\).

Let \(L_{Q_6}=6I-A(Q_6)\), with each undirected cube edge counted once in the graph quadratic form. Define

\[
K_6=Y_6^*L_{Q_6}Y_6,
\qquad
D_6=\operatorname{diag}\bigl(\ell(\ell+1)\bigr)_{\ell,m}.
\]

The spherical energy of the harmonic expansion coefficient vector \(c\) is \(c^*D_6c\). The sampled graph energy is \(c^*K_6c\). These conventions fix the overall scale: no factor \(1/64\), \(4\pi/64\), or edge-length weight is inserted.

The constant mode is the first column and is the only null mode of \(D_6\). Restrict both forms to the 48-dimensional coefficient subspace spanned by degrees 1 through 6.

## 2. Numerical result

The companion script `finite_band_energy_audit.py` constructs the sample, graph Laplacian, orthonormal spherical-harmonic evaluation matrix, and generalized eigenproblem using NumPy/SciPy.

The reported double-precision estimates are

\[
\boxed{c_{\rm num}\approx 1.019437455870308\times10^{-3}},
\qquad
\boxed{C_{\rm num}\approx 7.339293734661184}.
\]

These are the smallest and largest computed generalized eigenvalues of \((K_6,D_6)\) on degrees 1--6. The estimated distortion ratio is

\[
\frac{C_{\rm num}}{c_{\rm num}}
\approx 7199.356559235531.
\]

The computed restricted matrix \(K_6\) is positive definite in floating-point arithmetic; its smallest ordinary eigenvalue is approximately \(1.42103788085286\times10^{-2}\). The evaluation matrix has numerical rank 49.

Thus the numerical experiment supports a finite-dimensional inequality of the form

\[
c_{\rm num}\,c^*D_6c
\lesssim c^*K_6c
\lesssim C_{\rm num}\,c^*D_6c,
\]

for coefficient vectors with no degree-zero component. The constants above are diagnostics, not certified inequalities: rounding error and eigenvalue residuals have not been enclosed.

## 3. Interpretation and limitations

1. **Finite-band only.** This compares two forms on the fixed 48-dimensional bandlimited mean-zero space. It is not a continuum limit and does not establish Mosco convergence.
2. **Poor energy distortion.** The ratio near 7199 is large. Full rank and strict positivity do not imply a well-conditioned or geometrically faithful energy transfer.
3. **Sampling weights not yet optimized.** The calculation uses the unweighted graph Laplacian exactly as specified. It does not construct positive quadrature weights, nor optimize edge conductances or vertex masses.
4. **No adjacency isometry.** The explicit sphere map has nonconstant spherical edge lengths; this audit does not replace the combinatorial graph energy by a geodesic or chordal edge energy.
5. **No Green--Kubo transfer.** A comparison of these static forms does not identify the full dynamical generator or prove convergence of current correlations/resolvents.

## 4. Next certification tasks

- Re-run the generalized eigenproblem with higher precision and residual bounds.
- Produce rigorous lower and upper enclosures for the extremal generalized eigenvalues, for example by interval Cholesky/eigenvalue bounds or certified inertia tests for \(K_6-\lambda D_6\).
- Specify a positive quadrature/vertex-mass scheme and a compatible weighted graph Dirichlet form; compare it separately with the unweighted baseline.
- Investigate whether a symmetry-restricted subspace or a redesigned 64-point map reduces the distortion.
- Only after a family of refining discretizations is defined should a Mosco liminf/recovery argument be attempted.

## 5. Epistemic ledger

- **EXACT / VALIDATED INTERVAL:** 64-point antipodal sampling and rank 49 through degree six, as recorded in the existing certificate.
- **NUMERIC:** generalized eigenvalue estimates, positive definiteness diagnostic, and distortion ratio in this file.
- **OPEN:** rigorous enclosures for \(c,C\), optimized positive weights, stable energy equivalence, Mosco convergence, and Green--Kubo resolvent convergence.

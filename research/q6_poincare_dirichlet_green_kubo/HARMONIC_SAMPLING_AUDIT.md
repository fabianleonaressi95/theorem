# Spherical-harmonic sampling audit for the 64-point Q6 map

**Status:** EXACT DIMENSION BOUND + NUMERIC RANK/CONDITIONING AUDIT. The antipodal rank bound is exact. Reported singular values and numerical ranks are floating-point diagnostics, not exact certificates.

## 1. Sampling matrix

Use the explicit map \(\Phi(s)=As/\|As\|\) from EXPLICIT_SPHERE_SAMPLING.md. For a bandlimit \(N\), let

\[
\mathcal H_{\le N}(S^2)
=\bigoplus_{\ell=0}^{N}\mathcal H_\ell,
\qquad
\dim\mathcal H_{\le N}=(N+1)^2.
\]

Choose the standard orthonormal complex spherical harmonics \(Y_{\ell m}\). Define the evaluation matrix

\[
\mathsf Y_N(s,(\ell,m))=Y_{\ell m}(\Phi(s)),
\qquad 0\le\ell\le N,\ -\ell\le m\le\ell.
\]

Its size is \(64\times(N+1)^2\).

## 2. Exact rank obstruction at bandlimit seven

The sample is antipodal: \(\Phi(-s)=-\Phi(s)\). Spherical harmonics satisfy

\[
Y_{\ell m}(-x)=(-1)^\ell Y_{\ell m}(x).
\]

There are 32 antipodal sample pairs. After replacing the two rows in each pair by their sum and difference, the evaluation matrix separates into even and odd harmonic blocks.

For \(N=7\), the even-degree subspace has dimension

\[
1+5+9+13=28,
\]

and the odd-degree subspace has dimension

\[
3+7+11+15=36.
\]

Each block has at most 32 independent pair rows. Hence

\[
\boxed{\operatorname{rank}\mathsf Y_7\le 28+32=60<64.}
\]

This is an exact obstruction: no choice of the 32 antipodal axes can make this antipodal 64-point set unisolvent for all spherical harmonics through degree seven. At least four independent odd-bandlimited modes are invisible to the samples.

For \(N=6\), the even and odd dimensions are respectively 28 and 21, both no greater than 32. The antipodal argument therefore gives no rank obstruction: full rank 49 is possible, but must be checked for the chosen points.

## 3. Numerical audit for the explicit integer map

A floating-point evaluation using SciPy's orthonormal spherical harmonics and an SVD gives:

| Bandlimit N | Matrix size | Numerical rank | Condition number |
|---:|---:|---:|---:|
| 0 | 64 × 1 | 1 | 1.00 |
| 1 | 64 × 4 | 4 | 1.45 |
| 2 | 64 × 9 | 9 | 2.17 |
| 3 | 64 × 16 | 16 | 3.51 |
| 4 | 64 × 25 | 25 | 7.02 |
| 5 | 64 × 36 | 36 | 19.36 |
| 6 | 64 × 49 | 49 | 75.86 |
| 7 | 64 × 64 | 60 | rank-deficient |

At \(N=7\), the parity blocks evaluated on one representative from each antipodal pair have sizes \(32\times28\) (even) and \(32\times36\) (odd). Their numerical ranks are 28 and 32, respectively. Their respective condition numbers are approximately 75.86 and 45.15.

The numerical rank at \(N=7\) attains the exact upper bound 60. This supports, but does not replace, an exact rank certificate for the chosen algebraic sample.

## 4. Interpretation

The 64-point map can numerically sample the 49-dimensional harmonic space through degree six, although its condition number is already about 76 in the stated unweighted orthonormal basis. It cannot sample the full 64-dimensional degree-seven space because of the exact antipodal parity obstruction.

This gives a concrete finite-dimensional target for further work:

- prove exact rank 49 for \(\mathsf Y_6\), preferably by an exact algebraic representation of the sample coordinates and harmonic evaluations;
- construct stable positive weights and estimate the weighted Gram matrix;
- compare the pulled-back Q6 graph form with the spherical Dirichlet form on \(\mathcal H_{\le6}\).

Even a successful finite-dimensional comparison would not prove continuum convergence. A Mosco theorem still requires a refining family of discretizations.

## 5. Reproducibility and epistemic status

The numerical calculation uses the exact integer matrix defining the sample, normalizes its 64 images, evaluates \(Y_{\ell m}\), and computes singular values. The reported rank threshold is the usual floating-point SVD threshold \(\sigma_{\max}\max(m,n)\epsilon_{\rm machine}\).

- **PROVED / EXACT:** parity decomposition and the rank upper bound \(\operatorname{rank}\mathsf Y_7\le60\).
- **NUMERIC:** ranks and condition numbers in the table for the displayed sample.
- **OPEN:** exact rank certificate at \(N=6\), exact algebraic condition estimates, weighted quadrature, energy consistency, and continuum/Mosco convergence.

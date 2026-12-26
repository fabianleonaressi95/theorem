# Spherical-harmonic sampling audit for the 64-point Q6 map

**Status:** EXACT PARITY OBSTRUCTION at degree seven; VALIDATED INTERVAL CERTIFICATE of rank 49 at degree six; floating-point conditioning diagnostics.

## 1. Sampling matrix

Use the explicit map \(\Phi(s)=As/\|As\|\) from EXPLICIT_SPHERE_SAMPLING.md. For a bandlimit \(N\), let

\[
\mathcal H_{\le N}(S^2)
=\bigoplus_{\ell=0}^{N}\mathcal H_\ell,
\qquad
\dim\mathcal H_{\le N}=(N+1)^2.
\]

Choose a basis of spherical harmonics \(Y_{\ell m}\). The evaluation matrix is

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

This is an exact obstruction: no choice of the 32 antipodal axes can make this antipodal 64-point set unisolvent for all spherical harmonics through degree seven.

For \(N=6\), the even and odd dimensions are respectively 28 and 21, both no greater than 32. The parity argument permits full rank 49.

## 3. Validated rank certificate at degree six

The file sphere_harmonic_rank_certificate.py constructs, over \(\mathbb Q\), homogeneous harmonic polynomial bases of degrees \(0,\ldots,6\), with dimensions

\[
1+3+5+7+9+11+13=49.
\]

For each of the first 49 sign vectors in lexicographic order, it evaluates each degree-\(\ell\) polynomial \(H_\ell\) at \(v=As\) and divides by \(\|v\|^\ell\). This is the actual restriction to the normalized sphere point \(\Phi(s)\), not an unnormalized proxy.

The resulting \(49\times49\) evaluation minor is computed with validated interval arithmetic at 80 decimal digits. Its determinant is enclosed in the strictly negative interval

\[
\begin{aligned}
-2.5944357194044601878339315867178979882622460008156\cdot10^{-10}
&<\det M\\
&<-2.5944357194044601878339315867178979882622082074522\cdot10^{-10}.
\end{aligned}
\]

The interval excludes zero. Therefore the minor is nonsingular and

\[
\boxed{\operatorname{rank}\mathsf Y_6=49.}
\]

This certifies injective sampling of the complete 49-dimensional spherical-harmonic space through degree six by the chosen 64 points.

**Normalization caveat.** One must not infer the rank of the mixed-degree spherical evaluation matrix merely from the integer matrix \(H_\ell(As)\): normalization contributes the degree-dependent factor \(\|As\|^{-\ell}\). The certificate script includes these factors explicitly and encloses the determinant of the normalized evaluation matrix.

## 4. Numerical conditioning audit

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

At \(N=7\), the parity blocks evaluated on one representative from each antipodal pair have sizes \(32\times28\) (even) and \(32\times36\) (odd). Their numerical ranks are 28 and 32, respectively.

The degree-six matrix is full rank but moderately ill-conditioned in the stated unweighted orthonormal basis. Full rank alone is not a stable sampling inequality.

## 5. Interpretation and next mathematical step

The finite sampling problem is now settled through degree six:

- 64 points on \(S^2\), organized into 32 antipodal pairs;
- exact/validated rank 49 on \(\mathcal H_{\le6}(S^2)\);
- exact parity obstruction to full rank at degree seven.

The next step is not to claim a continuum limit. It is to construct positive sampling weights and compare the two finite-dimensional quadratic forms:

\[
K_6=Y_6^*L_{Q_6}Y_6,
\qquad
D_6=\operatorname{diag}\bigl(\ell(\ell+1)\bigr)_{0\le\ell\le6},
\]

with the appropriate basis and normalization matrices included. One must estimate the generalized eigenvalues or prove two-sided form bounds. Only then is there a finite-band energy comparison.

A Mosco theorem still requires a refining family of discretizations, liminf and recovery sequences, and compatible measures/interpolation maps.

## 6. Reproducibility and epistemic status

- **PROVED / EXACT:** antipodal parity decomposition and \(\operatorname{rank}\mathsf Y_7\le60\).
- **VALIDATED INTERVAL CERTIFICATE:** \(\operatorname{rank}\mathsf Y_6=49\), by a nonzero determinant enclosure for a \(49\times49\) minor of the normalized spherical evaluation matrix.
- **NUMERIC:** SVD condition numbers in the table.
- **OPEN:** stable positive quadrature weights, finite-band Dirichlet form comparison, Mosco convergence, and Green–Kubo resolvent convergence.

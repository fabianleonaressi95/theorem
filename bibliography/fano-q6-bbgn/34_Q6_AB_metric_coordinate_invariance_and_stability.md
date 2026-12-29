# Q6 A/B — coordinate invariance and metric-stability audit

**Status:** the coordinate-invariance statement below is **PROVED** (finite-dimensional linear algebra). The persistence of the observed A/B ordering in an explicit nontrivial perturbation radius remains **OPEN**. Baseline eigenvalues remain **NUMERIC**; cohomology in dossier 32 remains **EXACT_CERTIFICATE**.

## 1. Distinguish a coordinate change from a metric change

For a simplex \(\sigma\), let \(B_\sigma\) be the full-column-rank ambient basis matrix used in dossier 33 and let
\[
G_\sigma=B_\sigma^T B_\sigma.
\]
Choose an orthonormal basis \(Q_\sigma\) of the same Euclidean stalk and write the thin QR factorization
\[
B_\sigma=Q_\sigma R_\sigma,
\qquad Q_\sigma^TQ_\sigma=I,
\]
where \(R_\sigma\) is invertible. Thus \(G_\sigma=R_\sigma^T R_\sigma\).

If \(D_{\sigma\tau}\) is the restriction/coboundary block in the \(B\)-coordinates, its block in the orthonormal \(Q\)-coordinates is
\[
\widetilde D_{\sigma\tau}
=R_\tau D_{\sigma\tau}R_\sigma^{-1}.
\]
This is a change of coordinates by an isometry, not a new inner product. On each cochain degree, the block diagonal coordinate map \(R_k\) carries the Gram inner product to the identity inner product. Consequently the Hodge Laplacians in the two coordinate systems are conjugate:
\[
\widetilde\Delta_k=R_k\Delta_kR_k^{-1}.
\]
Their eigenvalues, multiplicities, and harmonic dimensions are therefore exactly identical (up to floating-point error in a numerical implementation).

**Important:** replacing every \(G_\sigma\) by \(I\) while leaving the original matrices \(D_{\sigma\tau}\) unchanged is *not* orthonormalization. It changes the stalk metrics and defines a different spectral problem. Such a result must be labelled as a separate metric experiment.

## 2. Baseline separation to be stress-tested

From dossier 33, the first positive eigenvalues are numerical:
- degree 1: A = 0.1086021039, B = 0.1611414899; gap B−A = 0.0525393860;
- degree 2: A = 0.0519558416, B = 0.0805804082; gap B−A = 0.0286245666.

These positive gaps and continuity of eigenvalues for finite-dimensional positive-definite metric families imply that the ordering persists in some sufficiently small neighborhood of the baseline metrics. This is an existence statement only: it does **not** provide a quantified perturbation radius.

## 3. Controlled perturbation family

A reproducible next experiment should perturb the ambient Euclidean metric by a symmetric positive-definite matrix
\[
H(\varepsilon)=I+\varepsilon S,
\]
where \(S=S^T\), \(\|S\|_2\leq1\), and \(|\varepsilon|<1\). The induced stalk Gram matrices become
\[
G_\sigma(\varepsilon)=B_\sigma^T H(\varepsilon)B_\sigma.
\]
They remain positive definite for \(|\varepsilon|<1\). For each perturbation, rebuild the generalized symmetric Hodge eigenproblem and record:
1. the first positive eigenvalues in degrees 1 and 2;
2. the A/B signed gaps;
3. the smallest eigenvalue of each perturbed stalk Gram matrix (conditioning);
4. numerical residual norms for the generalized eigenpairs.

Use several fixed, explicitly recorded symmetric directions \(S\), both signs of \(\varepsilon\), and a bisection search for any observed gap closure. A finite grid is evidence, not a proof of uniform stability over all \(S\).

## 4. What is and is not concluded

- **PROVED:** orthonormalizing local bases while transforming all restriction blocks is an isometric coordinate change and cannot alter the spectrum.
- **NUMERIC:** the baseline spectra in dossier 33 distinguish A and B in degrees 1 and 2.
- **CONDITIONAL:** by continuity, the baseline ordering persists for sufficiently small perturbations along any fixed continuous positive-definite metric path.
- **OPEN:** a quantitative, direction-uniform perturbation radius; stability under a broad class of independently perturbed stalk metrics; canonical BBGN/Fano interpretation; any neural-network advantage.

The exact Betti numbers in dossier 32 are metric-independent and remain the stronger established A/B distinction.

# Zernike–Hodge bridge: exact Galerkin stiffness on the stereographic hemisphere

**Date:** 2026-12-15  
**Status:** EXACT_CERTIFICATE for the finite stiffness entries and algebraic identities in the audit. Spectral convergence, full-sphere gluing and Q6 transfer remain OPEN.

## 1. Geometry and weak Laplacian

In inverse stereographic coordinates the hemisphere metric is
[
g=\Omega^2(du^2+dv^2),\qquad \Omega=\frac2{1+r^2}.
]
In dimension two, the scalar Dirichlet energy is conformally invariant:
[
\int_D |\nabla_g f|_g^2\,dA_g
=\int_D |\nabla f|^2\,du\,dv.
]
Use the angularly normalized complex Zernike modes
[
\Phi_n^m=\frac1{\sqrt{2\pi}}R_n^{|m|}(r)e^{im\theta}.
]
The mass matrix is the weighted Gram matrix from the companion audit, while the stiffness matrix is
[
A_{(n,m),(n',m')}=
\int_D \overline{\nabla\Phi_n^m}\cdot\nabla\Phi_{n'}^{m'}\,du\,dv.
]
Angular integration forces \(m=m'\). For a fixed angular frequency,
[
A^{(m)}_{nn'}=
\int_0^1\left[
r(R_n^{|m|})'(R_{n'}^{|m|})'
+\frac{m^2}{r}R_n^{|m|}R_{n'}^{|m|}
\right]dr.
]
Since the radial polynomials have rational coefficients, every finite stiffness entry is rational.

## 2. Exact coefficient formula

Write \(R_n^{|m|}(r)=\sum_p c_p r^p\) and
\(R_{n'}^{|m|}(r)=\sum_q d_q r^q\). Then
[
A^{(m)}_{nn'}=
\sum_{p,q:p+q>0}c_pd_q\frac{pq+m^2}{p+q}.
]
The implementation uses only Python's `Fraction` arithmetic. The mass matrix remains in \(\mathbb Q+\mathbb Q\log2\), so the finite Galerkin problem is the exact generalized pencil
[
A c=\lambda Gc,
]
not the ordinary eigenproblem for \(A\).

## 3. First axisymmetric block

For \(m=0\), degrees \(0,2\), the exact matrices are
[
A=\begin{pmatrix}0&0\\0&4\end{pmatrix},\qquad
G=\begin{pmatrix}
1&4\log2-3\\
4\log2-3&17-24\log2
\end{pmatrix}.
]
The generalized eigenvalues are
[
\lambda_0=0,\qquad
\lambda_1=\frac{4}{(17-24\log2)-(4\log2-3)^2}
=\frac1{2(1-2\log^2 2)}.
]
This is a finite-dimensional Ritz value, not an exact eigenvalue of the hemisphere Laplacian. In particular, it must not be presented as the spherical value \(\ell(\ell+1)\).

## 4. Boundary-condition meaning

The bilinear form above, with no boundary constraint imposed on the trial functions, is the weak form for the **Neumann Laplacian on the hemisphere**. The constant mode is in its kernel. A Dirichlet hemisphere problem would require a trial space with zero trace on the equator, which the unmodified Zernike modes do not provide.

For the full sphere, north/south gluing imposes parity/transition conditions across the equator. The Neumann and Dirichlet hemisphere spectra correspond to different reflection parities; neither is silently interchangeable with the full-sphere problem. The current finite calculation does not implement that gluing.

## 5. Hodge interpretation

The mass matrix defines the scalar (L^2) inner product. The stiffness matrix is the quadratic form of \(d^*d\) on functions. In a finite Galerkin complex, adjoints must be formed using the mass matrices on the relevant form degrees. This is the correct point at which the Leibniz differential and Hodge adjoint can be coupled; a matrix transpose alone is not automatically the metric adjoint.

## 6. Open obligations

1. Build compatible mass matrices for 1-forms and 2-forms, then verify discrete adjoint identities.
2. Enforce equatorial parity or construct the second stereographic chart and transition maps.
3. Prove density/convergence of the chosen nested trial spaces in the relevant Neumann/Dirichlet form domains and quantify Ritz convergence.
4. Compare the resulting spectrum to \(\ell(\ell+1)\) only after the boundary/gluing choice is fixed.
5. Construct a chain map into Q6 and test Hodge compatibility, including the \(64=1+7+7+49\) decomposition.

The audit proves finite matrix identities; it does not certify these analytic or Q6-level steps.

## 7. Reproduction

```bash
python3 research/audits/audit_zernike_galerkin_stiffness.py
python3 -m pytest tests/test_zernike_galerkin_stiffness.py
```

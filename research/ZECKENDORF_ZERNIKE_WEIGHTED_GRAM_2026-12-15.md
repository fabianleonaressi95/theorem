# Weighted Zernike Gram matrix for the stereographic hemisphere

**Date:** 2026-12-15  
**Status:** EXACT_CERTIFICATE for the finite moment/Gram identities in the accompanying audit; full-sphere spectral equivalence and Q6 transfer remain OPEN.

## 1. Correct measure

For inverse stereographic coordinates
[
(X,Y,Z)=\left(\frac{2u}{s},\frac{2v}{s},\frac{1-u^2-v^2}{s}\right),
\qquad s=1+u^2+v^2,
]
the unit disk maps to the closed northern hemisphere and
[
dA_{S^2}=\frac4{s^2}\,du\,dv
=\frac4{(1+r^2)^2}r\,dr\,d\theta.
]
Thus ordinary Zernike orthogonality for flat disk measure is not the spherical-hemisphere inner product.

## 2. Basis and Gram matrix

Use complex angular modes with unit angular norm:
[
\Phi_n^m(r,\theta)=\frac1{\sqrt{2\pi}}R_n^{|m|}(r)e^{im\theta},
\quad |m|\le n,\quad n-|m|\text{ even}.
]
Then
[
G_{(n,m),(n',m')}=
\int_{D}\overline{\Phi_n^m}\Phi_{n'}^{m'}\,
\frac4{(1+r^2)^2}\,du\,dv.
]
Angular integration gives the exact selection rule
[
G_{(n,m),(n',m')}=0\quad\text{if }m\ne m'.
]
For equal angular frequency,
[
G_{(n,m),(n',m)}=
4\int_0^1R_n^{|m|}(r)R_{n'}^{|m|}(r)
\frac{r}{(1+r^2)^2}\,dr.
]
This is a block-diagonal-by-angular-frequency Gram matrix, not generally diagonal in radial degree.

## 3. Exact moments in Q + Q log(2)

Every product of radial Zernike polynomials is a polynomial in even powers of \(r\), because admissible \(n,n'\) for fixed \(m\) have the same parity. Define
[
M_p=4\int_0^1\frac{r^{2p+1}}{(1+r^2)^2}\,dr
=2\int_0^1\frac{t^p}{(1+t)^2}\,dt.
]
For \(p=0\), \(M_0=1\). For \(p\ge1\), integration by parts gives
[
M_p=2pJ_{p-1}-1,\qquad
J_q=\int_0^1\frac{t^q}{1+t}\,dt.
]
The exact recurrence is
[
J_0=\log2,\qquad J_q=\frac1q-J_{q-1}\quad(q\ge1).
]
Therefore every finite Gram entry lies exactly in
[
\mathbb Q+\mathbb Q\log2.
]
The audit represents each entry as a pair \((a,b)\), meaning \(a+b\log2\), without floating-point quadrature.

## 4. Small exact example

For \(m=0\), the first two radial polynomials are
\[
R_0^0=1,\qquad R_2^0=2r^2-1.
\]
With the angular normalization above, the degree \(0,2\) Gram block is
[
G^{(m=0)}_{0,2}=
\begin{pmatrix}
1 & 4\log2-3\\
4\log2-3 & 17-24\log2
\end{pmatrix}.
]
The off-diagonal entry is nonzero. This explicitly demonstrates why flat-disk orthogonality cannot be reused unchanged for the spherical area measure.

## 5. Relation to Leibniz and Hodge

- Leibniz remains the graded derivation rule for the exterior derivative.
- The weighted Gram matrix supplies the metric inner product needed to form adjoints and codifferentials in a finite Galerkin model.
- A projected Laplace–Beltrami matrix must be formed with the same weighted Gram matrix. In a non-orthonormal basis, the generalized eigenproblem has the form \(A c=\lambda G c\), not simply \(A c=\lambda c\).
- The two-dimensional Hodge star on one-forms is conformally invariant, but the inner product on functions and the star on zero-/two-forms retain the conformal weight.

## 6. Open work

1. Prove positive definiteness of each finite Gram block analytically (it follows from positivity of the weight and linear independence, but the finite implementation should also test it numerically with controlled precision).
2. Construct the Galerkin stiffness matrix for the spherical Laplacian and solve the generalized eigenproblem.
3. Compare its convergent spectrum with \(\ell(\ell+1)\) for the nonnegative operator \(-\Delta_{S^2}\), accounting for hemisphere boundary conditions. A hemisphere alone does not have the full-sphere spectrum without a specified gluing/parity condition.
4. Build the second stereographic chart and transition functions.
5. Only after these steps, define a chain map to Q6 and test Hodge compatibility and the \(64=1+7+7+49\) sector split.

No claim is made that the weighted Zernike Gram matrix is diagonal, that hemisphere eigenvalues already equal the full-sphere spectrum, or that a Fibonacci-coded mode has a new physical interpretation.

## 7. Reproduction

```bash
python3 research/audits/audit_weighted_zernike_gram.py
```
Only the Python standard library is required.

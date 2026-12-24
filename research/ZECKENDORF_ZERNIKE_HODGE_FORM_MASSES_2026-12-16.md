# Zernike–Hodge bridge: exact mass matrices in form degrees 0, 1 and 2

**Date:** 2026-12-16  
**Status:** EXACT_CERTIFICATE for the finite component-basis mass identities and the coordinate Hodge-star identities below. A compatible finite de Rham complex and its Q6 transfer remain OPEN.

## 1. Stereographic conformal metric

On the unit disk chart,
[
g=\Omega^2(du^2+dv^2),\qquad \Omega=\frac2{1+r^2},
\qquad dA_g=\Omega^2\,du\,dv.
]
Use the angularly normalized complex Zernike functions
\(\Phi_n^m=R_n^{|m|}(r)e^{im\theta}/\sqrt{2\pi}\).

## 2. Three metric mass matrices

### Degree 0

[
G^{(0)}_{ij}=\int_D\overline{\Phi_i}\Phi_j\,\Omega^2\,du\,dv.
]
These are the spherical weighted Gram entries already certified in
`audit_weighted_zernike_gram.py`, lying in \(\mathbb Q+\mathbb Q\log2\).

### Degree 1

Represent componentwise one-forms by \(\Phi_i du\) and \(\Phi_i dv\). Since
\(g^{ab}=\Omega^{-2}\delta^{ab}\), the conformal factors cancel:
[
\langle f_a dx^a,h_b dx^b\rangle_{L^2\Lambda^1}
=\int_D(\bar f_u h_u+\bar f_v h_v)\,du\,dv.
]
Thus the two component blocks are identical flat-disk Zernike Gram matrices and the cross-component blocks vanish. With the chosen angular normalization,
[
G^{(1)}_{(a,n,m),(b,n',m')}=
\delta_{ab}\delta_{mm'}\delta_{nn'}\frac1{2(n+1)}.
]
This orthogonality is exact for admissible Zernike indices.

### Degree 2

Represent two-forms by \(\Phi_i du\wedge dv\). Their squared norm is
\(\Omega^{-4}|f|^2\), so after multiplying by area the weight is
\(\Omega^{-2}=(1+r^2)^2/4\):
[
G^{(2)}_{ij}=\int_D\bar\Phi_i\Phi_j\frac{(1+r^2)^2}{4}\,du\,dv.
]
All entries are rational. Angular frequencies decouple; radial blocks need not be diagonal.

## 3. Hodge star

For the orientation \(du\wedge dv\),
[
*1=\Omega^2du\wedge dv,\quad
*du=dv,\quad *dv=-du,\quad
*(fdu\wedge dv)=f\Omega^{-2}.
]
Consequently \(*^2=(-1)^{k(2-k)}\) on degree \(k\): it is +1 on 0- and 2-forms and -1 on 1-forms. The one-form star is represented exactly by the constant matrix
[
\begin{pmatrix}0&-1\\1&0\end{pmatrix}
]
in the ordered component basis \((du,dv)\), and is an isometry for the degree-1 mass matrix.

**Important closure obstruction:** multiplication by \(\Omega^2=4/(1+r^2)^2\) or \(\Omega^{-2}=(1+r^2)^2/4\) does not generally preserve a finite polynomial Zernike span. Thus the scalar and two-form Hodge-star maps are not automatically finite matrices in the same truncated basis. A projected star requires an explicitly declared target space and projection/Gram solve.

## 4. What is and is not certified

The script certifies exact finite mass entries, symmetry/orthogonality and the one-form Hodge-star algebra. It does **not** yet certify:
- a finite subcomplex closed under exterior derivative;
- exact discrete adjoint identities for \(d^*\);
- a commuting projection or discrete Hodge decomposition;
- north/south chart gluing;
- a chain map into Q6 or preservation of \(64=1+7+7+49\).

The next mathematically clean step is to choose nested scalar/one-form/two-form trial spaces and construct the derivative matrices between them, then define adjoints from all three mass matrices. This will expose any failure of closure instead of hiding it.

## 5. Reproduction

```bash
python3 research/audits/audit_zernike_form_mass_matrices.py
python3 -m pytest tests/test_zernike_form_mass_matrices.py
```

# Stereographic Zernike–sphere–Hodge interface

**Date:** 2026-12-15  
**Status:** EXACT_CERTIFICATE for the pullback-metric identities checked at rational points; the global spectral and Q6 bridges remain OPEN.

## 1. Stereographic chart and its domain

Use inverse stereographic coordinates
[
X=\frac{2u}{1+u^2+v^2},\quad
Y=\frac{2v}{1+u^2+v^2},\quad
Z=\frac{1-u^2-v^2}{1+u^2+v^2}.
]
This maps the entire plane \(\mathbb R^2\) to \(S^2\) minus one pole. The unit disk \(u^2+v^2\le1\), which is the natural Zernike domain, maps only to a closed hemisphere. Therefore a single unit-disk Zernike chart does **not** cover the full sphere. A full-sphere construction needs a second chart, a specified extension beyond the unit disk, or explicit gluing data across the equator.

## 2. Pullback metric

Writing \(s=1+u^2+v^2\), direct differentiation gives
[
\partial_u\Phi\cdot\partial_u\Phi
=\partial_v\Phi\cdot\partial_v\Phi=\frac4{s^2},
\qquad
\partial_u\Phi\cdot\partial_v\Phi=0.
]
Thus
[
g=\frac4{s^2}(du^2+dv^2),\qquad
dA_{S^2}=\frac4{s^2}\,du\,dv.
]
The accompanying audit differentiates the rational embedding and checks these metric identities with exact fractions at rational sample points.

## 3. Laplace–Beltrami operator

For a two-dimensional conformal metric \(g=\Omega^2(du^2+dv^2)\),
[
\Delta_g f=\frac1{\sqrt{|g|}}\partial_i
(\sqrt{|g|}g^{ij}\partial_jf)
=\Omega^{-2}(\partial_u^2+\partial_v^2)f.
]
Here \(\Omega=2/s\), hence
[
\boxed{\Delta_{S^2}=\frac{s^2}{4}\Delta_{\mathbb R^2}.}
]
This formula uses the convention \(\Delta=\operatorname{div}\nabla\), whose nonconstant spherical-harmonic eigenvalues are negative. The audit checks the exact conformal prefactor; it does not claim to diagonalize this operator in a finite Zernike truncation.

## 4. Hodge star in dimension two

With orientation \(du\wedge dv\), the Hodge star on one-forms is
[
*_gdu=dv,\qquad *_gdv=-du.
]
The conformal scale cancels in degree one. Consequently, on one-forms in two dimensions, the star operator is conformally invariant. The script checks \(*^2=-1\) on one-forms. The codifferential still depends on the metric through the Hodge star on the other degrees and the chosen sign convention.

## 5. Consequences for the four-way bridge

- **Zeckendorf:** continues to label the admissible Zernike modes by the rank map in the first prototype.
- **Zernike:** supplies an orthogonal basis on the unit disk with Euclidean disk measure. The spherical area measure is instead \(4s^{-2}du\,dv\); the two inner products are not identical.
- **Leibniz:** the exterior derivative remains a graded derivation, \(d(\alpha\wedge\beta)=d\alpha\wedge\beta+(-1)^p\alpha\wedge d\beta\).
- **Hodge:** the metric-dependent star and codifferential must be built using the pulled-back spherical metric, not the flat-disk star.

A correct spectral bridge must therefore use the weighted spherical inner product or explicitly include the weight/Jacobian in its Gram matrix. Treating ordinary disk orthogonality as spherical orthogonality would be incorrect.

## 6. Open theorem obligations

1. Construct the weighted Gram matrix of a finite Zernike family for the spherical area measure.
2. Compute the projected matrix of \(\Delta_{S^2}\), with convergence/error bounds as the truncation grows.
3. Build a second chart and transition/gluing map to cover the other hemisphere.
4. Compare the resulting modes with spherical harmonics and prove or disprove an intertwining relation.
5. Only then define a chain map to Q6 cochains and test compatibility with its cellular Hodge Laplacians and the sector split \(64=1+7+7+49\).

No claim is made that the Fibonacci coding creates a new spectrum, that the Zernike basis is already a spherical-harmonic basis, or that a Q6/physical correspondence has been established.

## 7. Reproduction

```bash
python3 research/audits/audit_stereographic_zernike_hodge.py
```
The script uses only the Python standard library and exact rational arithmetic.

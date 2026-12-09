# Exact audit of the Vesica–Liouville coefficient origins

**Date:** 4 December 2026  
**Status:** exact finite-count and P1 obstruction audit. The coefficients are not yet geometrically derived.

## 1. Question

The proposed response is
\[
f(x)=\frac12+\frac{x}{120}+\frac{x^2}{240}.
\]
The exact interpolation data are
\[
f(0)=\frac12,\qquad f(4)=\frac35,\qquad f(6)=\frac7{10}.
\]
These three values uniquely determine a quadratic polynomial. Solving
\[
a=\frac12,\quad 4b+16c=\frac1{10},\quad
6b+36c=\frac15
\]
gives
\[
(a,b,c)=\left(\frac12,\frac1{120},\frac1{240}\right).
\]
This proves the interpolation coefficients, not their geometric origin.

## 2. The two exact counts

For a regular dodecahedron, \(V=20\), \(E=30\), \(F=12\), and every face has five edges. A flag is a vertex-edge-face incidence. Each edge has two endpoints and belongs to two faces, so there are four flags per edge:
\[
N_{\rm flag}=4E=120.
\]
For the six-cube, a square face is specified by choosing two free coordinate directions and fixing the other four coordinates:
\[
N_{Q_6,2}=\binom62 2^4=240.
\]
Hence
\[
N_{Q_6,2}=2N_{\rm flag}.
\]
Both counts are exact. But cardinality alone supplies no incidence map, no bijection after a two-sheet quotient, and no operator whose matrix elements equal \(1/120\) or \(1/240\). In particular, the relation \(240=2\cdot120\) is presently a count identity, not a theorem identifying Q6 squares with doubled dodecahedral flags.

## 3. Exact obstruction from the canonical paired-triangle P1 operator

The T098 paired equilateral-triangle P1 space has six nodal degrees of freedom. With consistent mass and stiffness matrices, its mass-self-adjoint generalized operator has
\[
\operatorname{spec}(L_h)=
\{0,0,24/r^2,24/r^2,24/r^2,24/r^2\}.
\]
Under the already declared dimensionless normalization \(X_h=(r^2/6)L_h\),
\[
\boxed{\operatorname{spec}(X_h)=\{0,0,4,4,4,4\}.}
\]
Thus this operator has no eigenvalue 6. Applying the polynomial to its actual spectrum yields only
\[
\operatorname{spec}(f(X_h))=
\left\{\frac12,\frac35\right\}.
\]
The value \(7/10\) is not sampled by this P1 model.

There is also a direct covariance obstruction. For a P1 scalar field on one triangle, \(\nabla u_h\) is constant on the cell. Any cell density depending only on that constant gradient is spatially constant, so its spatial Hessian vanishes. The T068/T070 barycentric correction
\[
\frac12 D^2\rho(b):\Sigma
\]
is therefore exactly zero for this restricted density. The established covariance identity cannot add the missing eigenvalue 6 to this P1 baseline without additional field dependence or higher-order degrees of freedom.

## 4. What a genuine derivation must add

A valid derivation of the two denominators needs more than the matching counts. At least one of the following must be constructed from existing geometry, not fitted to the desired polynomial:

1. an explicit incidence/quotient map from oriented dodecahedral flags to Q6 square data, with stabilizers and multiplicities stated;
2. a self-adjoint operator on the resulting flag/square cochain space, with a proved spectral reduction containing the nodes \(0,4,6\);
3. a normalized moment or transfer operator whose first two nonconstant coefficients are exactly \(1/120\) and \(1/240\);
4. a compatible two-sheet action and a proof that the normalization is preserved by the Liouville density.

The P1 baseline shows why the extra structure is necessary: its exact geometry and gradient energy alone do not produce the third spectral node. A cross-sheet coupling or higher-order field space would be a new model component and must be justified independently.

## 5. Reproducibility

Run:
\[
\texttt{python scripts/audit\_vesica\_liouville\_coefficient\_origin.py}
\]
and
\[
\texttt{python -m pytest -q tests/test\_vesica\_liouville\_coefficient\_origin.py}.
\]

The audit uses only exact integer and rational arithmetic. It checks the dodecahedral flag count, the Q6 square count, the P1 spectrum, the interpolation coefficients, the missing spectral node, and the vanishing covariance correction for a cellwise constant P1 gradient density.

## 6. Epistemic ledger

- **PROVED / EXACT COUNT:** 120 dodecahedral flags and 240 Q6 square 2-faces.
- **PROVED / EXACT ALGEBRA:** the unique quadratic interpolant on \(\{0,4,6\}\) has coefficients \((1/2,1/120,1/240)\).
- **PROVED / EXACT P1 SPECTRUM:** the canonical paired-triangle gradient operator has dimensionless spectrum \(\{0,4\}\), not \(\{0,4,6\}\).
- **PROVED / EXACT P1 COVARIANCE LIMITATION:** the T068/T070 Hessian correction vanishes for cellwise constant gradient-only densities.
- **OPEN:** a canonical flag-to-square incidence map; a geometric derivation of the denominators; an operator generating eigenvalue 6; the physical identification of \(f(X)\) with a Vesica/Liouville response.

**Conclusion.** The numbers 120 and 240 have real, exact combinatorial appearances in the dodecahedron and Q6. Their factor-of-two relation is not yet a derivation of the response coefficients. The current P1 Vesica operator cannot close that gap; the next construction must introduce and justify a richer cochain or moment operator.

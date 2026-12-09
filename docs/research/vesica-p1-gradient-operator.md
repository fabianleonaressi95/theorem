# Vesica paired-triangle gradient operator: the P1 baseline

**Status:** exact finite-element calculation; candidate operator only. This is a deliberately minimal construction from T098 and the P1 gradient energy. It is not asserted to be the final physical operator.

## 1. Geometric and discrete space

Take the T098 pair of equilateral triangles \(\Delta_+,\Delta_-\), each of side \(r\), related by the reflection \(\mathcal R\). On each triangle use the three affine nodal basis functions. The paired space is
\[
V_h=P_1(\Delta_+)\oplus P_1(\Delta_-),\qquad \dim V_h=6.
\]
The reflection identifies corresponding vertices and defines the sheet involution
\[
S(u_+,u_-)=(u_-,u_+),\qquad S^2=I.
\]

Define the stiffness and consistent mass forms
\[
k(u,v)=\sum_{\sigma=\pm}\int_{\Delta_\sigma}
\nabla u_\sigma\cdot\nabla v_\sigma\,dA,
\quad
m(u,v)=\sum_{\sigma=\pm}\int_{\Delta_\sigma}
u_\sigma v_\sigma\,dA.
\]
The generalized operator \(L_h\) is defined by
\[
m(L_hu,v)=k(u,v)\quad\forall v\in V_h.
\]
Since \(m\) is positive definite and \(k\) is symmetric positive semidefinite, \(L_h\) is self-adjoint in the mass inner product and nonnegative. The two sheets have identical forms and are exchanged by \(S\), hence \([L_h,S]=0\). This gives an intrinsic even/odd sheet decomposition, not an imposed spectral decomposition.

## 2. Exact one-triangle matrices

For an equilateral triangle of side \(r\), in the standard vertex ordering,
\[
K=\frac{1}{2\sqrt3}
\begin{pmatrix}2&-1&-1\\-1&2&-1\\-1&-1&2\end{pmatrix},
\qquad
M=\frac{\sqrt3 r^2}{48}
\begin{pmatrix}2&1&1\\1&2&1\\1&1&2\end{pmatrix}.
\]
Writing the integer matrices as \(K_0=3I-J\) and \(M_0=I+J\), with \(J=\mathbf1\mathbf1^T\), gives
\[
M^{-1}K=\frac{8}{r^2}M_0^{-1}K_0
=\frac{8}{r^2}(3I-J).
\]
The constant vector has eigenvalue zero; the two-dimensional zero-sum subspace has eigenvalue \(24/r^2\). The paired operator is the direct sum of two identical copies. Therefore
\[
\operatorname{spec}(L_h)=
\{0,0,24/r^2,24/r^2,24/r^2,24/r^2\}.
\]
The sheet-even and sheet-odd sectors each contain one zero mode and two modes at \(24/r^2\).

## 3. Consequence for the proposed response

The natural dimensionless normalization \(X_h=(r^2/6)L_h\) gives
\[
\operatorname{spec}(X_h)=\{0,0,4,4,4,4\}.
\]
Thus this canonical P1 gradient-energy baseline reproduces the values 0 and 4, but **does not produce 6**. It cannot, by itself, justify applying
\[
f(x)=\frac12+\frac{x}{120}+\frac{x^2}{240}
\]
as an operator whose reduced spectrum is \(\{0,4,6\}\). The polynomial interpolation at those three nodes remains algebraically exact, but the third node has not emerged from this construction.

This is a useful negative result: the missing 6 must come from an additional, independently specified ingredient—e.g. a covariance/barycentric moment term, a nontrivial cross-sheet coupling, or extra degrees of freedom. Its coefficient must be fixed from T068–T070 or another pre-existing identity, not tuned to force an eigenvalue 6. The current P1 baseline has no cross-sheet coupling; adding one is a new model choice and requires its own derivation and tests.

## 4. Falsifiable next construction

Build the smallest extension
\[
X_h^{\rm ext}=X_h+\alpha C_h+\beta H_h,
\]
where \(C_h\) is assembled from the actual barycentric covariance tensors and \(H_h\) from an explicitly defined cross-sheet transport/trace term. Determine \(\alpha,\beta\) from independent geometric normalization identities before inspecting the spectrum. Then test:
1. exact symmetry in the mass inner product;
2. nonnegativity (if claimed);
3. \([X_h^{\rm ext},S]=0\), or document the precise symmetry-breaking term;
4. convergence under a declared mesh refinement;
5. whether 6 appears without spectral fitting.

Until those checks pass, \(X_h^{\rm ext}\), its spectrum, and the origin of 1/120 and 1/240 remain OPEN/CANDIDATE. The planar Vesica pair is not to be conflated with the separate 64-TG tetrahedral complex or the Q6 cubical complex.

## 5. Classification

- **Proved:** P1 mass/stiffness matrices; mass-self-adjointness and positivity; sheet-swap commutation; exact spectrum \(\{0,24/r^2\}\) per triangle.
- **Derived consequence:** the dimensionless paired baseline has spectrum \(\{0,4\}\), with multiplicities 2 and 4.
- **Not established:** eigenvalue 6; physical identification of this operator with the B,D5 model; derivation of 1/120 or 1/240; continuum convergence.

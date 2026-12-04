# Case-3 panel lift: joint-line coordinates

**Target:** Issue #768  
**Implementation:** PR #799  
**Epistemic status:** coordinate equivalence is numerically verified at tested parameter samples; nonlinear metric feasibility remains open.

## 1. Geometric coordinates

Let the eight labelled panel planes be
\[
\Pi_p=\{x\in\mathbb R^3:n_p\cdot x=h_p\},
\]
and let a physical joint \(e=(p,q)\) be shared by panels \(p,q\). If
\(n_p\times n_q\ne0\), the joint centre belongs to the intersection line
\(\Pi_p\cap\Pi_q\).

Set
\[
d_e=n_p\times n_q.
\]
A point on that line is
\[
x_e(h,t_e)=
\frac{h_p(n_q\times d_e)+h_q(d_e\times n_p)}
     {d_e\cdot d_e}
+t_e d_e.
\]
The formula satisfies both plane equations. It has three scalar inputs
\((h_p,h_q,t_e)\), but the shared panel offsets are global: across the
physical cube there are exactly eight \(h_p\) and twelve \(t_e\), hence
20 coordinates.

## 2. Equivalence with the 24 x 44 nullspace

Write the original incidence vector as
\[
q=(x_{e_1},\ldots,x_{e_{12}},h_{p_1},\ldots,h_{p_8})\in\mathbb R^{44},
\]
and the reduced coordinate vector as
\[
y=(h_{p_1},\ldots,h_{p_8},t_{e_1},\ldots,t_{e_{12}})\in\mathbb R^{20}.
\]
The implementation constructs a linear map \(B\in\mathbb R^{44\times20}\)
with \(q=By\).

For fixed panel normals, every joint line is affine-linear in the offsets
and line parameter (in fact linear in the chosen coordinates). Thus
\(AB=0\), where \(A\) is the existing 24 x 44 plane-incidence matrix.
At a generic nonparallel configuration, the implementation checks
\(\operatorname{rank}B=20\). The existing incidence audit gives
\(\operatorname{rank}A=24\), so \(\dim\ker A=44-24=20\).
Consequently, when both rank checks hold,
\[
\operatorname{im}B=\ker A.
\]
This is the mathematical reason the new chart is a complete coordinate
description of the incidence nullspace, not merely a subfamily of it.

The code also compares the orthogonal projectors onto \(\operatorname{im}B\)
and the SVD-computed \(\ker A\). It compares subspaces, not coordinates:
the line chart is not an orthonormal SVD basis.

## 3. Quadratic metric equations

For each within-panel pair of physical joints \(e_a,e_b\), let
\(R_e\in\mathbb R^{3\times20}\) be the three coordinate rows of \(B\)
associated with joint \(e\). Then
\[
x_{e_a}-x_{e_b}=(R_{e_a}-R_{e_b})y,
\]
and the unit panel-edge condition is
\[
y^T H_k y=1,\qquad
H_k=(R_{e_a}-R_{e_b})^T(R_{e_a}-R_{e_b}).
\]
There are 24 such matrices, one for each within-panel edge pair. Each
\(H_k\) is symmetric positive semidefinite by construction.

For fixed \((\theta_C,\theta_D)\), this is an explicit 24-equation
quadratic system in 20 variables. The matrices depend on the prescribed
Case-3 panel normals, and therefore on the two spherical flex parameters.
This reduction does not by itself solve the system or prove that its only
roots are degenerate.

## 4. Numerical cross-checks

The implementation and tests check:

- the 24 x 44 incidence matrix has rank 24;
- the 44 x 20 line-coordinate map has rank 20;
- \(\|AB\|_{\max}\) is below tolerance;
- the spectral norm of the difference between the two nullspace projectors
  is below tolerance;
- direct squared joint distances agree with \(y^T H_k y\);
- parallel incident normals are rejected rather than silently regularized.

An independent local reproduction of the core linear algebra at
\((\theta_C,\theta_D)=(0.7,1.3),(0.91,1.71),(1.8,0.62),(0.83,1.47)\)
gave rank 20 in every sample, incidence residuals at or below
\(2.23\times10^{-16}\), projector errors between
\(1.08\times10^{-15}\) and \(1.72\times10^{-15}\), and direct-versus-
quadratic metric discrepancies below \(3.56\times10^{-15}\).

These are floating-point numerical checks, not interval or symbolic
certificates. The repository PR adds regression tests; CI execution is
pending and no CI pass is claimed here.

## 5. What remains open

1. Establish exact/algebraic dependence of the \(H_k\) on
   \((\theta_C,\theta_D)\), or construct rigorous interval enclosures.
2. Determine whether the 24 quadratic equations force a normal coincidence
   or another degeneracy.
3. Certify the nondegenerate feasibility question. A finite search,
   floating-point resultant, or solver timeout is not a nonexistence proof.
4. Only after a nondegenerate static lift exists, build and audit the
   20-body/24-revolute mechanical closure and its Jacobian.

**Current conclusion:** the 20-variable reduction is a verified coordinate
equivalence at the tested samples. The Case-3 nondegenerate metric lift and
the mechanical lift remain OPEN.

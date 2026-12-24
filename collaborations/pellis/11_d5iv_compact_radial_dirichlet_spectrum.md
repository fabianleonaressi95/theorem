# Compact D5-IV radial truncation: a well-posed Dirichlet spectrum

**Date:** 20 December 2026  
**Status:** exact variational formulation under the metric normalization stated below; numerical eigenvalues not yet computed.  
**Parent:** PR #1648, files 09 and 10.

## 1. Geometric truncation

Let
\[
X=SO_0(2,5)/(SO(2)\times SO(5))
\]
with its invariant Riemannian metric. Fix the Cartan/root-coordinate normalization used in file 10, so that the distance from the base point along the maximal flat is
\[
d(o,\exp H\cdot o)^2=t_1^2+t_2^2,
\qquad H=t_1e_1+t_2e_2.
\]
If a different metric normalization is used, the definition of T and the operator must be rescaled together.

For finite T>0, take the geodesic ball
\[
B_T(o)=\{x\in X:d(o,x)<T\}.
\]
It is relatively compact. Its K-invariant radial quotient is represented by the truncated positive Weyl chamber
\[
\boxed{\Omega_T=\{(t_1,t_2):t_1>t_2>0,\ t_1^2+t_2^2<T^2\}.}
\]
The outer circular arc is the actual Dirichlet boundary. The two straight chamber walls are quotient/symmetry walls, not physical Dirichlet boundaries.

The radial density from file 10 is
\[
J(t_1,t_2)=\sinh(t_1-t_2)\sinh(t_1+t_2)
(\sinh t_1)^3(\sinh t_2)^3.
\]
An overall positive constant in J does not affect the eigenvalues.

## 2. Boundary regularity at the Weyl walls

The Weyl group of B2 acts by signed permutations of (t1,t2). A smooth K-invariant function on X descends to a Weyl-invariant radial function on the maximal flat. Consequently its chamber representative has even/reflection-symmetric regularity across the walls.

For a smooth representative F, the first-order wall conditions are
\[
\partial_{t_2}F(t_1,0)=0,
\qquad
(\partial_{t_1}-\partial_{t_2})F(t,t)=0.
\]
These are regularity/symmetry conditions, not imposed Dirichlet data. At the chamber vertex (0,0), require the lift to extend smoothly as a Weyl-invariant function; do not prescribe an independent point value.

The coefficients of the expanded radial operator are singular on the walls, but the divergence-form operator and its weighted energy are the appropriate objects there. This is a quotient-coordinate singularity, not a singularity of the Laplace–Beltrami operator on X. The radial operator must be interpreted through the smooth invariant lift or its corresponding closed quadratic form.

## 3. Self-adjoint problem in weak form

Use the weighted radial Hilbert space
\[
\mathcal H_T=L^2(\Omega_T,J(t)\,dt_1dt_2).
\]
For smooth radial functions with zero trace on the outer arc, define the quadratic form
\[
\mathcal E_T[F,G]=
\int_{\Omega_T}J(t)
\left(\partial_{t_1}F\,\overline{\partial_{t_1}G}
+\partial_{t_2}F\,\overline{\partial_{t_2}G}\right)dt_1dt_2.
\]
Take its closure from restrictions of smooth K-invariant functions on X that vanish on the geodesic sphere boundary. Equivalently, this is the K-invariant subspace of the Dirichlet form of the full geodesic ball. This prescription fixes the Friedrichs/Dirichlet realization and avoids inventing independent boundary conditions at the Weyl walls.

The radial eigenproblem is:

Find \(\lambda\geq0\) and nonzero F in the form domain such that
\[
\boxed{
\mathcal E_T[F,G]
=\lambda\int_{\Omega_T}J(t)F(t)\overline{G(t)}\,dt_1dt_2
\quad\text{for every admissible }G.
}
\]
In the interior this is
\[
-\Delta_{\rm rad}F=\lambda F,
\]
with zero Dirichlet trace on \(t_1^2+t_2^2=T^2\) and Weyl-invariant regularity on the chamber walls.

Because this is the restriction of the Dirichlet Laplacian on a relatively compact smooth domain in a complete finite-dimensional Riemannian manifold, its self-adjoint realization has compact resolvent. Hence the spectrum in the K-invariant sector is discrete:
\[
0<\lambda^{\rm rad}_1(T)\leq
\lambda^{\rm rad}_2(T)\leq\cdots\to\infty,
\]
with multiplicities. This is the precise discrete D5-side object to calculate. The usual Dirichlet-Laplacian construction and discreteness on bounded domains are summarized, for example, in the spectral discussion of the Friedrichs extension and Weyl law (see reference below).

## 4. Dimensionless comparison with Pellis shells

For a fixed T and the chosen metric normalization, define
\[
\mu_j(T)=T^2\lambda^{\rm rad}_j(T),
\qquad
r_j(T)=\frac{\lambda^{\rm rad}_j(T)}
{\lambda^{\rm rad}_1(T)}.
\]
The ratios r_j are independent of an overall rescaling of the metric. The dimensionless values μ_j still encode the shape/curvature dependence on T.

For Pellis's three-dimensional radial \(\ell=0\) shell with two Dirichlet endpoints and thickness
\[
d_n=R_0\varphi^{-(n+2)},
\]
the eigenvalues are
\[
\lambda^{\rm Pellis}_{n,q}=k_{n,q}^2
=\left(\frac{q\pi}{d_n}\right)^2
=\frac{q^2\pi^2\varphi^{2(n+2)}}{R_0^2}.
\]
Within one fixed shell,
\[
\frac{\lambda^{\rm Pellis}_{n,q}}
{\lambda^{\rm Pellis}_{n,1}}=q^2.
\]
Across shells, at fixed q,
\[
\frac{\lambda^{\rm Pellis}_{n,q}}
{\lambda^{\rm Pellis}_{0,1}}
=q^2\varphi^{2n}.
\]

Therefore the honest first comparison is between the D5 radial ratios r_j(T) and the Pellis within-shell sequence q². A second, separate test may compare a family of D5 truncations T_n with the cross-shell factor φ^(2n), but no such scaling law follows merely from the D5 geometry: it must be measured or proved. Hyperbolic geodesic balls of different radii are not Euclidean homothetic copies.

## 5. Numerical implementation protocol (not yet run)

A reproducible computation should:

1. Fix and record the invariant metric normalization and T.
2. Discretize the weighted weak form, not the expanded formula with singular coth coefficients evaluated directly on the walls.
3. Use a mesh on the closed Weyl sector, with the factor J in both stiffness and mass matrices.
4. Impose zero trace only on the outer arc. Encode Weyl-reflection regularity at the two chamber walls by the quotient weak form / smooth invariant lift; do not pin the solution to zero there.
5. Check convergence under mesh refinement and quadrature refinement; report eigenvalue residuals and multiplicities.
6. Repeat for several T values to distinguish genuine scale dependence from numerical artifacts.
7. Compare r_j(T), and optionally normalized heat traces
\[
\Theta_T(\tau)=\sum_j e^{-\tau\mu_j(T)},
\]
against the Pellis shell ratios and heat trace. State the truncation parameter and normalization every time.

A naive finite-difference discretization of the expanded coth form at t2=0 or t1=t2 is not acceptable: it samples coordinate singularities and can manufacture spurious eigenvalues.

## 6. What this does and does not establish

**EXACT (under the stated normalization):**
- The K-invariant truncation is represented by the B2 Weyl sector \(\Omega_T\).
- The outer geodesic sphere is Dirichlet; chamber walls carry Weyl regularity, not Dirichlet values.
- The weighted quadratic form above defines the radial Dirichlet spectral problem.
- The spectrum is discrete for finite T.

**CONDITIONAL:**
- The identification of the radial distance with \(\sqrt{t_1^2+t_2^2}\) follows the stated Cartan metric normalization.
- Numerical comparisons depend on T, normalization, discretization and the chosen spectral subsequence.

**OPEN:**
- Actual numerical values of \(\lambda_j^{\rm rad}(T)\), \(r_j(T)\), and \(\Theta_T\).
- Any match between D5 ratios and Pellis q² or φ^(2n).
- Any canonical map from this rank-two problem to Pellis shells.
- Any intertwiner or convergence theorem to the independently defined Q6 operator.
- Any physical derivation of the fine-structure constant.

No numerical eigenvalue computation, Lean proof, or CI run is claimed in this document.

## 7. References

1. R. Mazzeo and A. Vasy, “Analytic continuation of the resolvent of the Laplacian on symmetric spaces,” discussion of radial operators at Weyl chamber walls and their interpretation as quotient operators. The key methodological point is that wall singularities are handled through the nonsingular operator on the covering symmetric space and invariant local data.
2. Yu. Yu. Berest and A. P. Veselov, “Radial components of the Laplace–Beltrami operator and the shift operators,” for radial parts on noncompact symmetric spaces and restricted-root multiplicities.
3. S. Helgason, *Differential Geometry, Lie Groups, and Symmetric Spaces*, Academic Press (1978).
4. Spectral/Friedrichs formulation for the bounded-domain Dirichlet Laplacian and discreteness of its spectrum: see the appendix “Weyl’s Law for the Laplacian” in the cited ETH Zürich dissertation material, which defines the Dirichlet Laplacian as the Friedrichs extension and records its discrete spectrum on bounded domains.

## 8. Decision

This is the first well-posed compact spectral comparison problem on the D5 side. The next computational task is a weighted finite-element implementation with wall-regularity checks and mesh convergence. Until those computations exist, the D5–Pellis spectral match remains **OPEN**, not a numerical result.

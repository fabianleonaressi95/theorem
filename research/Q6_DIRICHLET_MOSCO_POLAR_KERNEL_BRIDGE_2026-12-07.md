# Q6 polar curvature kernel and Dirichlet/Mosco bridge

**Date:** 7 December 2026  
**Status:** mathematical formulation and proof roadmap; scalar Q1 result is standard, gauge-curvature limit and polar-kernel persistence remain open.  
**Related:** `Q6_POLAR_CAPS_MESH_REFINEMENT_MOSCO_PROTOCOL_2026-12-07.md`.

## 1. The discrete datum to be explained

Let (K_m) be the cubical mesh of (Omega=[0,1]^6), with mesh size (h_m=2^{-m}). At level zero the vertices are the 64 bit strings. For the Q6 gauge complex write

[
F_0(U)=d^1_{0,U}d^0_{0,U}:C^0(K_0)longrightarrow C^2(K_0).
]

The exact level-zero certificate reported for the Q6 construction is

[
F_0(U)W_star=0,qquad
W_star=operatorname{span}{e_v: |v|geq5},
]

together with a rank-57 specialization over (mathbb Q(i)). Subject to the stated genericity argument, this gives a generic seven-dimensional kernel at level zero. The certificate is a finite-complex statement; it is not yet a refinement theorem.

Let (P_m^0) be the tensor-product Q1 nodal prolongation and put (W_{star,m}^{\rm tr}=P_m^0W_star). The prolongation is injective on the seven-dimensional coarse space, but this alone says nothing about whether (W_{star,m}^{\rm tr}\subseteq\ker F_m(U_m)).

## 2. First Dirichlet form: the scalar reference problem

The clean benchmark is the ordinary Q1 finite-element Dirichlet form. Let (V_msubset H^1(Omega)) be the continuous, tensor-product, piecewise-Q1 space on (K_m). Since the meshes are nested, (V_msubset V_{m+1}). Define a form on the fixed Hilbert space (H=L^2(Omega)) by

[
q_m(u)=
\begin{cases}
\displaystyle\int_\Omega |\nabla u(x)|^2\,dx,&u\in V_m,\\
+\infty,&u\notin V_m.
\end{cases}
\]

The candidate limit is the Neumann Dirichlet form

[
q(u)=
\begin{cases}
\displaystyle\int_\Omega |\nabla u(x)|^2\,dx,&u\in H^1(\Omega),\\
+\infty,&u\notin H^1(\Omega).
\end{cases}
\]

No boundary values are prescribed here: this is the natural-form (Neumann) choice. A Dirichlet boundary condition would require replacing (V_m) by its zero-trace subspace and changing the domain of (q).

### Mosco M1

Suppose (u_m\rightharpoonup u) weakly in (L^2) and (sup_m q_m(u_m)<\infty). Then (u_m\in V_m\subset H^1), and the (L^2) norms plus gradient norms are bounded. Hence a subsequence converges weakly in (H^1) to (u); weak lower semicontinuity gives

[
q(u)\leq\liminf_{m\to\infty}q_m(u_m).
]

If the liminf is infinite, the inequality is automatic. This proves M1.

### Mosco M2

For (u\in H^1(\Omega)), choose smooth (u^{(r)}\to u) in (H^1). For each fixed smooth (u^{(r)}), its Q1 nodal interpolant (I_m u^{(r)}\in V_m) converges to (u^{(r)}) in (H^1) as (h_m\to0). A diagonal choice (r=r(m)\to\infty) gives (u_m\in V_m) with

[
u_m\to u\text{ in }L^2,
\qquad
\limsup_m q_m(u_m)\leq q(u).
]

For (u\notin H^1), the M2 inequality has right side (+\infty) and is vacuous. Thus (q_m\) Mosco-converges to (q).

**Meaning:** the scalar reference problem has a standard Mosco route. This is the benchmark against which the gauge and curvature constructions should be compared. It is not evidence that the Q6 polar kernel survives.

## 3. Gauge-covariant first-order energy

For a smooth real (U(1)) connection (A), the continuum covariant derivative is

[
D_Au=du+iAu,
\qquad
q_A(u)=\int_\Omega |D_Au|^2\,dx.
]

The discrete counterpart should be built from edge parallel transports (U_{m,e}=\exp(i\int_e A)), with a mass/Hodge inner product and a reconstruction (J_m^0) into (L^2(\Omega)). The intended form is

[
q_{A,m}(u_m)=\|d^0_{m,U_m}u_m\|_{M_{m,1}}^2,
]

extended by (+\infty) outside the reconstructed discrete subspace.

A Mosco theorem requires, at minimum:

1. uniform equivalence/stability of the discrete mass norms with the continuum (L^2) norm;
2. consistency of edge parallel transport with the chosen smooth connection;
3. a weak identification of (d^0_{m,U_m}u_m) with (D_Au);
4. a recovery sequence whose covariant-gradient error tends to zero;
5. a fixed boundary-domain convention.

The scalar Q1 proof does not automatically establish these facts. In particular, gauge covariance of each finite-level matrix is not a substitute for uniform consistency as (h_m\to0).

For smooth bounded (A), a covariant finite-element construction should be designed so that its energy is uniformly equivalent to the (H^1) norm (up to an (L^2) term) and is consistent with (q_A). Under those explicit estimates, the same compactness/recovery strategy proves Mosco convergence. The estimates must be shown for the actual link-based discretization used in the repository.

## 4. Curvature energy and a critical continuum obstruction

The discrete curvature energy is

[
c_m(u_m)=\|d^1_{m,U_m}d^0_{m,U_m}u_m\|_{M_{m,2}}^2.
]

The continuum analogue for a line-bundle connection is governed by

[
D_A^2u=iF_Au,
qquad
c_A(u)=\int_\Omega |F_A(x)|^2|u(x)|^2\,dx,
]

where (F_A=dA) is the curvature 2-form and the norm uses the continuum metric.

This identity exposes a key issue for the proposed polar limit. If (F_A(x)\neq0) almost everywhere, then

[
\ker c_A=\{0\}\quad\text{in }L^2(\Omega).
]

More generally, the kernel consists of (L^2) sections vanishing almost everywhere on the set where (|F_A|>0). A nonzero (L^2) function cannot be supported only on finitely many points: points have measure zero. Therefore a seven-dimensional space represented in the continuum solely by seven point-supported polar modes cannot survive as a nonzero subspace of ordinary (L^2(\Omega)).

This is not a disproof of the Q6 result. It means that a nontrivial continuum limit requires a more precise mechanism, for example:

- the transported modes converge to extended (L^2) functions supported in a positive-measure zero-curvature region;
- the limiting geometry has a boundary/interface Hilbert space with its own measure and energy;
- the mass matrices or energy are rescaled so that a nontrivial concentrated-state limit is retained;
- the limiting connection has a curvature-free region or a singular/interface contribution with a separately defined domain.

These are different continuum models and must not be conflated. In particular, Q1 prolongations of corner nodal basis vectors are extended tensor-product shape functions, not delta functions at the corners. Their actual (L^2) limits and curvature energies must be computed.

## 5. The correct kernel-persistence question

For each level compute

[
K_m=\ker F_m(U_m),\qquad
W_{\star,m}^{\rm tr}=P_m^0W_\star.
]

Record:

- (\dim K_m) and a certified/numerically qualified rank of (F_m(U_m));
- the seven generalized principal angles between (K_m) and (W_{\star,m}^{\rm tr}), when dimensions permit;
- the (M_{m,0})-Gram matrix of the prolonged basis;
- the reconstructed functions (J_m^0P_m^0e_v) and their (L^2) norms;
- (c_m(P_m^0e_v)), normalized both with the actual mass and with a stated continuum scaling;
- the singular values of (F_m(U_m)), including the gap separating numerical zero from nonzero modes.

Do not report a seven-dimensional persistent kernel merely because the prolongation has rank seven. The required statement is (F_m(U_m)P_m^0W_\star=0), or a quantified asymptotic replacement with a specified normalization and limiting Hilbert space.

## 6. Three logically separate results

The project should keep these theorem targets separate.

**(D) Scalar Dirichlet Mosco theorem.** The Q1 scalar forms (q_m\) on the six-cube Mosco-converge to the Neumann form (q\). This is the reference benchmark and follows from nested Q1 approximation, weak (H^1) compactness, and density.

**(G) Gauge-covariant Dirichlet Mosco theorem.** The actual link-based forms (q_{A,m}\) Mosco-converge to (q_A\), under explicit mass stability, connection consistency, reconstruction, and boundary hypotheses. This remains to be proved for the repository's chosen discretization.

**(K) Curvature-kernel limit theorem.** The kernels or low-energy subspaces of (c_m\) converge to a specified continuum kernel/interface space. This is a separate and more delicate theorem. The continuum identity (D_A^2=iF_A\) imposes the obstruction described in §4 and must be addressed before interpreting the seven polar modes geometrically.

Only after (G) and (K), plus an explicit geometric map and metric/interface construction, can the polar data be related to a PSU–Anti-Twin throat. Mosco convergence alone neither locates nor proves a wormhole throat.

## 7. Where the Dirichlet eta function does (and does not) enter

If “Dirichlet” refers to the alternating Dirichlet eta function
\[
\eta_D(s)=\sum_{n\geq1}\frac{(-1)^{n-1}}{n^s}
=(1-2^{1-s})\zeta(s),
\]
it is not the quadratic form used in Mosco convergence. There is no direct identity between \(\eta_D\) and the seven-dimensional kernel of \(F_0(U)\).

The legitimate bridge is spectral and comes later:

1. the Dirichlet form defines a non-negative self-adjoint operator (the scalar or covariant Laplacian, after fixing its domain);
2. Mosco convergence gives strong-resolvent convergence under the standard closed-form hypotheses;
3. compactness of the resolvent, or an appropriate uniform compactness estimate, is additionally needed to obtain convergence of discrete eigenvalues with multiplicity;
4. only then can one study spectral quantities such as the heat trace and spectral zeta function
   \[
   \zeta_{\Delta}(s)=\sum_{\lambda_j>0}\lambda_j^{-s},
   \]
   in a half-plane of convergence, with further uniform eigenvalue-growth estimates needed to pass to limits.

The Dirichlet eta function could enter only if a separate arithmetic/spectral identity rewrites the relevant spectral series as an alternating Dirichlet series. No such identity is currently established for the Q6 polar sector. Therefore the prior eta-function calculations should be preserved as a separate analytic thread; they are not evidence for Mosco convergence or polar-kernel persistence.

## 8. Immediate implementation sequence

1. Keep the existing six-cube/Q1 prolongation builder as the topology and transfer layer.
2. Add scalar Q1 stiffness and mass matrices; verify symmetry, non-negativity, constants in the Neumann kernel, and mesh-refinement convergence on smooth test functions.
3. Add a smooth test connection (A), exact edge line integrals where available, and gauge-transform covariance tests.
4. Assemble the actual link-based (q_{A,m}); compare against the continuum covariant energy on sampled smooth sections.
5. Assemble (c_m) independently; test the normalized energies of the seven prolonged polar basis vectors.
6. Inspect whether the reconstructed polar modes converge to extended functions, concentrate, or vanish in (L^2).
7. Only then choose the correct limiting Hilbert space: bulk (L^2), bulk-plus-interface, or a rescaled concentrated-state space.

## 9. Epistemic status

| Statement | Status |
|---|---|
| Level-zero Q6 polar kernel is seven-dimensional generically, given the reported exact cancellation and Gaussian-integer rank certificate | Exact finite-dimensional result, conditional on retaining/reviewing the certificate |
| Q1 prolongation preserves the dimension of the transported coarse subspace | Algebraic interpolation property; existing builder checks it numerically |
| Scalar nested-Q1 Dirichlet forms Mosco-converge to the Neumann (H^1) form on the six-cube | Standard theorem with proof given in §2 |
| Actual link-based gauge Dirichlet forms Mosco-converge | Open until the repository discretization satisfies the listed estimates |
| Seven-dimensional polar curvature kernel persists under refinement | Open |
| Seven polar point modes define a nonzero ordinary (L^2) continuum kernel | Obstructed if the limit is genuinely point-supported; point sets have zero volume measure |
| Polar modes define a PSU–Anti-Twin throat | Conjectural until the geometric map and interface limit are constructed |

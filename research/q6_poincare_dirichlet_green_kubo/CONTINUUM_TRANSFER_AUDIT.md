# Continuum-transfer audit: the sphere and Q6

**Status:** EXACT SPECTRAL OBSTRUCTION / CONDITIONAL CONVERGENCE PROGRAM. This document sharpens the continuum-transfer question raised in the Poincaré–Dirichlet–Green–Kubo bridge. It adds no numerical or Lean verification claim.

## 1. The question

Can the finite Dirichlet form of the six-cube,

\[
\mathcal E_{Q_6}(f)=\langle f,L_{Q_6}f\rangle,
\]

be identified with, or obtained as a controlled approximation to, the spherical Dirichlet form

\[
\mathcal E_{S^2}(u)=\int_{S^2}|\nabla_{S^2}u|^2\,d\omega?
\]

The answer has two levels that must not be conflated:

- A finite-dimensional compression or sampling comparison may be possible after specifying a map and a subspace.
- A continuum convergence theorem requires a sequence of discretizations with mesh tending to zero. A single fixed graph Q6 has no such refinement parameter.

## 2. Exact spectral data and the obstruction to full spectral identification

For the unit round sphere,

\[
-\Delta_{S^2}Y_{\ell m}=\ell(\ell+1)Y_{\ell m},
\qquad -\ell\le m\le\ell,
\]

so the eigenvalue \(\ell(\ell+1)\) has multiplicity \(2\ell+1\). The spectrum is infinite.

For the six-cube,

\[
L_{Q_6}\chi_S=2|S|\chi_S,
\qquad
\operatorname{mult}(2k)=\binom 6k,
\quad 0\le k\le6.
\]

Thus Q6 has seven distinct eigenvalues and finite multiplicities

\[
1,\ 6,\ 15,\ 20,\ 15,\ 6,\ 1.
\]

The spherical multiplicity sequence begins

\[
1,\ 3,\ 5,\ 7,\ 9,\ 11,\ 13,\ 15,\ldots
\]

and has infinitely many bands. Therefore there is **no unitary equivalence of the full spherical Laplacian with the Q6 graph Laplacian**. This is an exact spectral obstruction, not a numerical discrepancy.

There is also no canonical exact identification obtained merely by matching the eigenvalue labels \(2k\) with \(\ell(\ell+1)\): the values, multiplicities, and number of spectral bands differ. A rescaling of the eigenvalues cannot repair a multiplicity mismatch.

## 3. Finite-dimensional comparison is a different problem

Let

\[
\mathcal H_{\le N}(S^2)
=\operatorname{span}\{Y_{\ell m}:0\le\ell\le N\}.
\]

Its dimension is

\[
\dim\mathcal H_{\le N}(S^2)
=\sum_{\ell=0}^N(2\ell+1)=(N+1)^2.
\]

A finite sampling map could be specified as

\[
T_N:\mathcal H_{\le N}(S^2)\longrightarrow\mathbb R^{64},
\qquad
(T_Nu)(x)=w_x^{1/2}u(\xi_x),
\]

where \(\xi_x\in S^2\) are 64 specified sample points and \(w_x>0\) are specified quadrature weights.

The corresponding pulled-back graph form is

\[
\mathcal E_{T_N}(u,v)
=\langle T_Nu,L_{Q_6}T_Nv\rangle_{\mathbb R^{64}}.
\]

This expression is well-defined, but it is not automatically equal to the spherical energy. A valid comparison must specify and prove, for the selected subspace, estimates of the form

\[
\left|
\mathcal E_{T_N}(u,v)
-c_N\int_{S^2}
\nabla u\cdot\nabla v\,d\omega
\right|
\le \varepsilon_N
\|u\|_{H^1(S^2)}\|v\|_{H^1(S^2)}.
\]

The points \(\xi_x\), weights \(w_x\), normalization \(c_N\), subspace, and error \(\varepsilon_N\) are mathematical data to be constructed, not labels to be assigned after the fact.

If \(T_N\) is intended to be an isometry onto a 64-dimensional space, exact operator equality would force equality of the finite spectra, including multiplicities. The spectral data above rule out an exact identification with the first 64 spherical eigenmodes. For a lower-dimensional subspace or a non-isometric sampling map, the question is different and remains open.

## 4. What a genuine continuum limit requires

A continuum theorem needs a sequence of discrete spaces, not one fixed 64-state space. A suitable abstract setup is:

- finite vertex sets \(V_n\) equipped with discrete measures \(\mu_n\);
- discrete Hilbert spaces \(H_n=\ell^2(V_n,\mu_n)\);
- nonnegative quadratic forms \(\mathcal E_n\) and their self-adjoint operators \(A_n\);
- interpolation/reconstruction maps from \(H_n\) into a common limiting space such as \(L^2(S^2,d\omega)\);
- a refinement parameter \(h_n\to0\), with geometric control of the sampling cells and their diameters.

The target form is

\[
\mathcal E(u)=\int_{S^2}|\nabla_{S^2}u|^2\,d\omega,
\qquad
D(\mathcal E)=H^1(S^2).
\]

A Mosco-type convergence proof must establish both directions:

**(M1) Liminf.** For every sequence \(u_n\) converging weakly (under the specified identifications) to \(u\),

\[
\mathcal E(u)\le\liminf_{n\to\infty}\mathcal E_n(u_n).
\]

**(M2) Recovery.** For every \(u\in H^1(S^2)\), there exists a sequence \(u_n\) converging strongly to \(u\) such that

\[
\mathcal E(u)\ge\limsup_{n\to\infty}\mathcal E_n(u_n).
\]

The varying-space formulation must state precisely what weak and strong convergence mean through the chosen interpolation maps. Merely observing similar spectra or plotting eigenvalues is not a substitute for (M1) and (M2).

For a closed connected sphere, constants form the kernel. The forms and resolvents must therefore be compared either on the mean-zero subspaces or after adding a common positive shift. Uniform Poincaré control is needed to pass safely to inverse operators on mean-zero functions.

## 5. Consequence for Green operators

Let \(A_n\) be the nonnegative self-adjoint operators associated with \(\mathcal E_n\). Under an appropriate Mosco convergence theorem and compatible Hilbert-space identifications, one seeks strong resolvent convergence

\[
(A_n+\alpha I)^{-1}\longrightarrow
(A+\alpha I)^{-1},
\qquad \alpha>0,
\]

where \(A=-\Delta_{S^2}\).

To pass from shifted resolvents to Green operators on mean-zero functions, one additionally needs a uniform positive spectral gap (or another explicit uniform coercivity estimate). Under that control, the inverse operators can converge on the centered subspaces:

\[
A_n^\dagger\longrightarrow A^\dagger.
\]

This is the mathematically relevant bridge from discrete Dirichlet energy to the continuum Green operator. It is not yet a theorem for the fixed graph Q6.

## 6. Additional condition for Green–Kubo convergence

Even convergence of the Dirichlet forms does not, by itself, prove convergence of the physical Green–Kubo coefficients.

For each discretization, let \(\mathscr L_n\) be the full dynamical generator and \(J_{Q,n},J_{J,n}\) the centered current observables. The discrete response is

\[
K_n(s)=
\left\langle J_{Q,n},
(s-\mathscr L_n)^{-1}J_{J,n}
\right\rangle_n.
\]

A continuum Green–Kubo theorem requires, at minimum:

1. a specified limiting generator \(\mathscr L\) and a convergence theorem for its resolvents;
2. compatible convergence of both current observables and equilibrium inner products;
3. uniform control near zero frequency, sufficient to justify \(s\downarrow0\) and \(n\to\infty\) in the required order;
4. control of nullspaces, conserved quantities, and possible hydrodynamic slow modes;
5. the appropriate time-reversal parities if an Onsager–Casimir relation is asserted.

Only in the special reversible case \(\mathscr L_n=-\gamma A_n\), with uniform coercivity on centered spaces, does the Green–Kubo resolvent reduce directly to the inverse Dirichlet operator. For a general non-self-adjoint coupled generator, the full resolvent must remain in the formula.

## 7. A concrete research protocol

The next mathematical work should proceed in this order.

1. **Fix the geometric sampling data.** Give 64 explicit points \(\xi_x\in S^2\), weights \(w_x\), and a declared symmetry action of the Q6 vertices on those data. Verify the points and weights exactly or with certified bounds.
2. **Choose the comparison space.** State a bandlimited spherical-harmonic subspace and prove that the sampling map is injective there. Do not assume the 64 samples resolve all modes through an arbitrary cutoff.
3. **Compute the pulled-back form.** Derive the matrix of \(T_N^*L_{Q_6}T_N\) in a declared orthonormal harmonic basis. Keep normalization and quadrature errors explicit.
4. **Test coercivity and consistency.** Prove lower and upper bounds relative to the spherical Dirichlet form on the chosen finite-dimensional space.
5. **For a continuum theorem, build a refining family.** Specify graphs, weights, cells, interpolation maps, and \(h_n\to0\); then prove Mosco liminf and recovery.
6. **Only then transfer Green operators and dynamics.** Establish uniform spectral-gap/resolvent bounds and convergence of the physical current observables.

## 8. Epistemic ledger

- **PROVED / EXACT:** spherical harmonic eigenvalues \(\ell(\ell+1)\) and multiplicities \(2\ell+1\); Q6 Walsh eigenvalues \(2k\) and multiplicities \(\binom6k\).
- **EXACT OBSTRUCTION:** no full-spectrum unitary equivalence between the spherical Laplacian and the fixed Q6 graph Laplacian.
- **DEFINED, NOT CONSTRUCTED:** finite sampling map \(T_N\) and pulled-back form.
- **OPEN:** choice of 64 spherical sample points and weights yielding a useful symmetry-compatible comparison.
- **OPEN:** injectivity and energy-consistency estimates for a selected bandlimited subspace.
- **OPEN:** any Mosco convergence theorem; the fixed Q6 graph alone cannot supply a refinement limit.
- **OPEN:** convergence of the full Green–Kubo resolvents and transport coefficients.

## 9. Relation to the preceding note

This audit supplements research/q6_poincare_dirichlet_green_kubo/README.md. The two notes together establish the correct hierarchy:

\[
\text{Dirichlet form}
\longrightarrow
\text{Green operator}
\longrightarrow
\text{zero-frequency response},
\]

with the last arrow conditional on the actual dynamical generator. The Q6 graph provides an exact finite model; a spherical continuum theorem requires additional geometric and analytic structure.

# Cube-graph Pauli operator: exact null test for the Pellis cubic sector

**Date:** 2026-12-03  
**Status:** exact finite-dimensional spectral result; the operator is a deliberately minimal baseline, not a HEUREKA-derived continuum Weyl operator.

## 1. Why run this test

The tetrahedral HEUREKA branch M_T has already been reconstructed geometrically in scripts/audit_vesica_jitterbug_stachel_mt_reconstruction.py: four outward-oriented tetrahedron faces, two complementary equilateral panels per face with fractions lambda and 1-lambda, 8 panels, 12 DAP points and 24 ideal hinge-axis lines. Its separate 20-body/24-revolute Jacobian is audited in scripts/audit_vesica_jitterbug_mt_revolute_jacobian.py.

What is not yet available is a mechanically derived spin connection and a discrete Weyl operator. Before trying to fit an intertwiner, this note tests the simplest possible Pauli-coupled operator on the eight panel vertices with cube-graph incidence and trivial edge transport.

## 2. Definition of the baseline operator

Identify the eight panel labels with V(Q3)={0,1}^3. Let X_a flip bit a, so X_a=X_a^dagger, X_a^2=I, and the three shifts commute. Let sigma_1,sigma_2,sigma_3 be the Pauli matrices. On
\[
\mathcal H=\mathbb C^2\otimes\mathbb C^{8}
\]
define
\[
D_0=\sum_{a=1}^3\sigma_a\otimes(X_a-I_8).
\]
This is a 16x16 Hermitian matrix. The link transport is the identity on every edge. Thus D_0 is a transparent trivial-connection null model. It is not claimed to be the physical Weyl operator of Stachel's mechanism: the Clifford directions have not been derived from the panel geometry, and the actual SO(3)->SU(2) transports are not inserted.

## 3. Exact spectrum by cube characters

The commuting shifts X_a have a common character basis indexed by k=(k_1,k_2,k_3) in {+1,-1}^3, with X_a acting by k_a. On the corresponding two-component spin block,
\[
D_0(k)=\sum_{a=1}^3(k_a-1)\sigma_a.
\]
Using (v.sigma)^2=|v|^2 I_2, if exactly m of the k_a are negative, then
\[
\operatorname{spec}D_0(k)=\{-2\sqrt m,+2\sqrt m\}.
\]
There are binomial(3,m) such characters. For m=0, the two eigenvalues are both zero. Therefore
\[
\boxed{\chi_{D_0}(x)=x^2(x^2-4)^3(x^2-8)^3(x^2-12).}
\]
The script constructs the matrix directly and checks this character-sector spectrum. The factorization above is exact; floating-point eigenvalues are used only as a regression check.

## 4. Exact obstruction to the naive Pellis intertwiner

The tetrahedral transfer matrix is
\[
M_T=\begin{pmatrix}0&0&1\\1&0&0\\0&1&1\end{pmatrix},
\qquad p(x)=\chi_{M_T}(x)=x^3-x^2-1.
\]
Its discriminant is -31. Hence p has one real root and one non-real conjugate pair.

If D_0 T=T M_T for an injective complex-linear T:C^3->H, every eigenvalue of M_T must be an eigenvalue of D_0. But D_0 is Hermitian and has only real eigenvalues, whereas M_T has a non-real pair. Thus:

**Theorem.** There is no injective intertwiner T satisfying D_0 T=T M_T.

This obstruction is stronger than merely failing a numerical spectral match. It also exposes a problem with the unqualified intertwining proposal: the same impossibility holds for any Hermitian candidate D, not just this cube-graph baseline, because the cubic transfer matrix has non-real eigenvalues.

For this particular D_0, there is also an exact polynomial check. Its spectrum is
\[
\{0,\ \pm2,\ \pm2\sqrt2,\ \pm2\sqrt3\},
\]
while none of these numbers is a root of p:
\[
p(0)=-1,\quad p(\pm2)\ne0,\quad
p(\pm2\sqrt2)=8(\pm2\sqrt2)-9\ne0,\quad
p(\pm2\sqrt3)=12(\pm2\sqrt3)-13\ne0.
\]
The script reports the numerical minimum spectral distance only as a diagnostic; the no-go statement follows from the exact Hermiticity/discriminant argument.

## 5. What this changes in the Weyl-Pellis programme

The transfer matrix M_T is a non-self-adjoint dynamical update. A Weyl Hamiltonian/Dirac operator, with the usual Hilbert-space inner product and self-adjoint boundary conditions, is self-adjoint. They cannot be directly identified by an injective intertwiner preserving the full three-dimensional transfer representation.

The bridge therefore needs a different, explicitly justified object. Examples of possible research directions, not completed constructions, are:
- a transfer/monodromy operator K that remains non-self-adjoint and is distinct from the self-adjoint Weyl operator D;
- a Hermitian dilation or a positive operator such as M_T^dagger M_T, with a precisely stated invariant and a proof of how it carries the tetrahedral information;
- a real spectral invariant of the transfer dynamics that is mapped to a Weyl spectral invariant by a geometrically defined functor or correspondence.

Any such replacement must be derived from the tetrahedral panel geometry and mechanical transports. It must not be chosen to reproduce alpha_fs. A Hermitian dilation does not preserve the eigenvalues of M_T, so it cannot be described as satisfying D T=T M_T.

The Pellis golden-field expression and the logarithmic expression remain separate targets. Neither is derived by this null test.

## 6. Reproducibility

Run:
\`\`\`bash
python scripts/audit_pellis_weyl_cube_graph_no_go.py
pytest -q tests/test_pellis_weyl_cube_graph_no_go.py
\`\`\`

The test checks:
- the 16x16 matrix is Hermitian;
- its numerical spectrum agrees with the exact character-sector spectrum;
- the candidate does not contain the Pellis cubic sector.

## 7. Epistemic ledger

| Claim | Status |
|---|---|
| chi_M_T(x)=x^3-x^2-1, discriminant -31 | Exact algebra |
| M_T has a non-real conjugate eigenvalue pair | Exact algebra |
| D_0 is Hermitian | Exact construction |
| chi_D_0(x)=x^2(x^2-4)^3(x^2-8)^3(x^2-12) | Exact character decomposition |
| No injective D_0 T=T M_T intertwiner exists | Exact theorem |
| No injective intertwiner into any self-adjoint Weyl operator can preserve M_T itself | Exact theorem |
| Mechanically derived SU(2) edge transports | OPEN |
| Geometry-derived self-adjoint Weyl operator | OPEN |
| A valid transfer-to-Weyl correspondence using a different invariant | OPEN |
| Derivation of Pellis coefficients or alpha_fs | OPEN |

**Conclusion.** The tetrahedral geometry is already present in the repository; the missing step is not to rediscover its eight panels. The next mathematical correction is that M_T cannot be injected as an invariant block of a self-adjoint Weyl operator. The bridge must relate different objects through a proved spectral/holonomy invariant.

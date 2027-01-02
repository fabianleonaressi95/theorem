# GEOM-NARESSI-28 — Exact spectral reduction and gap bound

## Scope

This dossier continues the exact two-channel Fock reduction of GEOM-NARESSI-27. It studies the scalar operator
\[
L_\varepsilon=L_A\otimes I+I\otimes L_B+
\sum_{i=0}^2\varepsilon_iD_i\otimes L_B,
\qquad D_i(a)=2a_i-1,
\]
on \(Q_6=Q_3^A\square Q_3^B\).

## 1. Walsh decomposition on the second cube

For \(t\in\mathbb F_2^3\), let
\[
\chi_t(b)=(-1)^{t\cdot b},\qquad L_B\chi_t=2|t|\chi_t.
\]
The subspace of functions \(f(a,b)=g(a)\chi_t(b)\) is invariant under \(L_\varepsilon\). Its restriction is the exact eight-dimensional operator
\[
M_t=L_A+2|t|\left(I+\sum_{i=0}^2\varepsilon_iD_i\right).
\]
Consequently,
\[
\boxed{\sigma(L_\varepsilon)=\bigcup_{t\in\mathbb F_2^3}\sigma(M_t).}
\]
This is an exact orthogonal direct-sum decomposition into eight blocks of dimension eight, not a numerical approximation.

For \(t=0\), \(M_0=L_A\), so the constant vector is in the kernel. For \(t\ne0\), the diagonal term is strictly positive whenever \(s=\sum_i|\varepsilon_i|<1\).

## 2. Uniform positivity and spectral gap

The conductances are 1 on A-edges and
\[
w_\varepsilon(a)=1+\sum_i\varepsilon_i(2a_i-1)
\]
on B-edges. If \(s<1\), then \(w_\varepsilon(a)\ge1-s\). Since also \(1\ge1-s\) on A-edges, comparison of Dirichlet forms gives
\[
L_\varepsilon\succeq(1-s)L_{Q_6}.
\]
The first nonzero eigenvalue of the unit-conductance six-cube is 2. Hence
\[
\boxed{\lambda_1(L_\varepsilon)\ge2(1-s)>0.}
\]
The kernel is exactly the constants. This proves connectedness and a uniform gap throughout the full open positivity region.

A simple upper bound follows from the maximum weighted degree:
\[
\lambda_{\max}(L_\varepsilon)\le
2\cdot3+2\cdot3(1+s)=12+6s,
\]
using \(w_\varepsilon\le1+s\) and the standard bound \(\lambda_{\max}(L)\le2d_{\max}\).

## 3. Consequences for the two-channel Fock block

On the invariant vacuum/parallel-four-form sector, GEOM-NARESSI-27 gives
\[
H_0\simeq(L_\varepsilon+\sqrt2\kappa I)
\oplus(L_\varepsilon-\sqrt2\kappa I).
\]
Thus every eigenvalue is \(\lambda_j(L_\varepsilon)\pm\sqrt2\kappa\). The exact ground value on this sector is \(-\sqrt2|\kappa|\), since \(L_\varepsilon\) has a constant zero mode. The positive gap above the scalar zero mode is bounded below by \(2(1-s)\).

For the shifted resolvent, a uniform sufficient condition is \(z>\sqrt2|\kappa|\); it is also necessary for strict positivity on this sector because of the constant mode.

## 4. Epistemic status

- Walsh block decomposition: **PROVED**.
- Uniform scalar gap bound: **PROVED**.
- Exact full list of eigenvalues for arbitrary symbolic \(\varepsilon\): **OPEN** (the eight blocks are explicit, but their characteristic polynomials have not been jointly factored).
- Physical time dynamics / Kubo interpretation: **OPEN**.

## 5. Reproducible audit

Run:
\[
\texttt{python scripts/audit\_naressi\_28\_spectral\_blocks.py}
\]
The audit checks the invariant Walsh sectors by exact rational arithmetic on representative rational anisotropies. It does not claim a symbolic factorization of all eight characteristic polynomials.

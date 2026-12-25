# T386.22 — Finite exterior curvature versus infinitesimal Cartan curvature

## Question

T386.21 established that the finite exterior commutator is not the torsion endomorphism \(K_T\). The next distinction is between the finite transport curvature and the infinitesimal curvature of the metric Cartan connection.

The model defines
\[
\Omega_i{}^a{}_b=\frac12 H^a{}_{ib},\qquad
U_i=\operatorname{Cayley}(\Omega_i/2),\qquad
W_i=\Lambda^*(U_i).
\]
There are therefore two different curvature operators:
\[
C_{ij}^{\mathrm{fin}}=W_iW_j-W_jW_i,
\qquad
R_{ij}^{\mathrm{inf}}=\rho_*([\Omega_i,\Omega_j]).
\]

## Exact construction

The audit builds the torsion tensor, the six skew matrices \(\Omega_i\), and their rational Cayley transforms using SymPy. It then constructs:
- the exterior representation \(\Lambda^*(U_i)\);
- the infinitesimal derivation \(\rho_*(F)\) of a \(6\times6\) matrix \(F\) on every exterior degree;
- the finite commutator \(C_{ij}^{\mathrm{fin}}\);
- the Lie-algebra curvature \(F_{ij}=[\Omega_i,\Omega_j]\).

All matrices are rational. It checks exactly that
\[
\Lambda^*(U_i)\Lambda^*(U_j)=\Lambda^*(U_iU_j)
\]
and that the degree-one block of \(C_{ij}^{\mathrm{fin}}\) equals \(U_iU_j-U_jU_i\). It computes exact ranks and exact Frobenius projection coefficients, as well as relative residuals.

## Scope

This is a local, finite-dimensional comparison for the specified rational Cayley discretization. It does not assert that the finite commutator equals the infinitesimal Lie-algebra curvature, nor does it identify the affine teleparallel connection of T386.9 with this metric Cartan lift. No global smooth-limit theorem or Bochner–Weitzenböck formula is claimed.

Classification: **EXACT_RATIONAL_LOCAL_COMPARISON**.


## Important distinction: incidence defect versus plaquette holonomy

The composition \(d_1^\nabla d_0^\nabla\) in the chosen cellular incidence convention
is the finite difference
\[
C_{ij}^{\rm inc}=W_iW_j-W_jW_i.
\]
It is not the group-valued loop holonomy. The latter is
\[
\mathcal H_{ij}(t)=U_i(t)U_j(t)U_i(t)^{-1}U_j(t)^{-1},
\qquad
U_k(t)=\operatorname{Cayley}(t\Omega_k/2).
\]
Using exact rational power-series multiplication through order \(t^2\), the audit
checks
\[
\mathcal H_{ij}(t)=I+t^2[\Omega_i,\Omega_j]+O(t^3)
\]
for every pair and both backgrounds. Thus the quadratic coefficient is exactly
the vector curvature \(F_{ij}=[\Omega_i,\Omega_j]\). Its induced exterior
infinitesimal action is exactly \(\rho_*(F_{ij})\).

This is the correct infinitesimal comparison: the leading small-step term of
the loop holonomy recovers the Lie-algebra curvature. It does **not** imply
that the finite incidence defect \(W_iW_j-W_jW_i\) equals that curvature lift.
The audit records these as separate objects. In the active pairs, the
finite incidence defect and the infinitesimal lift are both nonzero but
distinct; the exact Frobenius projection data are also reported.

The coefficient identity is an **EXACT_RATIONAL_LOCAL_CERTIFICATE** for the
specified Cayley discretization. The full finite-\(t=1\) holonomy contains
higher-order terms, and no global continuum limit is claimed.

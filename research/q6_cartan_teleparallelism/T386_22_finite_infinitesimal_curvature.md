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

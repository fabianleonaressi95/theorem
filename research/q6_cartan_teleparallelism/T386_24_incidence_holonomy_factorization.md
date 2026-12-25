# T386.24 — Cellular incidence defect as a finite holonomy defect

**Status:** `EXACT_RATIONAL_FINITE_HOLONOMY_FACTORISATION`.

## Identity

For the local exterior transports \(W_i=\Lambda^*U_i\), define the ordered plaquette commutator
\[
H_{ij}^{\Lambda}=W_iW_jW_i^{-1}W_j^{-1}.
\]
The cellular composition defect on a positively oriented square is
\[
C_{ij}=W_iW_j-W_jW_i.
\]
Multiplying out gives the exact finite-step factorization
\[
\boxed{C_{ij}=(H_{ij}^{\Lambda}-I)W_jW_i.}
\]
Because \(\Lambda^*\) is a representation, \(H_{ij}^{\Lambda}\) is the exterior lift of the vector-representation group holonomy
\(U_iU_jU_i^{-1}U_j^{-1}\).

This identity explains precisely how the nonzero \(d_1^\nabla d_0^\nabla\) block is related to finite plaquette holonomy: it is the holonomy defect followed by the ordered transport to the common endpoint. It is not simply \(H-I\), and it is not the infinitesimal curvature endomorphism.

## Exact local audit

The SymPy rational audit checks all 15 coordinate pairs:
- six same-block pairs have nonzero \(C_{ij}\) and nontrivial holonomy;
- nine mixed pairs have \(C_{ij}=0\) and \(H_{ij}^{\Lambda}=I\);
- all 15 factorization identities hold exactly;
- reversing orientation inverts the holonomy and negates the incidence defect.

## Relation to T386.22

T386.22 independently verifies that the coefficient of \(t^2\) in the group-valued holonomy of the Cayley paths is \([\Omega_i,\Omega_j]\), and that its exterior infinitesimal action is the corresponding Lie-algebra representation. T386.24 is a finite-parameter identity, not a replacement for that Taylor statement.

In particular, one must not conflate:
1. finite holonomy defect \(H_{ij}^{\Lambda}-I\);
2. cellular composition defect \(C_{ij}\);
3. infinitesimal Cartan curvature \(\rho_*([\Omega_i,\Omega_j])\).

They are related, but they are not equal as operators.

## Reproducibility

```bash
python -m pip install sympy
python scripts/audits/q6_bgn_incidence_holonomy_factorization.py
```

## Open

- Derive a geometric connection Laplacian and a curvature endomorphism in a discrete Bochner–Weitzenböck formula.
- Relate the finite holonomy factorization to a controlled refinement or continuum limit.
- Establish global exact spectral and kernel information.

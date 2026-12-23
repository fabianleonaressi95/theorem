# T352 — Exact modular lower bound for the T340 Jacobian rank

## Objective

Replace the floating-point SVD rank claim at the symmetric witness t=1/2 with an exact algebraic lower-bound certificate.

## Exact coefficient field

At t=1/2, the Stachel octahedral construction has coordinates in Q(sqrt(2), sqrt(3)). The T340 analytic-form Jacobian coefficients lie in the localization Z[1/6, sqrt(2), sqrt(3)].

Use the specialization into F_1009
- sqrt(2) -> 439, with 439^2 = 2 mod 1009;
- sqrt(3) -> 149, with 149^2 = 3 mod 1009.

Both denominators 2 and 3 are invertible modulo 1009, so this is a valid specialization of the coefficient ring.

## Certificate

The standalone audit reconstructs the exact 120x120 T340 twist Jacobian at t=1/2 over F_1009. Deterministic modular elimination selects a 113x113 minor whose determinant is

det(M_113) = 462 mod 1009.

Since this residue is nonzero, the corresponding algebraic determinant before specialization is nonzero. Therefore the characteristic-zero Jacobian rank at this witness is **at least 113**.

The six independent global SE(3) symmetry directions give the general exact upper bound rank <= 114. The modular audit also checks that the six gauge generators are independent and annihilated after specialization.

## Epistemic status

**EXACT_CERTIFICATE** for the lower bound rank >= 113 at the single symmetric witness t=1/2.

**OPEN** whether the exact rank there is 113 or 114. The remaining step is an exact seventh kernel vector (for example, the derivative of the one-parameter M_O branch in the frozen T323 configuration variety). This audit does not establish a neighborhood constant-rank theorem or global continuation from M_O to M_T.

## Reproducibility

Run:

```bash
python scripts/audits/t352_exact_modular_jacobian_minor.py
```

The report records the prime, square-root residues, pivot row/column sets, minor determinant residue, and the exact logical conclusion.

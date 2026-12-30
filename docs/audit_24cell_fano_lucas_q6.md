# Dossier: 24-cell, Fano, Lucas and Q6 — exact first audit

## Scope and epistemic status

The finite-field, Lucas and Hurwitz calculations use exact integer arithmetic. The T035 integration uses exact rational-pair arithmetic in Q(phi), with SymPy used only for exact algebraic simplification.

| Claim | Status |
|---|---|
| The 24 Hurwitz units give the 24 vertices of the standard 24-cell model | PROVED |
| Closure under quaternion multiplication | PROVED by 576 exact products |
| The Hurwitz units form a 24-element subset of the existing T035 model of 2I | PROVED by exact coordinate equality |
| |GL(3,2)| = 168 | PROVED |
| Fano plane has 7 points and 7 lines; GL(3,2) preserves incidence | PROVED |
| Lucas sequence modulo 10 has minimal period 12 and cycle 2,1,3,4,7,1,8,9,7,6,3,9 | PROVED |
| Natural GL(3,2) x GL(3,2) action on F2^3 x F2^3 has order 28224 and orbit sizes 1,7,7,49 | PROVED |
| A canonical equivariant map from the 24-cell/Hurwitz structure into Q6 | OPEN |

## Integration with the pre-existing quaternion audit T035

This dossier does not replace or re-run a parallel 2I construction. The repository already contains `audits/t035_exact_binary_icosahedral_model.py`, which constructs the 120 unit quaternions of the binary icosahedral group 2I (the 600-cell vertices) exactly over Q(phi), checks all 14,400 products for closure, unit norms, identity and inverses, and verifies the defining 2D SU(2) representation.

The present suite imports that exact T035 model and tests that the 24 Hurwitz units are literally a 24-element subset of its 120-element 2I vertex/group set. This certifies the subgroup inclusion at the level of the explicit quaternion group model. The CI installs SymPy because T035 uses it for exact algebraic simplification.

T035 remains the primary certificate for 2I/600-cell/SU(2); this PR adds the 24-unit subgroup inclusion and the separate Fano/Lucas/Q6 audits.

## Exact quaternion certificate

Vertices are represented in doubled coordinates: the eight integral units are the signed coordinate vectors with nonzero entry ±2; the sixteen half-integral units have all four entries ±1. Every vector has squared norm 4 in doubled coordinates. For doubled-coordinate vectors A,B, the product is represented by qmul(A,B)/2. The script checks divisibility by 2 and verifies that all 24×24 products lie in the same 24-element set. Quaternion conjugation verifies inverses.

## Fano and Q6

The seven Fano points are the nonzero vectors of F2^3. Each line is {a,b,a+b}. All 168 invertible 3x3 matrices over F2 are enumerated and checked to preserve the seven lines.

The product action GL(3,2) x GL(3,2) on F2^3 x F2^3 is computed directly from the orbit images of four representatives. The four orbits are disjoint and cover all 64 states, with sizes 1,7,7,49. This recovers the 64-state partition but does not identify the 24-cell with Q6.

## Reproduction

```bash
PYTHONPATH=scripts:. python -m unittest discover -s tests -p 'test_24cell_fano_lucas_q6.py' -v
python scripts/audit_24cell_fano_lucas_q6.py
```

All stated finite-field, Lucas and quaternion assertions are exact; no floating-point arithmetic is used. The global 24-cell-to-Q6 equivariant bridge remains OPEN.

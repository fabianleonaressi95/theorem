# Dossier: 24-cell, Fano, Lucas and Q6 — exact first audit

## Scope and epistemic status

This dossier tests finite, exact statements using integer arithmetic.

| Claim | Status |
|---|---|
| 24 Hurwitz unit vertices in the standard 24-cell model | PROVED (vertex count fixture) |
| |GL(3,2)| = 168 | PROVED |
| Fano plane has 7 points and 7 lines; GL(3,2) preserves incidence | PROVED |
| Lucas sequence modulo 10 has period 12 with cycle 2,1,3,4,7,1,8,9,7,6,3,9 | PROVED |
| Natural GL(3,2) x GL(3,2) action on F2^3 x F2^3 has order 28224 and orbit sizes 1,7,7,49 | PROVED |
| A canonical equivariant map from the 24-cell/Hurwitz structure into Q6 | OPEN |

## Important correction / limitation

The script records the 24 Hurwitz units as a vertex-count fixture. It does **not** yet certify closure under quaternion multiplication in the half-integral Hurwitz lattice: that requires a single exact common-denominator representation and a full multiplication closure test. The next revision should add that stronger certificate rather than overstate this count test.

Likewise, the Q6 product action is a well-defined independent construction; it does not establish a geometric identification with the 24-cell.

## Reproduction

Run:

```bash
python -m unittest discover -s tests -p 'test_*.py' -v
python scripts/audit_24cell_fano_lucas_q6.py
```

All finite field and Lucas calculations are exact; no floating-point arithmetic is used.

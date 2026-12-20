# T291 — Exact characteristic polynomials of the DH degree-five blocks

**Status:** exact algebraic certificate in progress; draft PR, no merge.

## Aim

T290 found a numerical resemblance between the affine-normalized partial heat trace of the positive (C_2) Davenport–Heilbronn block and the first five compact (D_5^{IV}) radial FEM modes. T291 removes the affine normalization from the Q6 side: it computes the exact characteristic polynomial of each of the two integer DH blocks.

## Correct inner product

The five-dimensional A5 representation is written in the augmentation basis (e_i-e_6), which has Gram matrix
[
G=I_5+mathbf1mathbf1^T.
]
The exact audit verifies (GB=(GB)^T) for each block. This is the self-adjointness condition in the invariant augmentation metric. It does not incorrectly assume the coordinate basis is orthonormal.

## Exact outputs

For each sign (C_2=pm), the audit computes over exact integer/rational arithmetic:

1. (p_B(x)=\det(xI_5-B)\in\mathbb Z[x]), with all six coefficients.
2. Factorization over (mathbb Q), discriminant, and square-freeness.
3. The exact polynomial of the normalized class average (B/90):
   [
   p_{B/90}(x)=\det(xI_5-B/90)=90^{-5}p_B(90x).
   ]
4. Rational isolating intervals for all real roots, with multiplicities (Sturm isolation).
5. Decimal roots for display only.

The exact polynomial and isolating intervals, rather than floating-point eigenvalues, are the main result.

## Relation to T290 and D5-IV

T290's closest normalized partial heat-trace match was the positive DH block. T291 determines its absolute finite-dimensional spectrum exactly. However, the D5-IV values from T289 remain finite-element approximations to a differential operator with a separate normalization and domain. Without a mathematically specified map and common operator scale, raw eigenvalues cannot be equated. T291 therefore supplies the exact Q6 spectral invariant needed for a later, properly normalized comparison; it does not claim a D5–Q6 spectral identity.

## Epistemic ledger

| Claim | Status |
|---|---|
| DH matrices | EXACT_CERTIFICATE inherited from T279-bis |
| Characteristic polynomials over (mathbb Z) | EXACT_CERTIFICATE |
| Factorization/discriminant over (mathbb Q) | EXACT_CERTIFICATE |
| Rational real-root isolating intervals | EXACT_CERTIFICATE |
| Decimal roots | NUMERIC |
| D5-IV spectral equivalence | OPEN |

## Reproduction

```bash
python -m pip install numpy scipy sympy
python -m audits.t291_exact_dh5_characteristic_polynomials
python -m unittest tests.test_t291_exact_dh5_characteristic_polynomials -v
```

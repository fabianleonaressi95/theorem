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


## Computed exact result

The CI-generated exact certificate gives the following factorizations in the raw integer convention:

For (C_2=+\),
[
\boxed{
p_+(x)=x^2\left(
x^3+801086x^2-834195764048x
-587884939267300992
\right).
}
]
For the normalized class average (B_+/90),
[
p_{+,\mathrm{avg}}(x)=
x^5+\frac{400543}{45}x^4
-\frac{208548941012}{2025}x^3
-\frac{302409948182768}{375}x^2.
]

For (C_2=-\),
[
\boxed{
p_-(x)=x^3\left(
x^2+1343278x+185403709232
\right).
}
]
For (B_-/90),
[
p_{-,\mathrm{avg}}(x)=
x^5+\frac{671639}{45}x^4
+\frac{46350927308}{2025}x^3.
]

These are exact polynomial identities over (mathbb Z) and (mathbb Q), not numerical fits.

### Exact kernel and inertia

Because (GB) is exactly symmetric and (G) is positive definite, each block is self-adjoint in the invariant augmentation inner product and has real spectrum. The exact ranks and inertias are:

| Sector | Exact rank | Nullity | Negative | Zero | Positive |
|---|---:|---:|---:|---:|---:|
| (C_2=+\) | 3 | 2 | 2 | 2 | 1 |
| (C_2=-\) | 2 | 3 | 2 | 3 | 0 |

Thus the positive-sign block is **indefinite**, while the negative-sign block is negative semidefinite. Both have a nontrivial exact kernel. Their discriminants vanish because zero is a repeated eigenvalue; this is not a failure of the audit but an exact degeneracy.

Approximate roots of the raw integer blocks, for orientation only:

- (C_2=+\): (-1066381.544735, -621596.831695, 0, 0, 886892.376429).
- (C_2=-\): (-1187095.338684, -156182.661316, 0, 0, 0).

For the class-average operators (B/90), divide these numbers by 90.

### Consequence for the D5 comparison

The compact D5-IV Dirichlet operator in T289 is positive. Therefore neither unshifted DH block can be identified with it by a positive scalar rescaling or an isometric conjugacy: the positive-sign block is indefinite and the negative-sign block has no positive eigenvalues. This is an exact signature obstruction to a **direct, unshifted** identification.

It does not exclude a shifted operator (B+cI), a different Q6 sector, or a separately justified transform. But an additive shift would have to be derived from the operator construction, not chosen merely to force agreement. T290's affine-normalized heat-trace resemblance deliberately erased that shift information, so it remains only a shape comparison.

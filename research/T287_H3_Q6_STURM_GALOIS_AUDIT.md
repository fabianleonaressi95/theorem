# T287 — Exact Sturm and Galois audit of H3–Q6 spectra

## Objective

T286 certified the characteristic polynomials of all eight noncentral Fourier
blocks. T287 advances from polynomial factorization to exact real-root
isolation and square-freeness.

## Method

For rational blocks, the audit computes the exact discriminant, checks
square-freeness, and uses Sturm-based rational isolating intervals for every
real root.

For a block over Q(sqrt(5)), it computes the discriminant in the base field
and forms the rational norm polynomial p(x) sigma(p)(x). Sturm isolation is
then applied to this rational polynomial. Its real roots are precisely the
union of roots belonging to the block and its Galois conjugate. The audit
does not assign individual norm roots to 3 versus 3'; that requires a further
exact root-identification step.

Both degree-five rational blocks are checked to have a simple zero root.

## Epistemic status

| Claim | Status |
|---|---|
| Discriminants and square-freeness | EXACT_CERTIFICATE |
| Exact real-root isolating intervals | EXACT_CERTIFICATE |
| Rational norm polynomial for golden-field blocks | EXACT_CERTIFICATE |
| Assignment of norm roots to 3 or 3' | OPEN |
| Splitting fields and eigenvectors over them | OPEN |
| PSU–AntiTwin filter | OPEN |

No floating-point eigenvalue approximation is used and no physical particle
interpretation is inferred.

## Reproduction

    python -m pip install sympy
    python -m audits.t287_h3_q6_sturm_galois_audit
    python -m unittest tests.test_t287_h3_q6_sturm_galois_audit -v

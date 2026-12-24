# T288 — Galois groups of the rational quartic spectral factors

## Objective

T286 produced four irreducible quartic factors over Q: one in each rational
4D or 5D Fourier block. T287 certified their square-freeness. T288 computes
the exact permutation Galois group of each quartic over Q.

## Method

The audit reconstructs the exact quartic factors from T286 and checks
irreducibility over Q. It then uses exact algebraic number theory to compute
the permutation Galois group. The action must be transitive, as required for
an irreducible polynomial. Since the polynomials are separable in
characteristic zero, the order of the Galois group equals the degree of the
splitting field over Q.

No numerical roots are used. The output includes exact group order and
permutation generators. This is a Galois-group and splitting-field-degree
certificate; it does not yet construct a primitive element or defining
polynomial for the splitting field.

## Scope limits

The four cubic blocks over Q(sqrt(5)) are deliberately not passed to the
rational Galois-group routine. Their splitting fields require a relative
number-field treatment. Eigenvectors over the higher splitting fields are
also not constructed here.

## Epistemic status

| Claim | Status |
|---|---|
| Irreducibility of the four rational quartics | EXACT_CERTIFICATE |
| Their permutation Galois groups over Q | EXACT_CERTIFICATE |
| Splitting-field degrees over Q | EXACT_CERTIFICATE |
| Explicit splitting-field generators and defining polynomials | OPEN |
| Splitting fields of the Q(sqrt(5)) cubic blocks | OPEN |
| Eigenvectors over splitting fields | OPEN |
| PSU–AntiTwin filter | OPEN |

## Reproduction

    python -m pip install sympy
    python -m audits.t288_h3_q6_rational_quartic_galois_groups
    python -m unittest tests.test_t288_h3_q6_rational_quartic_galois_groups -v

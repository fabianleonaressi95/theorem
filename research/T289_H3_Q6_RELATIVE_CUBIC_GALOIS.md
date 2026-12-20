# T289 — Relative Galois groups of the H3–Q6 golden-field cubics

## Objective

T286 produced four cubic characteristic factors over K = Q(sqrt(5)), in
the 3, 3', and two C2-sign sectors. T287 certified square-freeness over K.
T289 determines irreducibility, relative Galois groups, and splitting-field
degrees for each cubic.

## Exact criterion

For an irreducible separable cubic over a field of characteristic zero, the
permutation Galois group is A3 (isomorphic to C3) if its discriminant is a
square in the base field, and S3 otherwise. The audit decides squarehood
inside Q(sqrt(5)) exactly. For a+b sqrt(5), it uses the rational norm and
the two rational-square conditions arising from
(u+v sqrt(5))^2 = a+b sqrt(5); no numerical approximation is used.

The splitting-field degree over K is therefore 3 or 6. Since K has degree
two over Q and is contained in the splitting field, the absolute degree over
Q is twice the relative degree.

## Scope limits

This task does not construct explicit primitive elements or defining
polynomials for the relative splitting fields. It does not compute the joint
normal closure of the four cubics over Q, eigenvectors over their splitting
fields, or the PSU–AntiTwin filter.

## Epistemic status

| Claim | Status |
|---|---|
| Irreducibility and separability over Q(sqrt(5)) | EXACT_CERTIFICATE |
| Relative permutation Galois groups C3 or S3 | EXACT_CERTIFICATE |
| Relative and absolute splitting-field degrees | EXACT_CERTIFICATE |
| Explicit relative splitting-field generators | OPEN |
| Joint normal closure over Q | OPEN |
| Eigenvectors over splitting fields | OPEN |
| PSU–AntiTwin filter | OPEN |

## Reproduction

    python -m pip install sympy
    python -m audits.t289_h3_q6_relative_cubic_galois
    python -m unittest tests.test_t289_h3_q6_relative_cubic_galois -v

# T290 — Explicit splitting fields of the H3–Q6 golden cubics

## Objective

T289 proves that all four cubic factors over K = Q(sqrt(5)) have relative
Galois group S3 and splitting-field degree six. T290 makes each field
explicit by giving a tower and a primitive element with its minimal
polynomial over K.

## Construction

For a cubic f over K, choose a root alpha and let delta satisfy
delta^2 = disc(f). In the irreducible S3 case, the splitting field is
K(alpha, delta). The extension K(alpha)/K has degree three; because the
discriminant is nonsquare, adjoining delta gives degree two more. Thus the
splitting field has degree six over K.

The audit searches small positive integers c for a primitive element
theta = alpha + c*delta. Its candidate polynomial is computed exactly as

    Res_y(f(y), (z-y)^2 - c^2*disc(f)).

An irreducible degree-six resultant certifies that theta generates the
whole splitting field. No floating-point arithmetic is used.

## Scope limits

The joint normal closure over Q, intersections/relations among the four
splitting fields, eigenvectors over these fields, and the PSU–AntiTwin
filter remain OPEN.

## Epistemic status

| Claim | Status |
|---|---|
| Tower description K(alpha, sqrt(discriminant)) | EXACT_CERTIFICATE |
| Primitive element for each cubic splitting field | EXACT_CERTIFICATE |
| Degree-six minimal polynomial over K | EXACT_CERTIFICATE |
| Joint normal closure over Q | OPEN |
| Relations among the four splitting fields | OPEN |
| Eigenvectors over splitting fields | OPEN |
| PSU–AntiTwin filter | OPEN |

## Reproduction

    python -m pip install sympy
    python -m audits.t290_h3_q6_explicit_cubic_splitting_fields
    python -m unittest tests.test_t290_h3_q6_explicit_cubic_splitting_fields -v

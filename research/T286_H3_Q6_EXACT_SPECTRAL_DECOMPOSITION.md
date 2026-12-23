# T286 — Exact spectral decomposition of the H3–Q6 Fourier blocks

## Objective

T284 and T285 construct the eight noncentral Fourier matrices of the induced
operator, four over Q (degrees 4 and 5, each with both C2 signs) and four over
Q(sqrt(5)) (the Galois-conjugate degrees 3 and 3', each with both signs).
T286 computes their characteristic polynomials and factors them over the
respective coefficient fields.

## Method

The audit imports and reconstructs the matrices from the T284/T285 source
certificates. It uses exact symbolic arithmetic only. For every block it
checks that the coefficient of x^(n-1) in det(xI-B) is -tr(B), factors the
characteristic polynomial over Q or Q(sqrt(5)), and computes exact nullspaces
for every linear factor over that base field.

An irreducible factor of degree greater than one is retained as an exact
polynomial. Its roots are not replaced by decimal approximations, and no
claim is made that they lie in the base field. Splitting fields and
eigenspaces over those extensions remain a separate task.

The two 3D representations are Galois conjugate. For each C2 sign, the audit
checks that conjugating sqrt(5) to -sqrt(5) in one characteristic polynomial
gives the other exactly.

## Interpretation limits

These are spectra of the representation-theoretic Fourier blocks of the
T280 induced Gram operator under the conventions fixed in T283–T285. They
are not, without a further theorem, particle masses, physical frequencies,
or a PSU–Anti-Twin selection rule. In particular, a central character scalar
from T283 is not interchangeable with an eigenvalue of a noncentral block.

## Epistemic status

| Claim | Status |
|---|---|
| Characteristic polynomials of all eight blocks | EXACT_CERTIFICATE |
| Factorization over Q and Q(sqrt(5)) | EXACT_CERTIFICATE |
| Eigenspaces for base-field linear factors | EXACT_CERTIFICATE |
| Galois conjugacy of 3D/3' characteristic polynomials | EXACT_CERTIFICATE |
| Splitting fields of higher-degree factors | OPEN |
| Eigenspaces over splitting fields | OPEN |
| PSU–AntiTwin filter interpretation | OPEN |

## Reproduction

    python -m pip install sympy
    python -m audits.t286_h3_q6_exact_spectral_decomposition
    python -m unittest tests.test_t286_h3_q6_exact_spectral_decomposition -v

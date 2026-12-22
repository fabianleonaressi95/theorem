# T295 — Exact eigenvector certificates for H3–Q6 Fourier blocks

## Objective

T286 computes the exact characteristic polynomials and base-field eigenspaces
of the eight noncentral Fourier blocks. T295 independently reconstructs the
four rational matrices from T284 and the four golden-field matrices from T285,
then checks the eigenvector equations and basis dimensions directly.

## Exact checks

For every eigenpair recorded by T286, T295 verifies
\[
(B-\lambda I)v=0
\]
entry by entry in \(\mathbb Q\) or \(\mathbb Q(\sqrt5)\). It also checks
that the listed vectors are linearly independent, that their number equals
the recorded geometric multiplicity, and that geometric multiplicity does
not exceed algebraic multiplicity.

The audit is intentionally limited to eigenvalues whose linear factors lie
in the relevant base field. It does not manufacture eigenvectors for roots
of higher-degree factors.

## Epistemic status

| Claim | Status |
|---|---|
| Exact right-eigenvector residuals for base-field linear factors | EXACT_CERTIFICATE |
| Independence of listed eigenvectors | EXACT_CERTIFICATE |
| Agreement with recorded geometric multiplicities | EXACT_CERTIFICATE |
| Eigenvectors over splitting fields of higher-degree factors | OPEN |
| Canonical eigenbasis under basis changes | OPEN |
| Full Galois transport of 3 and 3′ eigenvectors | OPEN |
| PSU–AntiTwin selection rule | OPEN |

These are algebraic eigenspaces of the representation-theoretic Fourier
blocks. They are not, without a separate physical criterion, particle
states, masses, or frequencies.

## Reproduction

    python -m pip install sympy
    python -m audits.t295_h3_q6_exact_eigenvector_certificates
    python -m unittest tests.test_t295_h3_q6_exact_eigenvector_certificates -v

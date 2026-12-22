# T292 — Absolute Galois extension of the H3–Q6 cubic compositum

## Objective

T291 determines the compositum E over K = Q(sqrt(5)) of the four cubic
splitting fields: Gal(E/K) = S3^4 and [E:K] = 1296. T292 determines the
extension over Q by certifying the action of the nontrivial automorphism
of K/Q.

## Exact coefficient-conjugation audit

For each sign sector, the audit compares the cubic polynomial in the 3
block with the 3' polynomial obtained by sqrt(5) -> -sqrt(5). It then
performs the same comparison on the T290 degree-six primitive minimal
polynomials and verifies that the primitive-element choices match.

These exact polynomial identities identify the two relative splitting
fields in each pair and provide an involutive lift exchanging them.
The two sign sectors are preserved.

## Group structure

The kernel over K is S3^4 by T291. The quotient Gal(K/Q) is C2. The
coefficient-conjugation lifts exchange 3_+ with 3'_+ and 3_- with 3'_-.
Their paired construction squares to the identity, so the exact sequence
splits. Therefore

    Gal(E/Q) ~= (S3 x S3 x S3 x S3) semidirect C2,

where C2 acts by the simultaneous double transposition of the two
Galois-conjugate pairs. Its order, and the degree [E:Q], is 2*6^4=2592.

## Scope limits

Explicit permutation generators and relations for each S3 factor,
eigenvectors over the absolute normal closure, and the PSU–AntiTwin
filter remain OPEN.

## Epistemic status

| Claim | Status |
|---|---|
| Coefficient conjugation of the four cubic blocks | EXACT_CERTIFICATE |
| Conjugation of the four primitive degree-six defining polynomials | EXACT_CERTIFICATE |
| Split extension structure over Q | EXACT_CERTIFICATE |
| Absolute group order and normal-closure degree 2592 | EXACT_CERTIFICATE |
| Explicit S3 permutation generators/relations | OPEN |
| Eigenvectors over the absolute normal closure | OPEN |
| PSU–AntiTwin filter | OPEN |

## Reproduction

    python -m pip install sympy
    python -m audits.t292_h3_q6_absolute_galois_extension
    python -m unittest tests.test_t292_h3_q6_absolute_galois_extension -v

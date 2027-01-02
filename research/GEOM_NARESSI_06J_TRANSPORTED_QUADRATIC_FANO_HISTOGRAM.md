# GEOM-NARESSI-06J — transported quadratic forms against the fixed Fano spread

## Purpose

This dossier separates two operations that must not be conflated:

1. a binary linear twist (A\in GL(12,2)) acting in the nested DQI coordinate system;
2. the fixed Desarguesian Fano 3-spread in the polynomial representation of (GF(2^{12})).

The nested coordinate basis is the ordered 12-column basis
[
(001,3a9,4ae,3ef,46a,609,290,08e,6da,9d0,6d8,54c)_{16}.
]
It maps nested coordinates ((a,b,c,d)\in GF(8)^4), three bits per entry, to polynomial-basis field words. Let this binary map be (B).

The base quadratic form is
[
q(a,b,c,d)=a\cdot c+b\cdot d\in GF(2),
]
where the dots are the ordinary three-bit binary dot products, not multiplication in (GF(8)).

For a twist (A) in the nested φ-coordinate basis, the target pulled back to polynomial field coordinates is
[
q_A(v)=q(A^{-1}B^{-1}v).
]
The target set is (F_A=\{v:q_A(v)=1\}), and has 2016 elements because invertible coordinate changes preserve cardinality.

## Exact audit

Added:
`scripts/audit_geom_naressi_06j_transported_quadratic_spread.py`

Input JSON contains 12 column vectors for each (A), expressed in the nested ((a,b,c,d)) coordinate basis. The script:

- checks invertibility exactly over (GF(2));
- constructs the 585 original planes (\alpha^r GF(8));
- applies (B^{-1}), then (A^{-1}), to each of their seven nonzero points;
- evaluates (q) and counts target points on each original plane;
- reports the histogram of plane intersections and verifies the 2016-point total.

The identity self-test is designed to reproduce the previously certified base histogram
[
(N_0,N_2,N_4,N_6)=(45,180,252,108).
]
This commit adds the executable audit and its regression assertion. A CI run or local execution result must be checked separately before marking the script test PASS.

## Interpretation

For every invertible (A), the transported spread (A(\mathcal S)) is again a Desarguesian Fano spread. That statement concerns the spread transported with the twist. The histogram above instead measures (F_A) against the original, fixed spread Σ. These are different questions.

- If (A\in\Gamma L(4,8)), the fixed spread is preserved.
- For a general (A\in GL(12,2)), the transported spread remains Fano, but need not align with the fixed one.
- The fixed-spread intersection histogram can therefore change with (A). Its sum weighted by intersection sizes must remain 2016, since the 585 planes partition all 4095 nonzero field words and (F_A) has 2016 elements.

## Epistemic register

- **PROVED:** (F_A) has 2016 points for every invertible (A); (A(\mathcal S)) is a Desarguesian spread; the weighted histogram sum is 2016.
- **EXACT_CERTIFICATE (base case):** the identity twist has histogram ((45,180,252,108)), as established in GEOM-NARESSI-06H.
- **OPEN:** run the new script's identity regression in CI; obtain authentic per-constraint (A_\alpha) matrices and their exact φ-coordinate convention; compute the empirical 4095-histogram family; establish whether any common subgroup, quadratic invariant, or aggregate incidence structure survives all twists.
- **NOT CLAIMED:** the new script has not yet been run against the actual 893-qubit candidate's constraint matrices.

## Relation to TBT-OPI

Definition III.5 of Khattar et al. samples independent random invertible binary matrices for the asymptotic TBT-OPI problem. That mathematical distribution is not evidence that a particular 893-qubit decoder bundle contains or uses a recoverable list of those matrices. The concrete instance association remains a separate provenance question.

## References

- Khattar et al., *Verifiable Quantum Advantage via Optimized DQI Circuits*, arXiv:2510.10967, Definition III.5, Lemma III.6, and the definition of (S_k).
- GEOM-NARESSI-06G: nested finite-field tower.
- GEOM-NARESSI-06H: base Fano spread and base intersection histogram.
- GEOM-NARESSI-06I: fixed-spread stabilizer and matrix-input conventions.

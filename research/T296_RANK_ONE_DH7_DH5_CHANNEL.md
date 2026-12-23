# T296 — Rank-one channel: period 7 / period 5

## Scope

This note isolates the mathematical content of the common-eigenvalue result recorded in T278 (PR #1656). It does not rename or overwrite the repository's earlier T281 tasks: T281 is already used by the H3 commutant audit. This follow-up is therefore numbered T296, after the current T295 chain.

## Fixed operator pair and inherited data

T278 compares the seven-dimensional period-7 Singer/Fano Cayley phase with the period-5 Davenport–Heilbronn class-average operators on Q6 cubical cochains.

The T278 report records:

- degree 0: no common eigenvalue;
- degrees 1 and 2: the only common eigenvalue is 1;
- dimensions of the corresponding Sylvester/intertwiner kernels: 72 and 174;
- every intertwiner in each of those two kernels has rank at most one.

These are inherited T278 results, not recomputed by this note. T278 labels the spectral comparison numerical. This document does not upgrade it to an exact certificate.

## Linear-algebraic consequence

For diagonalizable finite-dimensional operators A and B over a common splitting field, an intertwiner X satisfies

\[
AX=XB.
\]

Writing E_A(λ) and E_B(λ) for eigenspaces, X maps E_B(λ) into E_A(λ), and vanishes on eigenspaces of B whose eigenvalues are absent from A. Thus

\[
\operatorname{Hom}_{A,B}(B,A)
\cong \bigoplus_{\lambda\in\operatorname{Spec}(A)\cap\operatorname{Spec}(B)}
\operatorname{Hom}(E_B(\lambda),E_A(\lambda)).
\]

If 1 is the only common eigenvalue, the intertwiner space is supported entirely on the 1-eigenspaces. Its dimension is

\[
\dim E_A(1)\,\dim E_B(1).
\]

If, in addition, every intertwiner has rank at most one and the intertwiner space is nonzero, then

\[
\min(\dim E_A(1),\dim E_B(1))=1.
\]

Consequently, the reported dimensions 72 and 174 imply, under the diagonalizability and common-field hypotheses, a one-dimensional 1-eigenspace on one side and a 72- or 174-dimensional 1-eigenspace on the other. The T278 summary alone does not identify which operator supplies the line; the matrices/eigenvectors must be inspected to orient the channel.

## What is and is not canonical

A one-dimensional eigenspace is a canonical line once the operators and field are fixed. A particular nonzero rank-one map is not canonical merely from the existence of that line: it also requires a covector on the opposite eigenspace (or additional structure selecting one, for example a distinguished invariant vector, pairing, or normalized projection).

Therefore the phrase “canonical rank-one channel” remains OPEN until the large eigenspace is equipped with and justified by such additional data. No physical interpretation, PSU–Anti-Twin filter, or value of alpha_em follows.

## Exact follow-up protocol

1. Recover the actual T278 matrices and their field of definition.
2. Certify diagonalizability (or replace eigenspace language with generalized eigenspaces).
3. Compute the exact nullspace of the Sylvester map X ↦ AX − XB.
4. Compute exact dimensions of ker(A−I) and ker(B−I), and identify which one is one-dimensional.
5. Produce a basis vector for the line and a basis for the opposite 1-eigenspace.
6. Test candidate covectors against the actual H3/A5 action and the existing five-dimensional coexact sector. Do not select one by numerical convenience.
7. Only then decide whether a nonzero rank-one map is equivariant for any additional group action, and whether it composes with the existing T279-bis restriction.

## Epistemic status

- **NUMERICALLY REPORTED (inherited from T278):** common-eigenvalue and intertwiner-dimension data.
- **CONDITIONAL:** the eigenspace-dimension deduction above, conditional on diagonalizability and the stated common-field setting.
- **OPEN:** orientation of the one-dimensional eigenspace; canonical covector; exact rank-one intertwiner; compatibility with H3/A5 and the five-dimensional coexact sector; any D5-IV or physical interpretation; any alpha_em derivation.
- **NOT CLAIMED:** a new computation of the T278 spectra or a verification of T278 CI.


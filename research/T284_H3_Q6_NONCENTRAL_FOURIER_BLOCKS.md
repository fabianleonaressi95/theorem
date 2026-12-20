# T284 — Noncentral Fourier matrices for the rational H3–Q6 blocks

## Objective

T283 computed exact character traces and central projection scalars for the operator
\[
A=T^T D_2^T D_2T=\sum_{g\in H_3}c(g)R(g),\qquad H_3=A_5\times C_2.
\]
T284 advances from traces to actual matrix representatives for the rational irreducible
blocks of degrees 4 and 5.

## Explicit representations

- **Degree 4:** the augmentation subspace (coordinate sum zero) of the natural
  five-point permutation representation of \(A_5\).
- **Degree 5:** the augmentation subspace of the permutation representation of
  \(A_5\) by conjugation on its six Sylow-5 subgroups.
- **The two C2 sectors:** the same A5 representation, with the C2 factor acting
  by \(+I\) or \(-I\).

For a permutation action on \(n\) labels, the implementation uses the basis
\(e_1-e_n,\ldots,e_{n-1}-e_n\). Matrices act on column vectors. For each
representation and sign sector it computes
\[
B_{\rho,\varepsilon}
=\sum_{(p,b)\in A_5\times C_2}
c(p,b)(-1)^{\varepsilon b}\rho(p).
\]
The coefficient convention is fixed by the T280 Gram matrix:
\(c(g)=A[e,g]\). This convention is stated explicitly so that a later
inverse/transpose Fourier convention cannot be silently conflated with it.

## Exact checks

The audit:
1. reconstructs the T279 intertwiner and T280 Gram matrix from source;
2. constructs the six Sylow-5 subgroups directly from the order-five elements;
3. verifies the representation law \(\rho(g)\rho(h)=\rho(gh)\) for all
   120-by-120 ordered pairs in each degree;
4. computes all four rational blocks over the integers;
5. checks that each matrix trace agrees exactly with the corresponding T283
   character trace.

The trace comparison is an independent consistency check, not a claim that
the trace determines the matrix. The full matrices, including off-diagonal
entries, are emitted in the audit JSON.

## Scope and epistemic status

| Claim | Status |
|---|---|
| Explicit degree-4 and degree-5 representations | EXACT_CERTIFICATE |
| Representation laws for all group pairs | EXACT_CERTIFICATE |
| Four rational noncentral Fourier matrices | EXACT_NONCENTRAL_FOURIER_MATRIX_CERTIFICATE |
| Agreement of their traces with T283 | EXACT_CERTIFICATE |
| Degree-3 Galois-conjugate matrices over \(\mathbb Q(\sqrt5)\) | OPEN |
| Spectral decomposition/eigenspaces of the blocks | OPEN |
| PSU–Anti-Twin filter interpretation | OPEN |

The matrices are exact integer data. This task does not infer a physical
particle assignment or a PSU–Anti-Twin selection rule from the representation
theory alone.

## Reproduction

    python -m audits.t284_h3_q6_noncentral_fourier_blocks
    python -m unittest tests.test_t284_h3_q6_noncentral_fourier_blocks -v

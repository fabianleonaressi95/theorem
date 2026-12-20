# T283 — Character/Fourier traces of the induced H3–Q6 operator

## Purpose

T282 established the rational Wedderburn factors. T283 now evaluates the character transform of the actual T280 operator
\[
A=T^T D_2^T D_2 T=\sum_{g\in H_3}c(g)R(g)
\]
on all ten irreducible complex characters of (H_3=A_5\times C_2).

For every irreducible character (chi_\rho), it computes exactly
\[
\operatorname{tr}(\rho(A))=\sum_g c(g)\chi_\rho(g),
\qquad
\lambda_\rho^{\mathrm{cen}}=
\frac{1}{\dim\rho}\sum_g c(g)\chi_\rho(g).
\]
The second quantity is the scalar by which the central projection of (A) acts in that irreducible block. The two degree-three characters are evaluated in (\mathbb Q(\sqrt5)); exchanging the labels of the two order-five classes exchanges their Galois conjugates.

## What this does and does not establish

- Exact character traces for the specific T280 operator: computed without floating point.
- Central projection scalars in all irreducible blocks: computed exactly.
- Full matrices of the noncentral part in each irreducible representation: still OPEN.
- Eigenvalues and eigenspaces of those noncentral matrices: still OPEN.
- A physical PSU–Anti-Twin filter: still OPEN.

Character traces do not determine a noncentral matrix up to conjugacy. T283 therefore does not claim that the scalar central projection is the full Fourier block.

## Reproducibility

    python -m audits.t283_h3_q6_fourier_block_traces
    python -m unittest tests.test_t283_h3_q6_fourier_block_traces -v

## Epistemic ledger

| Claim | Status |
|---|---|
| Character transform of T280 operator | EXACT_CHARACTER_TRACE_CERTIFICATE |
| Central scalar on each irreducible block | EXACT_CHARACTER_TRACE_CERTIFICATE |
| Full noncentral Fourier matrices | OPEN |
| PSU–Anti-Twin filter identification | OPEN |

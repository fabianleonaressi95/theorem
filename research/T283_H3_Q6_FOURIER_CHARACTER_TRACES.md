# T283 — Character/Fourier traces of the induced H3–Q6 operator

## Purpose

T282 established the rational Wedderburn factors. T283 evaluates the character transform of the actual T280 operator
\[
A=T^T D_2^T D_2 T=\sum_{g\in H_3}c(g)R(g)
\]
on all ten irreducible complex characters of \(H_3=A_5\times C_2\).

For every irreducible character \(\chi_\rho\), it computes exactly
\[
\operatorname{tr}(\rho(A))=\sum_g c(g)\chi_\rho(g),
\qquad
\lambda_\rho^{\mathrm{cen}}=
\frac{1}{\dim\rho}\sum_g c(g)\chi_\rho(g).
\]
The second quantity is the scalar by which the central projection of \(A\) acts in that irreducible block. The two degree-three characters are evaluated in \(\mathbb Q(\sqrt5)\); exchanging the labels of the two order-five classes exchanges their Galois conjugates.

## Corrected conjugacy-class construction

The initial version tried to distinguish the two order-five classes using the exact permutation representative of each class in \(A_5\times C_2\). That key was not conjugacy-invariant, and caused two distinct classes to collapse to one signature.

The corrected implementation computes the five conjugacy classes directly in \(A_5\), by conjugation under all 60 elements, and only then forms their product with the two \(C_2\) sectors. It checks the class sizes
\[
1,15,20,12,12
\]
in \(A_5\), and the ten product classes in \(A_5\times C_2\), of sizes
\[
1,1,15,15,20,20,12,12,12,12.
\]
The labels \(5a\) and \(5b\) are canonical only relative to the deterministic representative ordering; their exchange is precisely the Galois conjugation of the degree-three character values.

## Exact central projection scalars

The CI audit produced the following exact scalars \(\lambda_\rho^{\mathrm{cen}}\):

| A5 character | C2 sign | Central scalar |
|---|---:|---:|
| 1 | + | \(765296\) |
| 1 | − | \(283056\) |
| 3 | + | \(737569-\frac{332461}{3}\sqrt5\) |
| 3 | − | \(\frac{1035601}{3}+\frac{173585}{3}\sqrt5\) |
| 3' | + | \(737569+\frac{332461}{3}\sqrt5\) |
| 3' | − | \(\frac{1035601}{3}-\frac{173585}{3}\sqrt5\) |
| 4 | + | \(1016567\) |
| 4 | − | \(1241208\) |
| 5 | + | \(\frac{2630974}{5}\) |
| 5 | − | \(\frac{2789274}{5}\) |

These are character-trace-derived central scalars, not eigenvalues of the full noncentral Fourier matrices.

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

GitHub Actions run 7 completed successfully: the exact audit and all five regression tests passed.

## Epistemic ledger

| Claim | Status |
|---|---|
| A5 and A5×C2 conjugacy classes | EXACT_CERTIFICATE |
| Character transform of T280 operator | EXACT_CHARACTER_TRACE_CERTIFICATE |
| Central scalar on each irreducible block | EXACT_CHARACTER_TRACE_CERTIFICATE |
| Full noncentral Fourier matrices | OPEN |
| PSU–Anti-Twin filter identification | OPEN |

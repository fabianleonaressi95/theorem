# T295 — Exact A5 leakage of the DH degree-five kernels

**Status:** exact audit submitted to CI; draft PR, no merge.

## Question

T294 identifies the full signed stabilizer as the central factor \(C_2\). T295 removes that scalar factor and measures how the pure \(A_5\) action moves each rational kernel.

## Exact calculation

For each block \(B_\pm\), compute a rational basis matrix \(K_\pm\) of \(\ker B_\pm\). For every one of the 59 nonidentity elements \(g\in A_5\), calculate
\[
L_\pm(g)=B_\pm\rho(g)K_\pm
\]
and
\[
\dim\bigl(K_\pm\cap\rho(g)^{-1}K_\pm\bigr)
=\dim K_\pm-\operatorname{rank}L_\pm(g).
\]
All ranks and nullspaces are over \(\mathbb Q\), using exact arithmetic. No representation on the kernel is assumed.

## Expected regression checkpoints

- Plus kernel dimension: 2; minus kernel dimension: 3.
- 59 nonidentity A5 elements are checked in each sector.
- The tests expect leakage rank 2 for every nonidentity element.
- Consequently the expected intersection dimensions are 0 in the plus sector and 1 in the minus sector.

These are assertions to be confirmed by the current CI run, not claims inferred from earlier stabilizer counts.

## Interpretation boundary

If the audit passes, both kernels are non-invariant under the pure \(A_5\) action. The elementwise intersection dimensions quantify the failure of invariance. They do not, by themselves, define a common invariant subrepresentation, a Möbius symmetry, or a \(D_5^{IV}\) Cartan mode.

## Reproduction

\`\`\`bash
python -m audits.t295_dh5_a5_kernel_leakage
python -m unittest tests.test_t295_dh5_a5_kernel_leakage -v
\`\`\`

## Epistemic ledger

| Claim | Status |
|---|---|
| Exact elementwise leakage ranks | EXACT_CERTIFICATE if CI passes |
| Exact kernel intersections | EXACT_CERTIFICATE if CI passes |
| Common geometric residual | OPEN |
| Möbius interpretation | OPEN |
| \(D_5^{IV}\) identification | OPEN |

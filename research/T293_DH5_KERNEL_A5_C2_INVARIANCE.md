# T293 — Exact A5 × C2 stability of the DH degree-five kernels

**Status:** exact audit submitted for CI; draft PR, no merge.

## Question

T291 proved that the two DH degree-five blocks have nullities 2 and 3. A repeated zero eigenvalue alone does not explain those dimensions. The next question is whether each kernel is stable under the natural signed action of (A_5\times C_2), or whether it is merely the kernel of a particular noncentral operator.

## Construction

The audit reuses the exact T279-bis Fourier blocks. The degree-five representation is the augmentation representation obtained from the action of (A_5) by conjugation on its six Sylow-5 subgroups. The central (C_2) factor acts by (+1) in the positive block and by (-1) in the negative block.

For each block (B_\pm\in M_5(\mathbb Z)), it computes an exact rational basis matrix (K_\pm) of \(\ker B_\pm\). It then checks, for all 120 group elements,
\[
B_\pm\,\rho_\pm(g)K_\pm=0.
\]
This is an exact criterion for kernel stability. If stable, the script reconstructs the restricted matrices
\[
\rho_{\ker}(g)=(K^T K)^{-1}K^T\rho_\pm(g)K
\]
and verifies all 120² multiplication identities exactly. No floating-point arithmetic is used.

## Interpretation rules

- If the residual ranks all vanish, the kernel is an actual (A_5\times C_2)-subrepresentation; the restricted action matrices provide an exact certificate.
- If any residual rank is nonzero, the kernel is not invariant under this action. Its dimension must then not be described as the dimension of an (A_5\times C_2) sector.
- Either outcome concerns this finite-dimensional representation only. It does not identify a Cartan mode, a (D_5^{IV}) eigenfunction, or a physical degree of freedom.

## Reproduction

```bash
python -m audits.t293_dh5_kernel_a5_invariance
python -m unittest tests.test_t293_dh5_kernel_a5_invariance -v
```

## Epistemic ledger

| Claim | Status |
|---|---|
| Kernel bases over \(\mathbb Q\) | EXACT_CERTIFICATE |
| Stability under the specified finite group | EXACT_CERTIFICATE if residual checks pass |
| Restricted action law | EXACT_CERTIFICATE if kernel is stable |
| Cartan / geometric interpretation | OPEN |
| D5-IV spectral identification | OPEN |


## CI result — exact outcome

GitHub Actions completed successfully: all eight workflow steps passed, including the exact audit, three regression tests, JSON validation, and artifact upload.

The machine-readable certificate checks all 120 elements in each signed sector and gives:

| Sector | Kernel dimension | Elements preserving kernel | Elements not preserving kernel | Residual-rank histogram |
|---|---:|---:|---:|---|
| \(C_2=+\) | 2 | 2 | 118 | rank 0: 2; rank 2: 118 |
| \(C_2=-\) | 3 | 2 | 118 | rank 0: 2; rank 2: 118 |

Both kernels are therefore **not invariant under the full \(A_5\times C_2\) action**. Their nullities are exact operator degeneracies, not dimensions of invariant subrepresentations of this specified group action.

The rational kernel bases are recorded in the JSON artifact. Since neither kernel is invariant, no restricted representation matrices are defined. The identity of the two kernel-preserving group elements, their subgroup structure, and any geometric interpretation remain OPEN.

**Status:** exact kernel and non-invariance certificate; CI PASS. This does not establish a Cartan mode or a \(D_5^{IV}\) identification.

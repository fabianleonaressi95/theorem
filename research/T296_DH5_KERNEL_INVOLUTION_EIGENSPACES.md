# T296 — Exact eigenspace geometry of the DH5 kernel stabilizer

## Objective

Continue T293–T294 without repeating the A5-invariance or stabilizer search. T293 found that each degree-five DH kernel is not A5 x C2-invariant; T294 identified the same order-two stabilizer for both sign sectors. T296 checks the action of that common stabilizer on the two kernels.

## Exact construction and result

- Reuse the exact T279-bis integer DH blocks and rational nullspaces.
- Reuse the exact common nonidentity stabilizer element from T294.
- Reconstruct its 5x5 action in the Sylow-5 augmentation representation.
- Include the central C2 sign in the negative sector.
- Verify the signed action squares to identity and preserves the corresponding kernel.
- Compute the exact rational kernels of R-I and R+I.
- Compare each DH kernel with both involution eigenspaces by exact rank/column-space tests.

The exact output identifies the common generator as (identity in A5, nontrivial element of C2). Thus its matrices are +I5 in the positive parity sector and -I5 in the negative parity sector. The respective eigenspaces have dimensions 5 and 0, then 0 and 5. The DH kernels have dimensions 2 and 3, so neither kernel equals an eigenspace.

## Decision rule

A kernel is identified with a sign eigenspace only if the dimensions agree and the concatenated column-space rank proves equality. Mere invariance under the involution is insufficient.

## Epistemic status

- Kernel dimensions and bases: EXACT_CERTIFICATE inherited from T291.
- Common order-two stabilizer: EXACT_CERTIFICATE inherited from T294.
- Central C2 scalar action: EXACT_CERTIFICATE.
- Identification with a +/-1 eigenspace: REFUTED for both DH kernels by exact dimension and column-space comparison.
- D5-IV radial-mode identification and physical interpretation: OPEN.

No equality with D5-IV eigenvalues, no D5–Q6 intertwiner, and no derivation of alpha_em is claimed.

## Reproduction

python -m audits.t296_dh5_kernel_involution_eigenspaces
python -m unittest tests.test_t296_dh5_kernel_involution_eigenspaces -v

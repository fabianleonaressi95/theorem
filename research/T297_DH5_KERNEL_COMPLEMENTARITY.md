# T297 — Exact complementarity of the two DH5 kernels

## Question

T296 shows that the common T294 stabilizer generator is the central element (identity, nontrivial C2) in A5 x C2. Its A5 coordinate is the identity. Consequently it acts as +I5 in the positive parity sector and -I5 in the negative parity sector. Its eigenspaces are the whole five-dimensional spaces, not the 2D and 3D DH5 kernels.

T297 asks whether, after identifying the two degree-five augmentation spaces through their common A5 basis, the two DH5 kernels are complementary.

## Exact certificate

Let K+ = ker B+ and K- = ker B-. Their rational dimensions are 2 and 3. T297 concatenates their exact rational kernel bases into a 5x5 matrix C = [K+ K-] and certifies:

- rank_Q(C) = 5;
- det(C) = 250073579070217319 / 43701795238370850, hence nonzero;
- dim(K+ intersect K-) = 0;
- C^-1 is an exact rational coordinate map.

Therefore Q^5 = K+ direct_sum K- as vector spaces under the specified common-basis identification.

## Important limitation

This is not an A5-module decomposition. T293 established that neither kernel is invariant under the full A5 action. The direct sum does not create an H3-equivariant intertwiner and does not identify a D5^IV spectrum. The central C2 acts by scalars on the two parity sectors; it is not the source of a 2+3 eigenspace splitting.

## Epistemic status

- Kernel dimensions 2 and 3: EXACT_CERTIFICATE.
- Complementarity and zero intersection: EXACT_CERTIFICATE.
- A5-equivariant splitting: OPEN / not established.
- D5-IV identification and physical interpretation: OPEN.
- No relation to alpha_em is asserted.

## Reproduction

python -m audits.t297_dh5_kernel_complementarity
python -m unittest tests.test_t297_dh5_kernel_complementarity -v

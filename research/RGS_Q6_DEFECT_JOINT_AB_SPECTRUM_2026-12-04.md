# RGS-Q6 joint A/B codifferential-defect spectrum

## Question

Can the A/B cross-coupling in the six-mode codifferential defect be removed by an orthogonal change of basis that preserves the two triplet sectors?

## Metric and spectral data

Let (R_n=delta_f I_1-I_0delta_c), (Y_6=[Y_A|Y_B]), and (G=Y_6^T M_{1,c}Y_6). The joint operator is

[
H_{m joint}=G^{-1/2}(R_nY_6)^T M_{0,f}(R_nY_6)G^{-1/2}.
]

Its six eigenvalues are the squares of the six joint singular values already archived in the PR #956 report. The A and B spectra are separately whitened by their own 3x3 coarse Gram blocks; they must not be concatenated and mislabeled as the joint spectrum.

## Decoupling obstruction

In sector-whitened coordinates write the symmetric quadratic form in blocks

[
H=egin{pmatrix}A&C\C^T&Bend{pmatrix}.
]

A sector-preserving orthogonal transformation has the form (U=operatorname{diag}(O_A,O_B)), with (O_A,O_Bin O(3)). Then

[
U^T H U=
egin{pmatrix}
O_A^T A O_A & O_A^T C O_B\
O_B^T C^T O_A & O_B^T B O_B
end{pmatrix},
qquad
|O_A^T C O_B|_F=|C|_F.
]

Thus (C) can be made zero by a sector-preserving orthogonal transformation if and only if it was zero already. This is a strict algebraic obstruction, not a numerical heuristic. An unrestricted (O(6)) diagonalizes any real symmetric (H), but generally mixes A and B and therefore does not preserve the sector split.

## Archive-backed finite-level result

| n | joint rank | (|C|_F) | normalized cross block |
|---:|---:|---:|---:|
| 1 | 0 | 0 | 0 |
| 2 | 6 | 0.382984 | 0.141080 |
| 3 | 6 | 0.937298 | 0.130387 |
| 4 | 6 | 1.408975 | 0.128656 |

The coupling is nonzero at every nontrivial tested refinement. Its absolute Frobenius norm grows, while the normalization by (sqrt{operatorname{tr}Aoperatorname{tr}B}) decreases modestly. The latter is not evidence that the sectors decouple: the invariant absolute obstruction remains positive and increases.

The report also records, for each level, the six joint eigenvalues, trace, (operatorname{tr}(H_{m joint}^2)), determinant and characteristic polynomial coefficients, plus the separate A/B trace, trace-square and determinant invariants.

## What is and is not identified

The PR #956 source JSON contains the six joint singular values and the Frobenius norm of the A/B cross block, but not the full 3x3 cross-block matrix. Therefore this follow-on does not claim its three singular values, its left/right singular vectors, or individual joint eigenvector A/B mixing weights. Those require extending the archive replay to retain the full block matrices and joint eigenvectors.

## Epistemic status

**DERIVED FINITE-LEVEL ALGEBRA** from the archive-backed numerical report in PR #956. The invariance argument is exact. The numerical inputs remain restricted to the six archived triplet directions and n=1,2,3,4. No continuum limit or physical interpretation is claimed.

# RGS-Q6 full A/B codifferential-defect block and joint modes

## Objective

PR #956 established the rank, singular spectrum, anisotropy and norm of the A/B cross block of the codifferential refinement defect on the six archived triplet directions. This replay retains the full 3x3 block, its singular vectors, and the generalized joint eigenvectors.

## Definitions and metric handling

Let

\[
R_n=\delta_f I_1-I_0\delta_c,\qquad
Y_6=[Q_{\rm tangent}J_A\mid Q_{\rm tangent}J_B],
\]
\[
H_n=(R_nY_6)^TM_{0,f}(R_nY_6),\qquad
G=Y_6^TM_{1,c}Y_6.
\]

The A and B sectors are not exactly orthogonal in the FEEC metric. We therefore whiten their diagonal Gram blocks separately,
\[
W_A=G_{AA}^{-1/2},\qquad W_B=G_{BB}^{-1/2},
\]
and retain the residual metric overlap
\[
S=W_AG_{AB}W_B.
\]
In sector-whitened coordinates,
\[
G_s=\begin{pmatrix}I&S\\S^T&I\end{pmatrix},\qquad
H_s=\operatorname{diag}(W_A,W_B)^T H_n\operatorname{diag}(W_A,W_B).
\]
The six joint modes solve the generalized symmetric problem
\[
H_sz_k=\lambda_kG_sz_k,\qquad z_k^TG_sz_k=1.
\]
This avoids the incorrect assumption that separate A/B whitening makes the full metric identity.

The cross block is
\[
C_n=(H_s)_{AB}=W_A(H_n)_{AB}W_B.
\]
Its singular values and singular vectors are computed by SVD. In the report, SVD vectors are expressed in the principal-axis bases of the separate A and B diagonal blocks.

## Full cross-block result

| n | rank(C) | singular values of C, descending | Frobenius norm |
|---:|---:|---|---:|
| 1 | 0 | 0, 0, 0 | 0 |
| 2 | 3 | 0.347967, 0.150720, 0.053660 | 0.382984 |
| 3 | 3 | 0.804886, 0.433503, 0.206789 | 0.937298 |
| 4 | 3 | 1.206992, 0.654445, 0.316361 | 1.408975 |

At all nontrivial tested levels the cross block is full rank. Thus coupling is present in all three independent cross-sector singular channels, not just in one exceptional direction.

The absolute norm increases with refinement; its trace-normalized relative value decreases modestly from 0.141080 to 0.128656. The latter must not be interpreted as vanishing coupling.

## Joint eigenmodes and sector composition

The joint eigenvalues reproduce the six squared singular values of the prior #956 report. The maximum absolute discrepancy in singular values is \(4.42\times10^{-11}\); the cross-block Frobenius discrepancy is below \(3.3\times10^{-12}\).

For a normalized generalized eigenmode \(z=(z_A,z_B)\), define the three contributions
\[
w_A=\|z_A\|^2,\qquad
w_B=\|z_B\|^2,\qquad
w_{AB}=2z_A^TSz_B.
\]
They satisfy \(w_A+w_B+w_{AB}=1\). These are metric contributions, **not probabilities**; the interference term can have either sign.

| n | joint mode (ascending) | A contribution | B contribution | metric interference |
|---:|---:|---:|---:|---:|
| 2 | 1 | 0.525 | 0.466 | 0.009 |
| 2 | 2 | 0.853 | 0.148 | -0.001 |
| 2 | 3 | 0.238 | 0.763 | -0.000 |
| 2 | 4 | 0.782 | 0.229 | -0.011 |
| 2 | 5 | 0.249 | 0.757 | -0.006 |
| 2 | 6 | 0.354 | 0.639 | 0.007 |
| 3 | 1 | 0.491 | 0.497 | 0.012 |
| 3 | 2 | 0.803 | 0.208 | -0.010 |
| 3 | 3 | 0.395 | 0.601 | 0.004 |
| 3 | 4 | 0.665 | 0.341 | -0.006 |
| 3 | 5 | 0.332 | 0.677 | -0.009 |
| 3 | 6 | 0.317 | 0.677 | 0.007 |
| 4 | 1 | 0.486 | 0.501 | 0.013 |
| 4 | 2 | 0.800 | 0.211 | -0.011 |
| 4 | 3 | 0.405 | 0.590 | 0.004 |
| 4 | 4 | 0.660 | 0.346 | -0.006 |
| 4 | 5 | 0.334 | 0.675 | -0.009 |
| 4 | 6 | 0.315 | 0.679 | 0.007 |

Every identifiable joint mode has nonzero A and B contributions. Several are strongly sector-dominant, while the lowest mode at each nontrivial refinement is nearly balanced. The metric interference is small but is retained rather than dropped.

At n=1, \(R_1Y_6=0\). Its six-dimensional zero eigenspace has no identifiable eigenvectors, so no mode-mixing statement is assigned there.

## Reproducibility

Run the replay module with the two archive paths, the #956 source report, levels 1, 2, 3, 4, and an output JSON path. It writes the full replay, including the complete cross block, its SVD, joint eigenvectors in sector-whitened coordinates, and mode-by-mode A/B metric contributions.

## Epistemic status and limits

**ARCHIVE-REPLAYED, FINITE-LEVEL NUMERICAL RESULT.** The two archive SHA-256 hashes are included in the JSON report. Only the six archived triplet directions and n=1,2,3,4 are covered. No continuum convergence, asymptotic scaling law, physical interpretation, or probability interpretation is claimed. Eigenvector and principal-axis signs are arbitrary.

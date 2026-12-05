# RGS-Q6 defect cross-channel transport through refinement n=8

## Objective and fixed coordinates

Extend the A/B codifferential-defect cross-block analysis from levels n=2,3,4 to n=2,...,8 using the same two archive inputs and the same Q6 FEEC construction.

Let
\[
R_n=\delta_f I_1-I_0\delta_c,\qquad
H_n=(R_nY_6)^TM_{0,f}(R_nY_6),
\]
with \(Y_6=[Q_{\rm tangent}J_A\mid Q_{\rm tangent}J_B]\). Set
\[
W_A=G_{AA}^{-1/2},\quad W_B=G_{BB}^{-1/2},\quad
C_n=W_A(H_n)_{AB}W_B.
\]
The coarse sector whitening is fixed across all refinement levels. Thus the SVD vectors of each \(C_n\) can be compared in a common coordinate frame.

For each adjacent pair, the Hungarian assignment maximizes the mean of the absolute left and right singular-vector overlaps. This removes arbitrary SVD sign flips. The n=1 zero block is excluded because its singular directions are not identifiable.

## Cross-block singular spectrum

| n | rank | \(\sigma_1\) | \(\sigma_2\) | \(\sigma_3\) | \(\|C_n\|_F\) | relative coupling |
|---:|---:|---:|---:|---:|---:|---:|
| 2 | 3 | 0.347967 | 0.150720 | 0.053660 | 0.382984 | 0.141080 |
| 3 | 3 | 0.804886 | 0.433503 | 0.206789 | 0.937298 | 0.130387 |
| 4 | 3 | 1.206992 | 0.654445 | 0.316361 | 1.408975 | 0.128656 |
| 5 | 3 | 1.626276 | 0.898932 | 0.439854 | 1.909535 | 0.127858 |
| 6 | 3 | 2.039712 | 1.135462 | 0.558468 | 2.400330 | 0.127365 |
| 7 | 3 | 2.455009 | 1.374688 | 0.678541 | 2.894349 | 0.127059 |
| 8 | 3 | 2.869743 | 1.613116 | 0.798109 | 3.387410 | 0.126840 |

The block remains full rank at every nontrivial tested level. Its absolute norm grows, while the chosen relative coupling measure decreases slowly and remains clearly nonzero.

## Directional transport

| transition | channel | left angle | right angle | mean absolute overlap |
|---|---:|---:|---:|---:|
| 2→3 | 1 | 1.359° | 4.221° | 0.998503 |
| 2→3 | 2 | 9.651° | 12.358° | 0.981337 |
| 2→3 | 3 | 9.565° | 12.864° | 0.980499 |
| 3→4 | 1 | 0.031° | 0.299° | 0.999993 |
| 3→4 | 2 | 0.674° | 0.806° | 0.999916 |
| 3→4 | 3 | 0.674° | 0.767° | 0.999921 |
| 4→5 | 1 | 0.086° | 0.443° | 0.999984 |
| 4→5 | 2 | 0.984° | 1.213° | 0.999814 |
| 4→5 | 3 | 0.988° | 1.224° | 0.999812 |
| 5→6 | 1 | 0.028° | 0.182° | 0.999997 |
| 5→6 | 2 | 0.404° | 0.495° | 0.999969 |
| 5→6 | 3 | 0.405° | 0.491° | 0.999969 |
| 6→7 | 1 | 0.027° | 0.145° | 0.999998 |
| 6→7 | 2 | 0.315° | 0.386° | 0.999981 |
| 6→7 | 3 | 0.316° | 0.385° | 0.999981 |
| 7→8 | 1 | 0.018° | 0.097° | 0.999999 |
| 7→8 | 2 | 0.210° | 0.258° | 0.999992 |
| 7→8 | 3 | 0.211° | 0.256° | 0.999992 |

The assignment preserves the descending channel labels 1→1, 2→2, 3→3 at every adjacent transition. Comparing n=4 directly with n=8 gives left angles approximately 0.157°, 1.913°, 1.919° and right angles approximately 0.867°, 2.351°, 2.356°.

## Amplitude normalization

The three ratios \(\sigma_j(n)/n\) increase monotonically from n=2 to n=8:

| n | \(\sigma_1/n\) | \(\sigma_2/n\) | \(\sigma_3/n\) |
|---:|---:|---:|---:|
| 2 | 0.173983 | 0.075360 | 0.026830 |
| 3 | 0.268295 | 0.144501 | 0.068930 |
| 4 | 0.301748 | 0.163611 | 0.079090 |
| 5 | 0.325255 | 0.179786 | 0.087971 |
| 6 | 0.339952 | 0.189244 | 0.093078 |
| 7 | 0.350716 | 0.196384 | 0.096934 |
| 8 | 0.358718 | 0.201640 | 0.099764 |

This does not establish a finite limiting value or a power law. In particular, the normalized singular values have not plateaued by n=8.

## Reproducibility and validation

The two archive SHA-256 digests are recorded in the JSON report. The independent replay of n=2,3,4 reproduces the previous joint-block report to floating-point roundoff (maximum singular-value discrepancy below 5e-15). The n=5,6,7,8 levels use the same integer commuting prolongations, intrinsic L2 mass assembly, and six-right-hand-side sparse solve.

The replay CLI now defaults to n=1,...,8. Source-report reconciliation is explicitly restricted to levels actually present in the supplied source report; missing higher levels are no longer silently counted as reconciled.

## Epistemic status

**ARCHIVE-BACKED FINITE-LEVEL NUMERICAL RESULT.** Supported: full rank at n=2,...,8; stable channel assignment and directions in the fixed coarse sector frame; decreasing but nonzero relative coupling. Not supported: continuum convergence, asymptotic scaling, a physical interpretation, or conserved-channel status. The n=1 zero block is excluded from directional interpretation.

# RGS-Q6 cross-channel transport across FEEC refinements

## Question

Do the three singular channels of the A/B codifferential-defect cross block retain their directions as the FEEC refinement level changes, or do they rotate/reorder?

## Fixed-coordinate comparison

For each level, let
\[
C_n=W_A(H_n)_{AB}W_B\in\mathbb R^{3\times3},
\]
where \(W_A=G_{AA}^{-1/2}\) and \(W_B=G_{BB}^{-1/2}\) are defined from the fixed coarse Gram. Thus every \(C_n\) is represented in the same sector-whitened A/B coordinates.

Compute
\[
C_n=U_n\,\mathrm{diag}(\sigma_{n,1},\sigma_{n,2},\sigma_{n,3})\,V_n^T,
\qquad \sigma_{n,1}\geq\sigma_{n,2}\geq\sigma_{n,3}\geq0.
\]
For two levels, match channels by the Hungarian assignment maximizing
\[
\frac12\left(|u_{n,i}^Tu_{m,j}|+|v_{n,i}^Tv_{m,j}|\right).
\]
Absolute overlaps quotient the arbitrary signs of singular vectors. Singular-value gaps are checked before assigning individual channel identities; rank-deficient or degenerate endpoints are excluded.

## Singular values

| n | \(\sigma_1\) | \(\sigma_2\) | \(\sigma_3\) | minimum relative adjacent gap |
|---:|---:|---:|---:|---:|
| 2 | 0.347967 | 0.150720 | 0.053660 | 0.278936 |
| 3 | 0.804886 | 0.433503 | 0.206789 | 0.281673 |
| 4 | 1.206992 | 0.654445 | 0.316361 | 0.280104 |

All three singular values are separated sufficiently at n=2,3,4 for individual-channel tracking at the declared tolerance. The n=1 cross block is zero; its singular vectors are arbitrary and the 1→2 transition is intentionally excluded.

## Channel direction transport

| transition | channel | assignment | left overlap | right overlap | left angle | right angle | singular-value factor |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2→3 | 1 | 1→1 | 0.999719 | 0.997288 | 1.359° | 4.221° | 2.313 |
| 2→3 | 2 | 2→2 | 0.985847 | 0.976828 | 9.651° | 12.358° | 2.876 |
| 2→3 | 3 | 3→3 | 0.986098 | 0.974899 | 9.565° | 12.864° | 3.854 |
| 3→4 | 1 | 1→1 | 1.000000 | 0.999986 | 0.031° | 0.299° | 1.500 |
| 3→4 | 2 | 2→2 | 0.999931 | 0.999901 | 0.674° | 0.806° | 1.510 |
| 3→4 | 3 | 3→3 | 0.999931 | 0.999910 | 0.674° | 0.767° | 1.530 |

The channel ordering is preserved in both transitions. The weakest mean left/right overlap is 0.980498 for 2→3 and 0.999916 for 3→4. Thus the directions are already similar at 2→3 and become exceptionally stable over the last tested interval.

The singular-value scale factors are nonuniform from 2→3 (2.31, 2.88, 3.85) and much closer from 3→4 (1.50, 1.51, 1.53). This is a finite-level observation, not evidence for a scaling exponent.

## Interpretation and limits

**Numerically supported:** the three cross-block singular channels remain associated in descending order and their left/right directions are stable across the tested refinements, particularly from n=3 to n=4.

**Not established:** continuum convergence, asymptotic scaling, a physical interpretation of the channels, or a conserved-mode interpretation. Only the six archived triplet directions and n=2,3,4 are covered. The underlying result remains conditional on the supplied archives and their provenance is not independently certified.

## Reproduction

Run `scripts/audit_rgs_q6_defect_joint_ab_replay.py` with the two source archives and the #956 source report. The updated JSON replay now includes the fixed-coordinate left/right singular vectors and the channel-transport table. Unit tests cover matching, sign invariance, and exclusion of rank-deficient endpoints.

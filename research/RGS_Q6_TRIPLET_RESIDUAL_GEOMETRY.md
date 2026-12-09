# RGS Q6 triplet residual: geometric source and intersection audit

**Status:** finite-level numerical replay at (n=2,3,4); no continuum-convergence claim.

We decompose the fine-scale residual
[
R_\perp=(I-P_{I_0})\,\delta_f I_1Y,
]
where (P_{I_0}) is the (M_0)-orthogonal projection onto the coarse prolongation image. The six columns are the archived (Y_A=Q_{\rm tangent}J_A) and (Y_B=Q_{\rm tangent}J_B).

## Source-edge strata

Each local face contribution to (d_0^TM_1I_1Y) is split by its source fine edge:
- **coarse 1-skeleton:** no transverse coordinate lies strictly inside ((0,n));
- **face interior:** exactly one transverse coordinate lies strictly inside ((0,n)).

The table reports the two self-energies and twice their cross inner product in the (M_0) metric.

| n | coarse 1-skeleton | face-interior edges | twice cross term | total \(\|R_\perp\|_{M_0}^2\) |
|---:|---:|---:|---:|---:|
| 2 | 28.5188 | 15.5217 | -35.0189 | 9.0215 |
| 3 | 39.2528 | 26.6103 | -42.0097 | 23.8534 |
| 4 | 43.3301 | 37.6773 | -44.6710 | 36.3364 |

The two source classes are strongly coupled and partially cancel. Their canonical correlations are six nonzero values at each level: the maximum decreases from 0.8455 to 0.6681 to 0.5702, while the minimum decreases from 0.8187 to 0.6290 to 0.5331. This is a finite-level trend, not a continuum statement.

## Intersections of the 240 parent faces

For every unordered pair of original Q6 square faces, we classify the intersection by shared coarse vertices: shared edge (2), shared vertex (1), or disjoint (0). The signed trace sums of the cross-Gram contributions are:

| n | shared edge (1,920 pairs) | shared vertex (2,880 pairs) | disjoint (23,880 pairs) |
|---:|---:|---:|---:|
| 2 | -1.99567 | -0.07930 | +0.26693 |
| 3 | -1.92268 | -0.06990 | +0.20106 |
| 4 | -2.38226 | -0.07319 | +0.22549 |

The dominant signed cancellation is associated with parent faces sharing an edge. Vertex-sharing terms are much smaller. Disjoint pairs have a small positive aggregate, although their absolute pairwise contributions are not zero; the global mass inverse and projection therefore induce nonlocal Gram interactions.

The face-group self-energy sums are 12.6376, 27.4364 and 40.7964, with total cross-face trace sums -3.6161, -3.5830 and -4.4599. Each decomposition reconstructs the complete residual to approximately (10^{-14}).

## Interpretation and limits

The evidence supports a geometric picture in which the fine-scale defect is assembled from edge-source contributions on the coarse 1-skeleton and in face interiors. These contributions interfere destructively; the largest local-intersection class in the parent-face Gram audit is shared-edge adjacency. The nonzero disjoint-pair terms show that the result cannot be reduced to nearest-neighbor face interactions alone.

This is an exact algebraic source split followed by (M_0)-orthogonal projection, numerically replayed on the archived six-dimensional RGS triplet space. It does not establish a continuum limit, does not invalidate the original triplet anisotropy or energy coupling, and does not test the separate (12+24) cellwise IVM ansatz. See the JSON report for archive hashes and full numerical values.

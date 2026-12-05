# A/B resolution of the RGS Q6 triplet residual

This is a finite-level follow-up to the source-edge and parent-face decomposition in PR #959.

For each archived triplet, the squared residual norm is split independently:
`||R_A||^2 = tr(G_cc^{AA}) + tr(G_ff^{AA}) + 2 tr(G_cf^{AA})`,
and analogously for `B`. The off-diagonal `AB` and `BA` blocks are retained through Frobenius norms. They measure cross-subspace Gram coupling, but do not enter the trace norm of the concatenated six-column matrix.

## Numerical result

| n | A residual norm² | B residual norm² | Total |
|---:|---:|---:|---:|
| 2 | 4.244673 | 4.776829 | 9.021502 |
| 3 | 11.294205 | 12.559182 | 23.853387 |
| 4 | 17.216313 | 19.120128 | 36.336441 |

Both triplets exhibit substantial negative coarse-skeleton/face-interior interference at every tested level:

| n | A twice-cross term | B twice-cross term |
|---:|---:|---:|
| 2 | -16.492831 | -18.526093 |
| 3 | -19.829437 | -22.180258 |
| 4 | -21.087607 | -23.583361 |

Therefore the cancellation already occurs **within A and within B**; it is not produced by mixing A with B. However, the mixed Gram blocks are nonzero. For example, the coarse-skeleton AA-to-BB block Frobenius norms are 2.0491, 2.7438, and 3.0071 for n=2,3,4, so the two archived triplet subspaces are not Gram-orthogonal under these decompositions.

Within each triplet, shared-edge parent-face pairs provide the dominant negative aggregate interaction. Shared-vertex and disjoint-pair signed traces remain much smaller. The detailed values and archive hashes are recorded in the accompanying JSON report.

## Reproducibility

Run:

```bash
python scripts/audit_rgs_q6_triplet_ab_interference.py \
  --rgs-bundle /path/to/188D_FINAL_BUNDLE.zip \
  --a13-bundle /path/to/A13_RGS_PSU_QLG_KAGGLE_BUNDLE.zip
```

The numerical replay uses the same hash-identified Library bundles as PR #959. This is a finite-level result for n=2,3,4, not a continuum-convergence claim. It does not test the separate 12+24 cellwise IVM ansatz.

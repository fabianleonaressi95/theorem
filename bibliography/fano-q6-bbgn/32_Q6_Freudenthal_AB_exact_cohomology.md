# Q6 A/B subspace sheaves — exact cohomology on the Freudenthal 3-skeleton

**Status: EXACT_CERTIFICATE** for the specified rational subspace sheaves and Freudenthal triangulation. **OPEN** for canonical BBGN/Fano interpretation and spectral/neural consequences.

## Carrier and construction

Each of the 160 coordinate 3-cubes is triangulated into six Freudenthal tetrahedra, compatibly on shared square faces. The simplicial counts are 64 vertices, 592 edges, 1,440 triangles and 960 tetrahedra.

For a simplex sigma, let I(sigma) be the coordinate directions varying among its vertices. In V = Q e0 direct-sum Q^3, set
W_sigma = span_Q(e0, v_i : i in I(sigma)).
For each face sigma <= tau, the restriction is the literal inclusion W_sigma -> W_tau. Local bases are chosen deterministically by scanning e0,v0,...,v5 and retaining the first independent columns. Coboundaries use lexicographic vertex orientation and alternating simplicial signs.

## Direction configurations and corrected dependencies

Both use v0=(1,0,0), v1=(0,1,0), v2=(0,0,1), v3=(1,1,0), v4=(0,1,1).

- A: v5=(1,2,1); dependent triples: 013, 124, 345.
- B: v5=(1,1,1); dependent triples: 013, 045, 124, 235.

This corrects the earlier erroneous lists: A has 345 (not 235); B has both 045 and 235.

## Exact cochain dimensions and ranks

| Quantity | A | B |
|---|---:|---:|
| dim C0 | 64 | 64 |
| dim C1 | 1,720 | 1,712 |
| dim C2 | 5,136 | 5,088 |
| dim C3 | 3,696 | 3,648 |
| rank_Q(delta0) | 63 | 63 |
| rank_Q(delta1) | 1,651 | 1,643 |
| rank_Q(delta2) | 3,482 | 3,441 |

The generated sparse integer matrices satisfy exactly delta1 delta0 = 0 and delta2 delta1 = 0. Ranks are computed over Q with exact domain arithmetic and independently agree over F_101, F_103 and F_107.

## Sheaf cohomology

| Betti number | A | B |
|---|---:|---:|
| b0 | 1 | 1 |
| b1 | 6 | 6 |
| b2 | 3 | 4 |
| b3 | 214 | 207 |

Thus the two complexes are not cohomologically equivalent. Their Euler characteristics are -216 (A) and -208 (B), agreeing with both alternating cochain dimensions and alternating Betti numbers.

## Interpretation and limits

**Established:** this embedding-sensitive rational subspace-sheaf construction on the Freudenthal 3-skeleton distinguishes A and B through sheaf cohomology.

**Not established:** canonical BBGN/Fano interpretation, invariance under a larger geometric symmetry group, a sheaf-Laplacian spectral distinction, or neural-network advantage. The coefficient field is Q; these configurations are not representations of the Fano matroid over Q.

## Reproduction

```bash
python -m pip install sympy
python scripts/audits/q6_freudenthal_ab_exact_audit.py
```

The script writes `audits/Q6_FREUDENTHAL_AB_EXACT.json`, verifies both cochain identities, computes exact rational ranks, checks three finite fields and asserts the reported dimensions and Betti numbers.

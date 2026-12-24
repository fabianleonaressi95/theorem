# T368 — Explicit Singer matrices and cycle bases for the incidence-graph H1 map

T368 replaces the character-level description of T367 with explicit coordinates.

## Algorithm

For each incidence graph, a deterministic spanning tree is selected in the declared vertex/edge order. Each non-tree edge defines one fundamental integral cycle. Since both graphs are connected with cycle rank 8, this produces integral bases of H1 with eight vectors.

The Singer generator r:i↦i+1 acts by permuting graph vertices and oriented incidence edges. Its matrices A_source and A_target in the fundamental-cycle bases are computed by applying the permutation to each cycle and reading its coefficients on the non-tree edges (the fundamental-cycle coordinate rule).

The T366 graph chain map induces an 8×8 integer matrix M. The audit checks:

- A_source^7=A_target^7=I;
- A_target M = M A_source;
- rank_Q(M)=1;
- an explicit seven-vector integral basis for ker(M), with M K=0 and rank(K)=7.

## Interpretation

This exposes the precise cycle coordinates retained by the map, the seven independent combinations killed, and the Singer action in both coordinate systems. The image generator is supplied in target fundamental-cycle coordinates. The seven kernel vectors form a saturated sublattice of the source integral cycle lattice. Saturation is certified by the gcd of all maximal 7×7 minors of the 8×7 basis matrix: the gcd is 1. Thus the listed vectors are a genuine Z-basis of ker(M: Z^8→Z^8), not merely a finite-index sublattice. The induced rank-one matrix has entry gcd 1, so its Smith normal form has its sole nonzero invariant factor equal to 1.

This remains the H1 of the two incidence graphs, not the H1 of the original bipyramid surface and not a chain map of the original 2-dimensional complexes. No Q6 lift is claimed.

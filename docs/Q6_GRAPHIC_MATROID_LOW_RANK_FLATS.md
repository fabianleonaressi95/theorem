# Q6 graphic matroid — exact low-rank flats

## Scope

This computation enumerates every flat of the graphic matroid M(Q6^(1)) of ranks 0, 1, 2, and 3. It does not enumerate higher-rank flats and therefore does not yet give a basis of the full matroidal Chow ring.

For a graph, a flat is determined by the partition of the vertex set into connected components of the spanning subgraph: within each block, the flat contains every graph edge whose endpoints lie in that block. Its matroid rank is the sum over blocks B of |B|-1.

The six-cube is triangle-free. Connected blocks of sizes 2, 3, and 4 therefore give the following exact decomposition.

## Counts

| Matroid rank | Component-block types | Number of flats |
|---:|---|---:|
| 0 | all singleton blocks | 1 |
| 1 | [2] | 192 |
| 2 | [3], [2,2] | 960 + 17,376 = 18,336 |
| 3 | [4], [3,3], [3,2], [2,2,2] | 5,360 + 406,080 + 168,960 + 986,240 = 1,566,640 |

The rank-3 counts are split further by the number m of edges in the flat:
- m=3: 1,160,320 flats;
- m=4: 406,320 flats.

The m=4 class consists of the 240 square 4-cycles (one connected block of size 4) and the 406,080 pairs of disjoint connected triples.

## Möbius values through rank 3

For rank-1 flats the Möbius value is -1, so the rank-1 Möbius sum is -192. For rank-2 flats it is +1, since each such flat contains exactly two rank-1 flats; the rank-2 Möbius sum is therefore +18,336. For a rank-3 flat F with m edges, every pair of its edges determines a distinct rank-2 flat below F because Q6 has no triangles. Thus

mu( F ) = -[1 - m + binom(m,2)] = -1 + m - binom(m,2).

Consequently mu(F)=-1 for m=3 and mu(F)=-3 for m=4, and the rank-3 Möbius sum is

sum_{rk(F)=3} mu(F)
= -1,160,320 - 3(406,320)
= -2,379,280.

These are exact integer counts and Möbius sums, not floating-point estimates.

## Relation to the Chow ring and Lefschetz maps

The Chow ring has one degree-one generator x_F for every nonempty proper flat. The calculation above establishes the first three rank strata of its indexing poset, but the degree-one generator set also includes every flat of ranks 4 through 62. Hence these partial strata are not a complete presentation and do not determine the full multiplication matrices.

The AHK theorem already gives Hard Lefschetz abstractly for the strictly submodular class. Explicit Q6-specific matrices still require the complete flat poset (or a mathematically justified compressed presentation), followed by exact quotient-basis construction.

## Reproducibility

Run:

`python scripts/q6_graphic_matroid_low_rank_flats.py`

The script writes `q6_graphic_matroid_low_rank_flats.json` and asserts every displayed count.

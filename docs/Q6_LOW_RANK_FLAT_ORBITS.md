# Complete symmetry orbits of low-rank Q6 graphic-matroid flats

## Flat encoding

For a graph (G=(V,E)), a flat of its graphic matroid is determined by the
partition of (V) into connected components of the spanning subgraph.
The flat consists of all graph edges internal to the partition blocks.
Singleton blocks are omitted from the encoding.

For (Q_6), the rank of a flat encoded by its non-singleton blocks is
[
r(F)=\sum_{B}(|B|-1).
]
Consequently rank-one flats have type ([2]), and rank-two flats have
exactly the two types ([3]) and ([2,2]), with each displayed block
connected in the cube graph.

## Exact orbit algorithm

The script generates every rank-two flat and performs breadth-first search
under six coordinate flips and five adjacent coordinate transpositions.
These generators generate (C_2^6\rtimes S_6), of order (46,080).
Every discovered image is checked to belong to the independently generated
flat universe. Orbits are disjoint by construction; their sizes must sum to
the independently known total 18,336. Stabilizer orders are computed by
orbit-stabilizer.

This is a complete orbit decomposition in ranks one and two, not a random
sample and not an inference from the transitivity of vertices or edges.

## Scope

The certificate provides orbit representatives, orbit sizes and stabilizer
orders for all rank-one and rank-two flats. Rank-three orbits are now certified separately in `docs/Q6_RANK3_FLAT_ORBITS.md`.
Rank-four and higher flat orbits, the full permutation representation on all
flats, the Chow quotient in degree one, higher Chow degrees, and Lefschetz
multiplication blocks remain open. Orbit data alone are not a Lefschetz certificate.

Run:
```bash
python scripts/q6_low_rank_flat_orbits.py
```

## Computed rank-two orbit data

The complete BFS gives ten orbits: one orbit of connected 3-vertex blocks
(size 960), and nine orbits of two disjoint edges. In the vertex encoding
(v\in\{0,\ldots,63\}), representatives and orbit sizes are:

| Representative blocks | Orbit size | Stabilizer |
|---|---:|---:|
| ({(0,1),(62,63)}) | 96 | 480 |
| ({(0,1),(2,3)}) | 480 | 96 |
| ({(0,1),(30,31)}) | 480 | 96 |
| ({(0,1),(6,7)}) | 960 | 48 |
| ({(0,1),(14,15)}) | 960 | 48 |
| ({(0,1),(30,62)}) | 960 | 48 |
| ({(0,1,2)}) | 960 | 48 |
| ({(0,1),(2,6)}) | 3,840 | 12 |
| ({(0,1),(14,30)}) | 3,840 | 12 |
| ({(0,1),(6,14)}) | 5,760 | 8 |

The orbit-size sum is
[
96+480+480+960+960+960+960+3840+3840+5760=18,336.
]
Every stabilizer order is (46,080/|G\cdot F|), and the sum check
recovers the independently enumerated rank-two flat count. The single
3-vertex-block orbit has size 960, as expected from vertex-transitivity and
the connected-triple count.

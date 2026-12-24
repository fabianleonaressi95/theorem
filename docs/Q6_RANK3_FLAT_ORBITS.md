# Complete Aut(Q6)-orbits of rank-three graphic-matroid flats

## Definition and rank types

A graphic-matroid flat is the edge set induced by the connected components
of a spanning subgraph. Encode it by its non-singleton component vertex sets.
For Q6 its rank is
[
r(F)=\sum_B(|B|-1).
]
The rank-three types are exactly
[
[4],\quad [3,3],\quad [3,2],\quad [2,2,2].
]
The independently enumerated type counts are respectively
[
5,360,\quad 406,080,\quad 168,960,\quad 986,240,
]
for a total of
[
|\mathcal F_3|=1,566,640.
]

## Exact group-orbit computation

The script packs up to three 64-bit component masks into an integer. It
generates the entire rank-three flat universe by the four partition types,
then computes complete orbits by breadth-first search under six coordinate
flips and five adjacent coordinate swaps. These generate
[
G=C_2^6\rtimes S_6,\qquad |G|=46,080.
]
Every image is checked to remain in the independently generated flat
universe. Orbits are removed from the unseen set exactly once, and their
sizes must sum to 1,566,640. Stabilizers are computed by orbit-stabilizer.

## Reproduction

```bash
python scripts/q6_rank3_flat_orbits.py
```

The JSON certificate contains every representative, orbit size and
stabilizer order. This is a combinatorial orbit certificate only. It does
not yet construct the complete permutation modules, Chow quotient,
multiplication maps, or Hodge--Riemann signature matrices.

## Relation to the Lefschetz problem

For the graphic matroid (M(Q_6^{(1)})), the rank is 63 and the Chow ring
has socle degree 62. The AHK theorem guarantees Hard Lefschetz for a
strictly submodular class. The explicit Q6-specific task remains to construct
the quotient spaces and multiplication matrices. Rank-three orbit data
provides one more exact input to that construction, not the Lefschetz
verification itself.

## Exact computed result

The complete BFS was executed on the full 1,566,640-element universe. It
produced **135 disjoint orbits**, whose sizes sum exactly to 1,566,640.
The number of orbits by component-block type is:

| Type | Flats | Orbits |
|---|---:|---:|
| ([4]) | 5,360 | 3 |
| ([3,3]) | 406,080 | 46 |
| ([3,2]) | 168,960 | 18 |
| ([2,2,2]) | 986,240 | 68 |
| **Total** | **1,566,640** | **135** |

The orbit-size histogram is:

| Orbit size | Number of orbits |
|---:|---:|
| 240 | 1 |
| 480 | 2 |
| 960 | 3 |
| 1,280 | 2 |
| 1,920 | 10 |
| 2,880 | 7 |
| 3,840 | 16 |
| 5,760 | 10 |
| 7,680 | 16 |
| 11,520 | 29 |
| 23,040 | 37 |
| 46,080 | 2 |

The histogram is an independent consistency check:
[
\sum_s s\,m_s=1,566,640.
]
Every orbit size divides 46,080. In particular, the three orbits of type
([4]) show that connected four-vertex subsets are not all equivalent
under cube automorphisms; the induced connected subgraphs have distinct
geometric configurations.

The exact run also checked that every generator image remains in the
rank-three flat universe and that the orbit-size sum equals the independently
enumerated flat count. The script uses four 16-bit lookup tables per
generator to accelerate the bit-permutation action without changing its
exactness. The CI job now runs this script and uploads
`q6_rank3_flat_orbits.json`; a GitHub Actions run must still be observed
before marking the repository workflow as CI-verified.

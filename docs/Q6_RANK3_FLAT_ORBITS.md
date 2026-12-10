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

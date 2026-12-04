# 64-TG: exact eight-star decomposition of the FCC coordinate model

**Status:** exact integer-coordinate and incidence audit of the committed FCC/D3 candidate; historical 40+24 correspondence remains open.

## 1. Exact base geometry

The candidate coordinate model uses

$$
x(n)=\frac{a}{2\sqrt2}n,\qquad
n\in\mathbb Z^3,\quad -2\le n_i\le2,\quad n_1+n_2+n_3\equiv0\pmod2.
$$

The exact integer audit gives 63 vertices, 240 nearest-neighbour edges, and 64 regular tetrahedra. Every tetrahedron has all six squared edge lengths equal to 2 in integer-lattice coordinates, hence physical edge length $a/2$.

## 2. Fourteen octahedral cavities split naturally into 8+6

The 14 octahedra have centres in two exact classes:

- 8 corner centres $(\pm1,\pm1,\pm1)$;
- 6 axial centres $(\pm1,0,0),(0,\pm1,0),(0,0,\pm1)$.

For an octahedron centred at $c$, its vertices are $c\pm e_1,c\pm e_2,c\pm e_3$, and its eight triangular faces are indexed by the eight sign triples $(s_1,s_2,s_3)\in\{\pm1\}^3$.

## 3. Exact eight-star partition

For each of the eight corner-centred octahedra, every one of its eight triangular faces is contained in exactly one of the 64 regular tetrahedra. The eight tetrahedra surrounding that octahedron form its star block.

The eight corner-star blocks are pairwise disjoint as tetrahedron-index sets and cover all 64 tetrahedra exactly once:

$$
64=8\times8.
$$

Each star block contains exactly seven tetrahedra in the cuboctahedral interior and one of the eight listed outside tetrahedra. Thus the independent 56+8 partition is refined star-by-star as

$$
56=8\times7,\qquad 8=8\times1.
$$

This is an exact incidence result for the committed FCC coordinate model. It gives a concrete geometric realization of the eight units of eight tetrahedra described in the eight-star source account, subject to the source-level geometric conventions being the same.

## 4. Six additional axial octahedra

The six axial-centred octahedra are not six further disjoint star blocks. Each has eight incident tetrahedra, but these incidences overlap across the eight corner stars. Across the 64 tetrahedra, the number of axial cavities incident to a tetrahedron has exact distribution:

| Axial-cavity multiplicity | Tetrahedra |
|---:|---:|
| 0 | 32 |
| 1 | 24 |
| 2 | 0 |
| 3 | 8 |

This gives a precise combinatorial distinction between the eight corner stars and the six additional central cavities.

## 5. What is not yet resolved: the 40+24 account

The coordinate model has an exact 56+8 inside/outside split, and the eight corner stars each contain 7+1 tetrahedra. These facts do **not** derive the separate source-textual 40+24 construction (two IVMs giving 40 tetrahedra plus 24 additional tetrahedra). No 40-cell subcomplex and complementary 24-cell subcomplex are selected here, because choosing an arbitrary five-star/three-star split would be mathematically unmotivated and would not establish historical correspondence.

The next source-level task is to extract the actual IVM layering and tetrahedron incidences from the cited construction description, then test whether the 40+24 partition is compatible with this exact FCC model.

## 6. Reproduction

~~~bash
python scripts/audit_64tg_eight_star_decomposition.py
python -m unittest discover -s tests -p "test_64tg_eight_star_decomposition.py" -v
~~~

## 7. Epistemic status

- **Exact:** 63 vertices, 240 edges, 64 regular tetrahedra of physical edge $a/2$, 14 octahedra, eight corner-star blocks of eight tetrahedra, exact partition of all 64 tetrahedra, and the 8+6 octahedral centre split.
- **Not reconstructed:** source-specific 40+24 tetrahedron partition.
- **Not established:** historical identity of this FCC model with every formulation or diagram of the Haramein 64-TG.
- **Not claimed:** a physical interpretation, a Q6 graph isomorphism, or a validated continuum field model.

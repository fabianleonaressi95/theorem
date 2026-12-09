# Q6 cubical incidence data

This directory describes generated data for the **2-skeleton** of the
standard 6-dimensional cube. It is not the full 6-dimensional cubical complex.

## Cell indexing

Vertices are the 6-bit strings in lexicographic order, with 0 before 1.
Their indices are zero-based.

Edges are ordered first by coordinate direction 0,1,...,5, then by the
lexicographic order of base vertices whose bit in that direction is zero.
Each edge is oriented from bit 0 to bit 1.

Square faces are ordered first by coordinate pair (i,j), with i<j, then by
the lexicographic order of base vertices whose bits in both directions are
zero. The orientation is the ordered product orientation e_i wedge e_j.

## Incidence matrices

- D0.csv has 192 rows and 64 columns. A row is an oriented edge and a
  column is a vertex. The edge boundary convention is -1 at the tail and
  +1 at the head.
- D1.csv has 240 rows and 192 columns. A row is an oriented square and a
  column is an oriented edge.

For a face based at v, with free directions i<j, its boundary is

    + e_i at x_j=0 + e_j at x_i=1
    - e_i at x_j=1 - e_j at x_i=0.

Therefore the exact cochain identity is D1 @ D0 = 0.

The two matrix CSV files have no header row or index column: every field is
an integer in {-1,0,1}. Metadata CSV files have headers:

- vertices.csv: index,bits
- edges.csv: index,tail_vertex,head_vertex,direction
- faces.csv: face index, base vertex, ordered coordinate directions, and
  the four boundary-edge indices with their signed coefficients.

All indices are zero-based. Coordinate directions are numbered 0 through 5,
corresponding to the left-to-right bit positions in vertex labels.

## Exact validation

The generator computes ranks over the rational numbers using Python's
fractions.Fraction. It does not use floating-point SVD or a numerical rank
tolerance. The incidence product is evaluated using integer arithmetic.

Expected results for the 2-skeleton:

- cells: (64,192,240);
- rank_Q(D0)=63;
- rank_Q(D1)=129;
- D1 @ D0 = 0;
- Betti numbers (b0,b1,b2)=(1,0,111);
- Euler characteristic 64-192+240=112.

For comparison, the full 6-cube has cell counts by dimension
(64,192,240,160,60,12,1) and Euler characteristic 1. Those are not the
cell counts or Euler characteristic of its 2-skeleton.

## Regeneration

From the repository root, run:

    python scripts/generate_matrices.py
    python -m unittest discover -s tests -v

The generator writes D0.csv, D1.csv, vertices.csv, edges.csv, faces.csv,
and manifest.json into this directory. The manifest contains exact
validation results and SHA-256 hashes of the five CSV files.

The CSV files are generated artifacts. Edit the generator and tests rather
than manually editing generated matrices.

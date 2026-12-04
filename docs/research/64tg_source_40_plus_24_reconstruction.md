# 64-TG source 40+24 reconstruction

This audit takes the source description in Jerry Gin, *Fundamental Pattern and
Consciousness* (2016), pp. 108–109, as a set of geometric constraints:
two 20-tetrahedron IVMs form a 40-cell star-tetrahedron structure, followed
by three additional tetrahedra at each of its eight vertices (24 total).
Gin describes the final 64-cell object also as eight star tetrahedra.

The exact FCC/D3 coordinate model already audited in PR #884 supplies a
non-arbitrary incidence rule for the 24 cells:

- Consider the six axial octahedral cavities.
- Give each tetrahedron the number of distinct axial cavities whose
  triangular faces it contains.
- The exact histogram is 32 cells of incidence 0, 24 of incidence 1,
  and 8 of incidence 3.
- In every one of the eight corner-star blocks, the histogram is
  4 / 3 / 1. Thus exactly three cells per corner star have axial incidence
  one; these give the 24-cell subset. The complement is 40 cells.

This establishes the **24 = 8 × 3 incidence correspondence** and an exact,
disjoint 40+24 partition of the FCC candidate.

A second exact count is suggestive: using the signed determinant of each
tetrahedron under canonical lexicographic vertex ordering, the 40-cell
complement splits into **20 positive + 20 negative** cells (the 24-cell
subset splits 12+12). This is a candidate correspondence to the two
oppositely oriented 20-cell IVMs in Gin's description.

The orientation count alone does **not** prove that these two sets have the
geometric IVM structure or the source's 10+6+3+1 layering. Those remain
explicit open reconstruction problems. No historical identity
with every source diagram is claimed.

Reproduce:

```bash
python scripts/audit_64tg_40_plus_24_correspondence.py
python -m unittest discover -s tests -p "test_64tg_40_plus_24_correspondence.py" -v
```

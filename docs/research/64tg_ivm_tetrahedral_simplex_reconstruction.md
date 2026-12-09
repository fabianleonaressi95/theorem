# 64-TG: exact tetrahedral-simplex partition in barycentre coordinates

## Result

The merged FCC/D3 coordinate model contains an exact barycentre-coordinate
bijection between its 64 regular tetrahedra and
\[
\{0,1,2,3\}^3.
\]
For a tetrahedron with integer vertices \(p_0,p_1,p_2,p_3\), define
\[
q_k=\frac{(p_0)_k+(p_1)_k+(p_2)_k+(p_3)_k+6}{4},
\qquad k=0,1,2.
\]
In this model each \(q_k\) is an integer in \(\{0,1,2,3\}\), and
all 64 triples occur exactly once.

This gives an exact partition of the 64 cells:

- IVM candidate A: \(q_0+q_1+q_2\leq 3\), exactly 20 tetrahedra;
- IVM candidate B: \(q_0+q_1+q_2\geq 6\), exactly 20 tetrahedra;
- complementary middle band: \(q_0+q_1+q_2\in\{4,5\}\), exactly 24 tetrahedra.

The two 20-cell sets are opposite tetrahedral simplexes in the barycentre
grid. Each is connected by shared vertices and shared edges. Exact central
inversion of the original integer coordinates, \(p\mapsto-p\), maps A
bijectively to B.

## The 10+6+3+1 layers

For candidate A, the four shells, ordered outer-to-inner, are the levels
\(q_0+q_1+q_2=3,2,1,0\), with counts 10, 6, 3, 1.

For candidate B use the opposite coordinate \(q'_k=3-q_k\). Its shell
levels \(q'_0+q'_1+q'_2=3,2,1,0\) have the same counts 10, 6, 3, 1.

Thus the 20+20 barycentre-simplex partition and the 10+6+3+1 layering
are exact in the specified FCC/D3 model.

## Important mismatch with the earlier 40+24 incidence reconstruction

The complementary 24-cell middle band is **not** the same subset as the
24 tetrahedra of axial-octahedron incidence one reported in the earlier
40+24 audit. Their intersection contains only 6 tetrahedra; their symmetric
difference contains 36.

Consequently, this result does **not** yet prove that these two simplexes
are the two IVMs in the historical construction followed by the specific
24-cell addition described as three tetrahedra at each of eight vertices.
The barycentre-simplex split is an exact geometric candidate, but its
24-cell complement has not been reconciled with the source's addition rule
or with the incidence-one subset. That discrepancy is now an explicit
regression assertion, not hidden by the matching cardinality 24.

## Why the determinant split was rejected

The canonical signed determinant also produces a 20/20 count, but its
classes have shared-vertex component sizes 16+1+1+1+1 and no internal
shared-edge or shared-face contacts. It is not the simplex partition.

## Reproduction

    python scripts/audit_64tg_ivm_tetrahedral_layers.py
    python -m unittest discover -s tests -p "test_64tg_ivm_tetrahedral_layers.py" -v
    python scripts/audit_64tg_ivm_geometric_connectivity.py
    python -m unittest discover -s tests -p "test_64tg_ivm_geometric_connectivity.py" -v

## Epistemic status

- 64 tetrahedra to \(\{0,1,2,3\}^3\) barycentre grid: EXACT_BIJECTION
- two opposite 20-cell tetrahedral simplexes: EXACT_IN_THE_FCC_D3_MODEL
- 10+6+3+1 shell structure: EXACT_FROM_SIMPLEX_COORDINATE_SHELLS
- central-inversion pairing: EXACT
- simplex middle 24 equals axial-incidence-one 24: FALSE (intersection 6/24)
- historical identity with the original 40+24 diagram: OPEN

The exact coordinate construction is a strong structural candidate. The
historical source identification requires an additional exact registration
of the 24-cell addition rule, not just matching the 20+20 and 10+6+3+1 counts.

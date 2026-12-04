# 64-TG: exact reconstruction of the two 20-cell IVM simplexes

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

This gives a geometric partition that the determinant-sign split did
not provide:

- IVM A: \(q_0+q_1+q_2\leq 3\), exactly 20 tetrahedra;
- IVM B: \(q_0+q_1+q_2\geq 6\), exactly 20 tetrahedra;
- middle band: \(q_0+q_1+q_2\in\{4,5\}\), exactly 24 tetrahedra.

The middle band is exactly the 24-cell set with axial-octahedron incidence
one, independently established in the 40+24 reconstruction. Thus this
simplex partition recovers the same 40+24 split rather than merely matching
the cardinalities.

## The 10+6+3+1 layers

For IVM A, the four shells, ordered outer-to-inner, are the levels
\(q_0+q_1+q_2=3,2,1,0\), with counts:

| Shell | Count |
|---|---:|
| outer | 10 |
| next | 6 |
| next | 3 |
| central | 1 |

For IVM B use the opposite coordinate \(q'_k=3-q_k\). Its shell levels
\(q'_0+q'_1+q'_2=3,2,1,0\) have the same counts 10, 6, 3, 1.

This is an exact tetrahedral-number decomposition
\(10+6+3+1=20\), not a fit to a numerical histogram. Both complete
20-cell clusters are connected by shared vertices and by shared edges.
They are paired by exact central inversion of the original integer
coordinates: \(p\mapsto-p\), which maps IVM A bijectively to IVM B.

## Why the determinant split was rejected

The canonical signed determinant also produces a 20/20 count, but its
classes have shared-vertex component sizes \(16+1+1+1+1\) and no internal
shared-edge or shared-face contacts. It is not the IVM decomposition.
The barycentre simplex coordinates supply the correct geometric
partition; orientation sign is only a separate alternating label.

## Reproduction

    python scripts/audit_64tg_ivm_tetrahedral_layers.py
    python -m unittest discover -s tests -p "test_64tg_ivm_tetrahedral_layers.py" -v
    python scripts/audit_64tg_ivm_geometric_connectivity.py
    python -m unittest discover -s tests -p "test_64tg_ivm_geometric_connectivity.py" -v

## Epistemic status

- 64 tetrahedra to \(\{0,1,2,3\}^3\) barycentre grid: EXACT_BIJECTION
- two 20-cell opposite tetrahedral simplexes: EXACT_IN_THIS_FCC_D3_COORDINATE_MODEL
- 24-cell middle band equals axial-incidence-one cells: EXACT
- 10+6+3+1 layers: EXACT_FROM_SIMPLEX_COORDINATE_SHELLS
- central-inversion pairing: EXACT
- historical identity with the original source diagram: STRONG_STRUCTURAL_MATCH_NOT_INDEPENDENTLY_AUTHENTICATED

The combinatorial and coordinate reconstruction is exact for the specified
FCC/D3 model. The final historical identification remains conditional on
an independent source-image/coordinate registration, not just matching
cell counts and layer structure.

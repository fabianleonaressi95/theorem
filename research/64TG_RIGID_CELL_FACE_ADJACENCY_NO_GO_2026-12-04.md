# 64-TG interior complex: exact face adjacency and conditional rigidity obstruction

**Issue:** #401  
**Status:** exact combinatorial certificate; conditional rigidity theorem  
**Model:** the 94-cell interior complex only (56 tetrahedra, 14 octahedra, 24 square pyramids)

## 1. Exact incidence audit

Starting from the committed data/64tg_fcc_coordinates.json, the audit reconstructs the boundary faces of each interior cell using integer coordinates only:

- each tetrahedron contributes its four triangular faces;
- each octahedron contributes its eight triangular faces;
- each square pyramid contributes four triangular side faces and one square base.

The resulting counts are:

| Quantity | Exact count |
|---|---:|
| Interior cells | 94 |
| Tetrahedra | 56 |
| Octahedra | 14 |
| Square pyramids | 24 |
| Shared triangular faces | 200 |
| Boundary triangular faces | 32 |
| Boundary square faces | 24 |
| Unique faces | 256 |
| Nonmanifold faces | 0 |
| Face-adjacency components | 1 |

Every shared face is a nondegenerate triangle incident to exactly two cells. The cell-adjacency graph is connected. The eight tetrahedra listed as outside_tetrahedra are not part of this 94-cell interior complex and are reported separately.

## 2. Conditional rigidity theorem

Assume:
1. every one of the 94 cells is a rigid body with its listed intrinsic geometry fixed;
2. every shared triangular face is maintained pointwise, with the three shared vertices remaining coincident;
3. cell placements are proper Euclidean motions (SE(3)), with no reflection at a shared face.

A proper Euclidean motion fixing three noncollinear points is the identity. Therefore two adjacent rigid cells sharing one of the audited triangular faces have the same placement. Since the cell-adjacency graph is connected, this equality propagates through all 94 cells.

Hence the assembly has only the six global SE(3) modes and **no internal flex** under these assumptions.

This is an exact conditional no-go for identifying the fully rigid 94-cell interior complex with the one-parameter internal Jitterbug mechanism.

## 3. What the theorem does not rule out

The result does not apply if any of the assumptions is changed. In particular it does not rule out:

- deformable tetrahedra/octahedra/pyramids with variable cell metrics;
- a different hinge/point-joint constraint model that does not keep shared triangular faces pointwise fixed;
- a projection or coarse-graining from the 64-TG to the 12 Jitterbug joints;
- a mechanism that retains only selected vertices/edges and discards the original 94-cell rigid-cell interpretation.

Those alternatives require a new explicit map and a new constraint Jacobian. They must not be described as a rigid-cell immersion of the original 64-TG.

## 4. Relation to the existing FCC/Jitterbug obstruction

The separate exact incidence audit still gives 0/24 overlap between the 24 Jitterbug rods and the 240 stored FCC/D3 edges, despite the exact geometric congruence of the distinguished 12-point cuboctahedral set. The current result adds a second obstruction: preserving the entire 94-cell interior complex as rigid cells removes all internal mobility.

Together these facts rule out the naive identification:
- map the 12 boundary points to the 12 Jitterbug joints;
- retain every 64-TG interior cell as a rigid cell with all face incidences;
- expect the standard Jitterbug flex to extend to the whole 64-TG.

At least one of those requirements must be relaxed.

## 5. Reproduction

```bash
python scripts/audit_64tg_rigid_cell_face_adjacency.py
python -m pytest -q tests/test_64tg_rigid_cell_face_adjacency.py
```

The audit and tests use exact integer coordinates and combinatorial incidence; no floating-point rank threshold or sampled motion is used.

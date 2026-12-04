# 64-TG: connectivity audit and corrected IVM partition

## First result: determinant sign is not the IVM split

The 40-cell complement to the 24 axial-incidence-one tetrahedra admits a
canonical signed-determinant count of 20 positive and 20 negative cells.
That split is exact arithmetically, but each sign class has shared-vertex
component sizes 16+1+1+1+1 and no shared-edge or shared-face contacts.
Therefore the determinant classes are not the two geometric IVMs.

This negative result remains valid and is retained as a regression test.

## Corrected geometric reconstruction

A second exact coordinate derived from each tetrahedron's barycentre gives
a bijection from all 64 tetrahedra to the grid {0,1,2,3}^3. Under this
coordinate the two IVM clusters are the opposite corner simplexes:

- IVM A: q0+q1+q2 <= 3 (20 tetrahedra);
- IVM B: q0+q1+q2 >= 6 (20 tetrahedra);
- middle band q0+q1+q2 in {4,5} (24 tetrahedra).

The middle band is exactly the 24 axial-incidence-one tetrahedra. Each
20-cell simplex has outer-to-inner shell counts 10+6+3+1. Both clusters
are connected by shared vertices and shared edges, and exact central
inversion p -> -p maps one cluster to the other.

The full derivation and independent regression suite are in
docs/research/64tg_ivm_tetrahedral_simplex_reconstruction.md and
scripts/audit_64tg_ivm_tetrahedral_layers.py.

## Epistemic status

- determinant-sign 20/20: EXACT_ARITHMETIC_COUNT_ONLY; REJECTED_AS_IVM_PARTITION
- barycentre grid bijection: EXACT
- two opposite 20-cell simplex clusters: EXACT_IN_THE_FCC_D3_MODEL
- 10+6+3+1 shell structure: EXACT
- central-inversion pairing: EXACT
- historical identity with Gin/Haramein's original diagram: STRONG_STRUCTURAL_MATCH_NOT_INDEPENDENTLY_AUTHENTICATED

The exact coordinate construction resolves the combinatorial IVM question
inside the current FCC/D3 model. Historical source identity still requires
independent registration against the original diagram or source coordinates.

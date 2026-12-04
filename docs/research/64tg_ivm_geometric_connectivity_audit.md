# 64-TG: connectivity audit and candidate IVM simplex partition

## First result: determinant sign is not the IVM split

The 40-cell complement to the 24 axial-incidence-one tetrahedra admits a
canonical signed-determinant count of 20 positive and 20 negative cells.
That split is exact arithmetically, but each sign class has shared-vertex
component sizes 16+1+1+1+1 and no shared-edge or shared-face contacts.
Therefore the determinant classes are not the two geometric IVMs.

This negative result remains valid and is retained as a regression test.

## Second result: exact 20+20 simplex partition in barycentre coordinates

A barycentre-derived integer coordinate gives a bijection from all 64
tetrahedra to {0,1,2,3}^3. The two opposite corner simplexes

- q0+q1+q2 <= 3, and
- q0+q1+q2 >= 6

each contain 20 tetrahedra. Both are connected by shared vertices and
shared edges, are paired by exact central inversion p -> -p, and have
outer-to-inner shell counts 10+6+3+1.

This is an exact two-simplex decomposition of the FCC/D3 tetrahedron set.
However, its complementary 24-cell middle band is not the same subset as
the axial-incidence-one 24 cells from the earlier 40+24 reconstruction:
the intersection is 6 cells, not 24. Therefore the barycentre partition
is a strong IVM candidate but does not yet reconcile the source's claimed
24-cell addition rule.

The full derivation and regression suite are in
docs/research/64tg_ivm_tetrahedral_simplex_reconstruction.md and
scripts/audit_64tg_ivm_tetrahedral_layers.py.

## Epistemic status

- determinant-sign 20/20: EXACT_ARITHMETIC_COUNT_ONLY; REJECTED_AS_IVM_PARTITION
- barycentre grid bijection: EXACT
- two opposite 20-cell simplex clusters: EXACT_IN_THE_FCC_D3_MODEL
- 10+6+3+1 shell structure: EXACT
- central-inversion pairing: EXACT
- simplex middle-24 vs axial-incidence-one 24: DISTINCT_SUBSETS_INTERSECTION_6
- historical identity with Gin/Haramein's complete 40+24 construction: OPEN

The coordinate reconstruction establishes a precise geometric candidate,
not the final historical identification.

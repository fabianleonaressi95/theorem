# T303k — Fano symmetry in SO(7), and why SO(3) is insufficient

## Result

The full Fano automorphism group is
\[
GL(3,2)\cong PSL(3,2),\qquad |GL(3,2)|=168.
\]
It acts faithfully on the seven nonzero vectors of \(\mathbb F_2^3\), permuting the seven points and preserving the seven lines \(\{u,v,u+v\}\).

The induced 7-point permutations are all even. Therefore their permutation matrices are orthogonal with determinant +1, giving an explicit faithful representation
\[
GL(3,2)\hookrightarrow SO(7).
\]
The audit exhausts all 168 matrices, checks all seven Fano lines, verifies 168 distinct induced permutations, and checks their parity.

## Exact obstruction in three dimensions

The finite-subgroup classification of \(SO(3)\) says that its finite subgroups are cyclic, dihedral, or the rotational symmetry groups of the tetrahedron, cube/octahedron, and icosahedron. The corresponding polyhedral group orders are 12, 24, and 60. In particular, there is no finite subgroup of \(SO(3)\) of order 168.

If a faithful homomorphism \(GL(3,2)\to SO(3)\) existed, its image would be a finite subgroup of order 168. This contradicts the classification. Hence
\[
\boxed{GL(3,2)\not\hookrightarrow SO(3).}
\]

This does not prevent individual Fano symmetries from being represented by rotations, nor does it prevent a non-faithful representation. It rules out a faithful realization of the entire 168-element Fano automorphism group as ordinary 3D rotations.

## Consequence for Jitterbug and Q6

The Jitterbug panel frames live in \(SO(3)\). They cannot, by themselves and through a faithful 3D rotation representation, carry the complete \(GL(3,2)\) Fano symmetry.

There is, however, a canonical seven-dimensional orthogonal representation from the seven Fano points. This suggests a mathematically honest next bridge:
- retain the physical panel orientation in \(SO(3)\);
- retain the Fano incidence representation in \(SO(7)\);
- seek a separately defined coupling/intertwiner between these spaces.

A direct-sum ambient space such as \(\mathbb R^3\oplus\mathbb R^7\) is one possible bookkeeping space, but no Jitterbug-induced map into it is established here.

Thus this is an exact representation-theoretic obstruction and a constructive higher-dimensional representation, not yet a physical realization or a spin result.

## Epistemic status

- **EXACT_FINITE_CERTIFICATE:** \(GL(3,2)\) order 168, faithful action on seven Fano points, preservation of all seven lines.
- **EXACT_FINITE_CERTIFICATE:** the 168 induced permutations are even, giving an embedding in \(SO(7)\).
- **EXACT_BY_FINITE_ROTATION_GROUP_CLASSIFICATION:** no faithful embedding in \(SO(3)\).
- **OPEN:** Jitterbug-to-\(SO(7)\) geometric lift/intertwiner.
- **OPEN:** physical spin or actuator interpretation.

## Reproduction

\`\`\`bash
python -m unittest tests.test_t303k_so3_fano_embedding_obstruction -v
python scripts/audit_t303k_so3_fano_embedding_obstruction.py
\`\`\`

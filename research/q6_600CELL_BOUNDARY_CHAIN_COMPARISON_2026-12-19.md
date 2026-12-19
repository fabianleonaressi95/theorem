# 600-cell boundary complex versus the Q6 2-skeleton

**Date:** 2026-12-19  
**Status:** executable combinatorial audit added in PR #1538; strengthened local-incidence, orientation, and connectedness checks are awaiting the updated CI run.  
**Epistemic labels:** cell counts and integer incidence identities: **EXACT_CERTIFICATE (programmatically asserted)**; modular ranks: **NUMERIC (over F_101)**; rational ranks and Betti numbers: **CONDITIONAL on modular rank lower bounds plus the explicit chain/connectivity upper bounds**; chain map: **OPEN**.

## 1. Scope

This note compares two distinct complexes:

1. the simplicial boundary complex of the 600-cell;
2. the two-dimensional cubical skeleton of the 6-cube Q6.

It does not identify either complex with the other and makes no PSU–Anti-Twin claim.

## 2. 600-cell construction and incidence checks

The 600-cell vertices are generated in the standard four-dimensional H4 root realization over Q(sqrt(5)). Adjacency is decided by the exact inner-product condition (v\cdot w=\varphi/2), where (\varphi=(1+\sqrt5)/2). The 1-skeleton is used to enumerate triangles and tetrahedral facets as cliques.

The executable audit asserts the cell counts

| Dimension | Cells |
|---|---:|
| 0 | 120 |
| 1 | 720 |
| 2 | 1200 |
| 3 | 600 |

It also checks the local incidence profile:

- every vertex has degree 12;
- every edge belongs to 5 triangles and 5 tetrahedral facets;
- every triangle belongs to exactly 2 tetrahedral facets;
- every vertex belongs to 30 triangles and 20 tetrahedral facets;
- every tetrahedral facet has 4 triangular faces.

The one-skeleton is checked for connectedness. These checks are stronger than matching only the global f-vector; they provide local regularity and connectivity checks for the generated incidence structure.

## 3. Oriented boundary operators

The boundary matrices have shapes

- (B_1:120\times720),
- (B_2:720\times1200),
- (B_3:1200\times600).

The vertices of each simplex are stored in increasing index order. The 3-simplex orientation is then chosen by the sign of the exact determinant of its four vertex vectors in R4, giving the orientation induced by the outward-oriented unit 3-sphere. The audit checks that each triangular face is incident to two tetrahedra with opposite induced signs.

The simplicial boundary identities (B_1B_2=0) and (B_2B_3=0) are checked over the integers. The orientation check is separate from the formal ∂²=0 check and verifies cancellation across adjacent tetrahedral facets.

## 4. Modular ranks and rational-rank deductions

Sparse exact Gaussian elimination over F_101 reports

[
\operatorname{rank}_{\mathbb F_{101}}(B_1,B_2,B_3)=(119,601,599).
]

A nonzero minor modulo 101 gives a lower bound for the corresponding rational rank. The upper bounds are now supported by executable connectivity and chain-identity checks:

- connectedness of the 600-cell 1-skeleton gives (\operatorname{rank}_{\mathbb Q}(B_1)\le119);
- (B_1B_2=0) gives (\operatorname{rank}_{\mathbb Q}(B_2)\le720-119=601);
- (B_2B_3=0) gives (\operatorname{rank}_{\mathbb Q}(B_3)\le1200-601=599).

Thus, when the updated CI reproduces the modular ranks, the rational ranks follow exactly as ((119,601,599)). The resulting Betti numbers are ((1,0,0,1)). The modular computations remain numerical rank certificates; the rational conclusion is a theorem conditional on those lower bounds and the checked upper-bound hypotheses.

## 5. Q6 2-skeleton

For the standard cubical 2-skeleton of Q6:

| Dimension | Cells |
|---|---:|
| 0 | 64 |
| 1 | 192 |
| 2 | 240 |

The boundary matrices have shapes (64\times192) and (192\times240). The audit checks the Q6 1-skeleton is connected and verifies the integer chain identity (d_1d_2=0). Modular ranks over F_101 are ((63,129)).

Connectedness gives (\operatorname{rank}_{\mathbb Q}(d_1)\le63); the chain identity then gives (\operatorname{rank}_{\mathbb Q}(d_2)\le192-63=129). Therefore, if the modular lower bounds are reproduced, the rational ranks are exactly ((63,129)), and the Betti numbers of the 2-skeleton are ((1,0,111)).

## 6. Comparison and limitations

The homology differs in degree two: the 600-cell boundary has (b_2=0), whereas the Q6 2-skeleton has (b_2=111). Consequently, the two complexes cannot be homotopy equivalent or chain-homotopy equivalent.

This does not rule out a non-invertible chain map, a weighted/equivariant linear intertwiner, an enlarged target complex, or a two-sheet construction with additional structure. No explicit family of chain maps (F_k) has been constructed; it remains **OPEN**. No PSU–Anti-Twin identification is claimed.

## 7. Repository provenance

- PR #1536 records the initial homological comparison.
- PR #1538 supplies the executable construction, integer boundary checks, modular elimination, local incidence checks, coherent orientation checks, and connectedness checks.
- The updated CI run must pass before the strengthened implementation is marked CI-verified.
- PR #1534 remains the separate permutation-module and incidence-orbit audit.

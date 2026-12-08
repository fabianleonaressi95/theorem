# Q6 star-adapted triangulation: exact local links and railway obstruction

**Status: new PL model and induced Q6 certified; the naive closed-star filtration fails at the third prefix. This is a diagnostic result, not a completed railway.**

## 1. Star-adapted PL construction

Construct a triangulated 2-sphere (L) from the octahedral sphere. In six of its eight faces, replace the face interior by a triangulated annulus and a small triangular disk with a marked center. The six marked port disks are pairwise disjoint.

For each (v\in V(Q_6)), take the cone (v*L_v), a triangulated 3-ball. For every Q6 edge (uv) in coordinate direction (i), identify the two port disks (D_{u,i}\subset L_u) and (D_{v,i}\subset L_v), reversing the boundary cycle orientation. The result is a genus-129 handlebody (U), assembled from 64 vertex stars. The core vertices and core edges form an induced subcomplex exactly equal to Q6.

The construction is deliberately star-adapted: each core vertex link is the designed (S^2), with six pairwise disjoint port disks; the star of each core vertex is a 3-ball. The double (M=D(U)) is a closed orientable combinatorial 3-manifold.

## 2. Exact certificate

Script: `scripts/audits/q6_star_adapted_railway_obstruction.py`.

Successful GitHub Actions run: [48168242167](https://github.com/fabianleonaressi95/theorem/actions/runs/48168242167). Exact JSON artifact: [q6-star-adapted-railway-obstruction](https://github.com/fabianleonaressi95/theorem/actions/runs/48168242167).

CI checks:
- (U) is a PL 3-manifold with induced boundary;
- the core is exactly the induced graph Q6: 64 vertices, 192 edges, no triangles;
- all 64 core vertex links are (S^2), each with six disjoint port disks;
- (chi(U)=-128), (chi(\partial U)=-256), hence genus 129;
- the double has 6,016 tetrahedra and is a closed orientable combinatorial 3-manifold;
- all 63 Gray prefixes and suffixes are connected;
- all 63 naive star unions and complements are connected;
- all 63 boundary traces and their boundary complements are PL subsurfaces.

## 3. The obstruction found — and why it matters

The first prefix is
[
W_3=\{000000,000001,000011\}=\{0,1,3\}.
]
The outside vertex (2=000010) is adjacent to both (0) and (3). In its link sphere (L_2\cong S^2), the two selected-neighbour port disks are disjoint. Consequently the link of vertex 2 in the naive union
[
N_{W_3}U=\bigcup_{v\in W_3}\operatorname{st}_v U
]
has two connected components, so this closed-star union is not a 3-manifold with boundary. The complementary piece has the corresponding local defect.

This is not a failure of the ambient handlebody or of Q6 connectivity. It isolates the precise repair required by the railway construction: the local link pieces must be completed/modified so that every initial-segment neighbourhood is a regular-neighbourhood manifold. Adiprasito's §7.1 explicitly describes repairing defective links by attaching pieces in the vertex links and moving the repair into general position.

The local link audit records the six disjoint port disks and the later-neighbour disks in each (L_w). The naive construction has the right link data but does not yet perform the required link repair.

## 4. Scope and next gate

**Passed:** star-adapted handlebody, induced Q6, ambient double, local (S^2)-links and port disks, all prefix/suffix connectivity, and boundary-trace surface checks.

**Still open:** the link repairs needed to make every (N_W U) a manifold, the exact hereditary Condition (3) after repair, and the degree-two envelope identity
[
\mathcal A^2(U)=\mathcal A^2(\Delta).
]
No octavian railway or Theorem 9.2 proof is claimed yet.

Reference: Adiprasito, *Combinatorial Lefschetz Theorems Beyond Positivity*, §7.1, pp. 57–60, especially Conditions (1)–(4) and the discussion of repairing defective links.

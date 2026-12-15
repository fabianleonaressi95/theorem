# G1 — Explicit PL atlas for the boundary of the Q6 0/1-handlebody

**Status:** exact finite combinatorial model and deterministic generator specified; the boundary is a closed connected orientable PL 3-manifold. The model is a chosen atlas, not an intrinsic/canonical triangulation of Q6.  
**Dependency:** T167, T168.  
**Scope:** construct the boundary (Y=\partial H^{(1)}\) of one 4D 0-handle with 129 4D 1-handles, so that H1 can later realize the 240 T168 attaching words as actual polygonal curves.

## 1. Topological target

T167 fixes one 4D 0-handle and 129 4D 1-handles. Its boundary is obtained from (S^3=\partial B^4) by deleting the interiors of 258 disjoint 3-balls and joining the resulting 258 boundary 2-spheres in 129 pairs by (S^2\times I) tubes. Hence
[
Y\cong\#^{129}(S^1\times S^2),\qquad
H_1(Y;\mathbb Z)\cong\mathbb Z^{129}.
]
This section makes that description a fully finite PL model.

## 2. A fixed triangulation of (S^3)

Let (C_{516}) be the simplicial 1-sphere with vertices (a_0,\ldots,a_{515}) and edges ({a_i,a_{i+1\pmod{516}}}). Let (C'_{516}) have vertices (b_0,\ldots,b_{515}) and the analogous cyclic edges. Use disjoint vertex sets and form the simplicial join
[
S=C_{516}*C'_{516}.
]
Since (S^1*S^1\cong S^3), this is a combinatorial 3-sphere. Its maximal simplices are exactly
[
\sigma_{ij}=\{a_i,a_{i+1},b_j,b_{j+1}\},
\quad i,j\in\mathbb Z/516,
]
with indices modulo 516. Thus it has (516^2=266256) tetrahedra and 1032 vertices.

For (k=0,\ldots,257), select
[
B_k=\{a_{2k},a_{2k+1},b_{2k},b_{2k+1}\}.
]
These are 258 distinct maximal tetrahedra of (S). They are pairwise vertex-disjoint: their (a)-edges are a matching in (C_{516}), and their (b)-edges are the same matching in (C'_{516}). Each (B_k) is therefore an embedded PL 3-ball, and the 258 balls have disjoint closures.

Delete only the open 3-simplices \(\operatorname{int}(B_k)\); retain all their boundary faces. The result is a PL 3-manifold with 258 boundary components, each the boundary of one tetrahedron and hence a triangulated (S^2).

## 3. Pair the boundary spheres and insert 129 tubes

Pair the deleted balls as
[
(B_{2r},B_{2r+1}),\quad r=0,\ldots,128.
]
For each pair insert one copy of (S^2\times I), identifying its two ends with the two tetrahedral boundary spheres.

The product is triangulated explicitly. For each triangular face ([x_0,x_1,x_2]) of the first tetrahedral sphere, ordered by the fixed vertex order, let ([y_0,y_1,y_2]) be its image under the chosen end identification. Triangulate the triangular prism by the staircase tetrahedra
[
[x_0,x_1,x_2,y_2],\
[x_0,x_1,y_1,y_2],\
[x_0,y_0,y_1,y_2].
]
The same global ordering is used on every face, so the induced diagonal on each shared rectangular side is consistent. There are four triangular faces per end sphere and three tetrahedra per prism: 12 tetrahedra per tube, 1548 tube tetrahedra in total.

For a reproducible orientable gluing, order the four vertices of each deleted tetrahedron lexicographically. Identify the first sphere with the second by the fixed odd permutation swapping the first two vertices and fixing the other two. An odd permutation of the tetrahedron vertices reverses the induced orientation of its boundary 2-sphere. Thus the tube is glued with the orientation-reversing boundary identification required to extend the orientation of the punctured (S^3).

All 258 endpoint spheres are disjoint, so different tubes have disjoint endpoint vertex sets. The product triangulations introduce no additional vertices. The resulting finite simplicial/PL complex is the boundary atlas (K_Y).

## 4. Exact size and manifold certificate

The tetrahedron count is
[
f_3(K_Y)=(266256-258)+129\cdot12=267546.
]
The vertex set remains the 1032 vertices of (C_{516}*C'_{516}). The construction is a PL manifold by gluing PL manifolds along entire boundary components by PL homeomorphisms:
- the punctured (S^3) is a compact PL 3-manifold with 258 boundary 2-spheres;
- each inserted (S^2\times I) is a PL 3-manifold with two boundary spheres;
- the endpoint identifications are simplicial PL homeomorphisms;
- each boundary sphere is used exactly once.

The result is connected and closed. The orientation-reversing endpoint maps make it orientable. Topologically it is precisely the boundary of a 4D 0-handle with 129 1-handles, hence
[
K_Y\cong_{PL}\#^{129}(S^1\times S^2).
]
Consequently
[
H_0(K_Y;\mathbb Z)=\mathbb Z,\quad
H_1(K_Y;\mathbb Z)=\mathbb Z^{129},\quad
H_2(K_Y;\mathbb Z)=\mathbb Z^{129},\quad
H_3(K_Y;\mathbb Z)=\mathbb Z.
]
The Euler characteristic is zero, as required for a closed orientable 3-manifold.

## 5. Relation to the 129 labelled 1-handles

The 129 tubes are labelled (r=0,\ldots,128). Fix the lexicographic BFS tree and chord ordering from T168. Label tube (r) by chord generator (g_r). This is a declared identification of the 129 geometric handles with the 129 combinatorial generators. It is not inferred from the topology of (Y) alone.

The atlas therefore provides:
- an explicit finite triangulation of (Y);
- 129 disjoint, labelled tube regions;
- a fixed orientation and vertex order;
- a deterministic simplicial prism rule;
- an exact map from the T168 generator labels to the handle labels.

## 6. H1 hand-off: what is now enabled

The 240 T168 words can now be interpreted as loops in the fixed 1-handle spine and then pushed into this fixed triangulated boundary using a collar of the spine. The atlas removes the ambiguity about the ambient 3-manifold and its triangulation.

It does **not** yet output the 240 polygonal attaching curves. A deterministic edge-path realization still has to specify:
1. the spine-to-boundary collar map;
2. the exact edge-path for each generator through its labelled tube;
3. a deterministic PL perturbation into the boundary triangulation;
4. a certificate that the 240 resulting curves are embedded and pairwise disjoint.

Nor does G1 determine any framing. The normal winding calculation remains a separate H1-G3 task.

## 7. Reproduction

Run:
```bash
python scripts/audit_q6_g1_boundary_atlas.py
python -m unittest discover -s tests -p "test_q6_g1_boundary_atlas.py" -v
```

The standard-library audit verifies the 266256 base tetrahedra, the 258 pairwise vertex-disjoint deleted tetrahedra, the 129 pairings, the 12-tetrahedron prism decomposition, and the final count 267546. It does not attempt to materialize all 267546 tetrahedra or claim a full software vertex-link audit; the PL-manifold proof is the explicit gluing argument above.

## 8. Evidence ledger

| Claim | Status |
|---|---|
| (C_{516}*C'_{516}\cong S^3) | **PROVED** |
| 258 selected tetrahedra are pairwise vertex-disjoint | **EXACT_CERTIFICATE** |
| 129 endpoint pairings and 129 product tubes | **EXACT_CONSTRUCTION** |
| Each (S^2\times I) tube has 12 staircase tetrahedra | **EXACT_CONSTRUCTION** |
| (K_Y\cong_{PL}\#^{129}(S^1\times S^2)) | **PROVED** |
| 1032 vertices and 267546 tetrahedra | **EXACT_CERTIFICATE** |
| T168 generator-to-tube label correspondence | **CONVENTION_FIXED** |
| 240 polygonal attaching curves in (K_Y) | **OPEN (H1-G2)** |
| 240 geometric framings | **OPEN (H1-G3)** |
| Post-surgery boundary homology | **OPEN (H1-G4)** |

**Interpretation:** G1 is now a concrete PL ambient carrier, not yet the attaching link. It gives the geometric stage on which H1 can construct the 240 curves without inventing their framings.

# H1-G2a — Embedded graph spine and exact realization of the 240 T168 words

**Status:** the PL graph spine is explicitly constructed in the G1 boundary atlas; all 240 T168 words expand to closed based walks with exact read-back. The final disjoint polygonal link is still **OPEN**.  
**Dependencies:** T167, T168, G1 (Q6_G1_PL_BOUNDARY_ATLAS.md).  
**Scope:** fix the missing map from the 129 labelled tubes to a concrete embedded graph in the triangulated boundary, and realize every square word as a walk in that graph.

## 1. Dual graph of the punctured join

The G1 3-sphere has tetrahedra
\[
\sigma_{ij}=\{a_i,a_{i+1},b_j,b_{j+1}\},\qquad (i,j)\in(\mathbb Z/516)^2.
\]
Its tetrahedral dual graph is the toroidal grid with vertices \((i,j)\) and neighbors
\[
(i\pm1,j),\qquad(i,j\pm1)\pmod{516}.
\]
Remove the 258 selected tetrahedra \(B_k=\sigma_{2k,2k}\), \(0\leq k<258\). The remaining dual graph has 265998 vertices. The deterministic breadth-first search uses root \((0,1)\), the lexicographically first surviving vertex, and lexicographically sorted neighbors.

The audit verifies that this remaining dual graph is connected and that the BFS parent relation is a spanning tree with exactly 265997 edges.

## 2. A PL embedded connecting tree in the punctured sphere

For each removed tetrahedron \(B_k\), choose its lexicographically first triangular boundary face \(F_k\). The other tetrahedron incident to \(F_k\) is a unique surviving tetrahedron \(\tau_k\); the audit computes it exactly and verifies that all 258 chosen faces and all 258 adjacent tetrahedra are distinct.

Realize the dual BFS tree in the barycentric subdivision of the punctured 3-sphere:
- place a vertex at the barycenter of each surviving tetrahedron;
- place a vertex at the barycenter of each shared triangular face used by a tree edge;
- join each tetrahedron barycenter to the relevant face barycenters by straight PL segments inside that tetrahedron;
- for each boundary port, join the adjacent tetrahedron barycenter to the barycenter of \(F_k\).

Inside a tetrahedron, the segments from its barycenter to distinct face barycenters meet only at the tetrahedron barycenter. Across a shared face, the two segments meet at that face barycenter. Since the dual parent graph is a tree, this gives an embedded PL tree \(T\) in the punctured sphere, with one leaf at each of the 258 selected boundary ports.

The compact count uses the contracted dual graph: 265998 tetrahedron vertices plus 258 boundary leaves, and 265997+258 tree edges. Barycentric face-centre subdivisions do not change its topology.

## 3. Deterministic tube arcs and the 129-cycle graph

For tube \(r\), pair ports \(F_{2r}\) and \(F_{2r+1}\), exactly as in G1. Let \(\phi_r:S^2_{2r}\to S^2_{2r+1}\) be the fixed simplicial endpoint identification of that tube. Let \(p_r\) and \(q_r\) be the barycentres of the selected port faces. In the barycentric subdivision of the first endpoint sphere, choose the lexicographically first shortest edge path from \(p_r\) to \(\phi_r^{-1}(q_r)\). Its product at level \(t=1/2\), joined to the two vertical product segments, defines a deterministic PL arc through \(S^2\times I\) from \(p_r\) to \(q_r\). The arc has interior in the tube and meets the connecting tree only at its endpoints.

Add these 129 tube arcs to \(T\), obtaining an embedded graph \(\Gamma\subset Y\). In the contracted graph count:
\[
V(\Gamma)=265998+258=266256,
\]
\[
E(\Gamma)=265997+258+129=266384,
\]
and therefore
\[
\beta_1(\Gamma)=E-V+1=129.
\]
The graph is a tree plus one added edge for each tube.

Topologically, the punctured \(S^3\) is simply connected. Joining its 258 boundary spheres in the 129 G1 pairs by the product tubes adds 129 free generators. The connecting tree supplies paths from a fixed root to every tube endpoint; the 129 tube arcs close those paths into a free basis. Thus inclusion of \(\Gamma\) induces the chosen free basis of \(\pi_1(Y)\cong F_{129}\).

## 4. Identification with the T168 generators

Orient tube arc \(r\) from port \(F_{2r}\) to port \(F_{2r+1}\), and identify this positive cycle with the T168 chord generator \(g_r\). This is the explicit geometric realization of the already declared G1 label convention.

The based generator loop is:
\[
\gamma_r=(\text{tree path root}\to F_{2r})\;*\;
(\text{tube arc }r)\;*\;
(\text{tree path }F_{2r+1}\to\text{root}).
\]
Its reverse represents \(g_r^{-1}\).

For every one of the 240 T168 words, replace each signed letter \(g_r^{\pm1}\) by \(\gamma_r^{\pm1}\). The result is a closed based PL graph walk in \(\Gamma\). The audit independently reads the signed tube labels back from the expanded walk and checks exact equality with the original T168 word (not merely equality after abelianization).

## 5. Exact audit and reproducibility

Run:
\[
\begin{aligned}
&\text{python scripts/audit\_q6\_g2\_graph\_spine.py}\\
&\text{python -m unittest tests.test\_q6\_g2\_graph\_spine -v}
\end{aligned}
\]

The standard-library audit verifies:
- all 265998 surviving dual vertices are reached;
- the 265997 BFS parent edges form a spanning tree;
- all 258 boundary ports are distinct and have distinct surviving adjacent tetrahedra;
- the 129 tube edges give cycle rank exactly 129;
- all 240 T168 words expand and read back exactly;
- the deterministic dual-tree parent map has SHA-256
  e23033cdb81d6e9145feea36322f836879876ed14c90aa77c1eab3f5c0f9cb79.

The test suite checks the same structural assertions. The graph is specified geometrically in the barycentric subdivision; the compact audit does not materialize every subdivided simplex.

## 6. Important boundary: graph walks are not yet the attaching link

A graph walk can revisit vertices and edges, and different square words can share graph segments. Consequently the 240 walks are **not** yet 240 disjoint embedded circles. General position guarantees that representatives exist, but this document does not mislabel that existence theorem as a constructed link.

The remaining G2b task is to construct a finite regular neighborhood of \(\Gamma\) in the fixed PL 3-manifold and give a deterministic local routing/parallel-copy algorithm for all 240 walks. It must output 240 polygonal cycles in a common subdivision, then certify:
1. no self-intersections;
2. pairwise disjointness;
3. exact free-group word read-back after the perturbation;
4. invariance under the chosen local resolutions.

Only after those checks will H1-G2 be complete. G3 framing remains separate and open.

## 7. Evidence ledger

| Claim | Status |
|---|---|
| Surviving tetrahedral dual graph is connected | **EXACT_CERTIFICATE** |
| Deterministic dual BFS tree has 265997 edges | **EXACT_CERTIFICATE** |
| 258 distinct boundary ports | **EXACT_CERTIFICATE** |
| Embedded PL connecting tree in punctured \(S^3\) | **PROVED BY CONSTRUCTION** |
| 129 tube arcs and embedded graph \(\Gamma\) | **PROVED BY CONSTRUCTION** |
| \(\beta_1(\Gamma)=129\), basis of \(\pi_1(Y)\) | **PROVED** |
| 240 closed graph walks with exact T168 read-back | **EXACT_CERTIFICATE** |
| 240 pairwise-disjoint polygonal attaching curves | **OPEN (H1-G2b)** |
| 240 framings and post-surgery homology | **OPEN (H1-G3/G4)** |

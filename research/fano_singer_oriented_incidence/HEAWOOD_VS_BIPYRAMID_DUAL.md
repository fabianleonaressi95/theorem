# Heawood incidence versus the dual graph of the heptagonal bipyramid

**Status: EXACT_COMBINATORIAL / RESEARCH.** This note isolates the correct comparison level. It does not identify the Heawood graph with the bipyramid dual graph, and it does not claim a geometric realization of the Fano plane in Euclidean space.

## 1. Two different incidence constructions

There are two natural 7-by-7 or 14-vertex constructions in this problem, and their roles must not be conflated.

### Fano point-line incidence

Let
\[
H_{p,i}=1\quad\Longleftrightarrow\quad p\in L_i,
\qquad L_i=\{i,i+1,i+3\}\pmod 7.
\]
Here H is a 7-by-7 matrix. Every row and column has sum 3, and
\[
HH^T=2I_7+J_7.
\]
Its bipartite incidence graph has seven point-vertices and seven line-vertices. Its 21 edges are the 21 point-line flags. This 3-regular graph on 14 vertices is the **Heawood graph**.

Write its adjacency matrix in block form as
\[
Q=\begin{pmatrix}0&H\\H^T&0\end{pmatrix}.
\]
The graph is connected and has girth 6.

### Bipyramid face-edge incidence

For the heptagonal bipyramid, write
\[
F_i^+=(N,v_i,v_{i+1}),\qquad F_i^-=(S,v_i,v_{i+1}),
\]
and let its edges be
\[
e_i=\{v_i,v_{i+1}\},\quad
t_i=\{N,v_i\},\quad
b_i=\{S,v_i\}.
\]
Let B be the 14-by-21 face-edge incidence matrix: B_{F,e}=1 precisely when edge e belongs to triangular face F. Every row sum is 3 and every column sum is 2.

The face adjacency matrix is
\[
D=BB^T-3I_{14}.
\]
Indeed, the diagonal of BB^T is 3, while an off-diagonal entry is 1 exactly when the two distinct faces share an edge. The graph with adjacency D is the **dual graph of the bipyramid**: its vertices are the 14 triangular faces, and two vertices are adjacent when the corresponding faces share an edge.

In this case D is exactly the 7-prism graph:
- one 7-cycle on F_0^+,...,F_6^+;
- one 7-cycle on F_0^-,...,F_6^-;
- seven rungs F_i^+—F_i^-.

Thus the dual graph is 3-regular on 14 vertices and has 21 edges, just like the Heawood graph, but it is not the Heawood graph.

## 2. Exact obstruction to graph isomorphism

The two graphs have different girths:
\[
\operatorname{girth}(Q)=6,\qquad
\operatorname{girth}(D)=4.
\]
The 4-cycle in D is visible on adjacent indices i,i+1:
\[
F_i^+\to F_{i+1}^+\to F_{i+1}^-\to F_i^-\to F_i^+.
\]
The Heawood graph has no cycles of length 3, 4, or 5. Therefore no graph isomorphism can identify Q with D.

An independent exact invariant gives
\[
\operatorname{tr}(Q^4)=210,\qquad
\operatorname{tr}(D^4)=266.
\]
Trace of a matrix power is invariant under permutation conjugacy, so this also rules out graph isomorphism.

This is a second, independent negative result. It is not a statement that the Fano incidence matrix H and the bipyramid face-edge incidence matrix B are the same type of object: H is 7-by-7, whereas B is 14-by-21.

## 3. What the matrix B actually represents

B is the incidence matrix of the bipyramid's **faces versus edges**. Its bipartite incidence graph has 14 face-vertices and 21 edge-vertices, hence 35 vertices and 42 incidence edges; face-nodes have degree 3 and edge-nodes degree 2. This is the subdivision of the bipyramid dual graph, not the 14-vertex Heawood graph.

The identity
\[
BB^T=3I_{14}+D
\]
recovers face adjacency by eliminating the edge-indexed side. In parallel, H recovers the Fano point-line incidence graph directly through Q. These are related kinds of incidence operators, but their index sets and degree patterns differ.

## 4. Singer symmetry on both sides

On the Fano side, translation i↦i+1 simultaneously shifts points and lines and preserves H, hence Q.

On the bipyramid side, rotate the equatorial labels i↦i+1. This shifts:
- F_i^+ and F_i^- among faces;
- e_i, t_i, and b_i within their respective edge families.

The corresponding permutation actions preserve D and B. The standard-library audit verifies the two adjacency invariances and the face-edge equivariance entry by entry.

The common cyclic symmetry is therefore real and exact, but it does not turn the two graphs into isomorphic graphs. It is a shared C_7-action on two different combinatorial objects.

## 5. Reproducible verification

Run:

    python3 scripts/audits/fano_heawood_bipyramid_dual_audit.py

The script uses only the Python standard library and checks:
- H row/column degrees and HH^T=2I+J;
- Q is 3-regular, has girth 6, and tr(Q^4)=210;
- B has face-degree 3 and edge-degree 2;
- D=BB^T−3I is exactly the 7-prism;
- D has girth 4 and tr(D^4)=266;
- Singer shift preserves Q, D, and B.

The audit was executed successfully; all assertions passed.

## 6. Epistemic status and next mathematical step

- **EXACT_COMBINATORIAL:** Fano incidence H, Heawood adjacency Q, bipyramid face-edge incidence B, and dual adjacency D.
- **EXACT_NEGATIVE_RESULT:** Q and D are not isomorphic, by girth and fourth trace moment.
- **EXACT_EQUIVARIANCE:** the same cyclic shift C_7 preserves each construction and the relevant incidence matrices.
- **NOT CLAIMED:** an isomorphism between Heawood and the bipyramid dual; an identification H=B; a Euclidean realization of Fano incidence by ordinary rays.
- **OPEN:** formulate a typed correspondence between the two incidence operators (including their different row and column index sets), or define an intermediate operator/category in which a meaningful equivariant map can be tested.

No merge is implied by this research note.

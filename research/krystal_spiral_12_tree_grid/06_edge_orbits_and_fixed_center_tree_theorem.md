# Tree Grid: edge orbits and the fixed-centre tree theorem

**Date:** 2026-12-25  
**Status:** exact graph-theoretic results under explicit hypotheses; canonical Tree Grid topology remains OPEN.  
**Repository:** continuation of the existing Krystal Spiral / 12 Tree Grid research branch. No merge.

## 1. Involution on the twelve peripheral labels

Let
\[
V_{12}=\{1,\ldots,12\},\qquad \sigma(i)=13-i.
\]
The six peripheral vertex orbits are
\[
\{1,12\},\{2,11\},\{3,10\},\{4,9\},\{5,8\},\{6,7\}.
\]
Include, when part of the model, a distinct central vertex (O) with \(\sigma(O)=O\). Thus the full vertex set has seven vertex orbits: one singleton \(\{O\}\) and six pairs.

## 2. Classification of peripheral edge orbits

For a simple undirected peripheral edge \(e=\{i,j\}\), define
\[
\sigma_E(e)=\{13-i,13-j\}.
\]
An edge is fixed as an unordered pair exactly when
\[
\{i,j\}=\{13-i,13-j\}.
\]
Since no peripheral vertex is fixed, this equality forces
\[
j=13-i.
\]
Therefore the only possible fixed peripheral edges are the six antipodal/pair edges
\[
\{1,12\},\{2,11\},\ldots,\{6,7\}.
\]
Every other peripheral edge belongs to an orbit of size two. If there are (m) two-edge orbits and (f) fixed peripheral edges, then
\[
|E_{\rm per}|=2m+f,\qquad 0\leq f\leq6.
\]
This is a classification of possible edge orbits, not a claim that any of these edges actually occurs in the canonical Tree Grid.

## 3. Edges incident to the central vertex

An edge \(\{O,i\}\) is mapped to \(\{O,13-i\}\). These are distinct because no peripheral label is fixed. Hence central spokes, if present, occur in six possible two-edge orbits:
\[
\bigl\{\{O,i\},\{O,13-i\}\bigr\},\qquad i=1,\ldots,6.
\]
If the graph is invariant under \(\sigma\), the presence of one spoke forces the reflected spoke to be present as well. This does not imply that all twelve spokes exist.

## 4. Fixed-centre tree theorem

**Theorem.** Let (T) be a finite connected tree with vertex set
\[
V(T)=\{O,1,\ldots,12\}.
\]
Suppose \(\sigma\) is a graph automorphism satisfying
\[
\sigma(O)=O,\qquad \sigma(i)=13-i.
\]
Then:

1. (O) is the unique fixed vertex.
2. No edge is inverted by \(\sigma\) (that is, there is no edge \(\{i,13-i\}\) whose endpoints are exchanged).
3. Every edge belongs to an orbit of size two.
4. The quotient graph (T/\langle\sigma\rangle), whose vertices and edges are the orbits, is a tree with seven vertices and six edges.

**Proof.** The listed action fixes (O) and no peripheral vertex, proving (1). Suppose an edge \(\{u,v\}\) were inverted, so \(\sigma(u)=v\) and \(\sigma(v)=u\). In the geometric realization of the tree, the midpoint of this edge is fixed. The unique path from the fixed vertex (O) to that midpoint is preserved pointwise by the involution: a tree has a unique path between any two points, and an isometry of that path fixing its endpoints fixes every point on it. Since (O) is not the midpoint, this path contains one of the endpoints (u,v), which would then be a fixed vertex. This contradicts (1). Thus no edge is inverted, proving (2). Since an edge orbit under an involution has size one or two, and size one would mean an inverted edge or an edge with both endpoints fixed (impossible here), every edge orbit has size two, proving (3).

A tree on thirteen vertices has twelve edges. The quotient therefore has seven vertex orbits and six edge orbits. It is connected because it is the quotient of a connected graph. It has no cycle: a cycle in the quotient would lift to a closed walk in the tree; equivalently, contracting the paired action without inversions preserves the tree property. Hence the quotient is a tree. More directly, a connected quotient multigraph with seven vertices and six edges is a tree once loops and parallel-edge pathologies are excluded; the orbit quotient of a tree action without inversions has these properties. This proves (4). \(\square\)

**Interpretation.** If the full 13-vertex Tree Grid is genuinely a tree and the stated involution is an automorphism, its six paired branches are organized by a seven-vertex quotient tree rooted at the central orbit \(\{O\}\). No peripheral north–south pair can be joined directly by an edge.

## 5. A useful caution: “Tree Grid” need not mean a tree

The theorem is conditional on the underlying graph being a connected tree. If the canonical Tree Grid contains cycles, then fixed peripheral edges may occur and cycle holonomy may be nontrivial. The name “Tree Grid” alone does not settle this topological question. The primary diagram must determine whether the graph is a tree, a graph with cycles, or a cell complex.

## 6. Consequences for incidence and transport

For any actual edge list, the construction should proceed as follows:

1. Form the undirected edge orbits under \(\sigma\).
2. Choose one representative from each two-edge orbit.
3. Orient representatives and define the reflected orientations consistently, including the sign in the induced action on oriented chains.
4. Build the incidence matrix (B) and test exactly
\[
P_VB=BP_E.
\]
5. Only after this test, build the symmetry-reduced incidence and Laplacian blocks.

If the graph is a tree, there are no graph cycles on which to test nontrivial graph holonomy. A nontrivial global holonomy programme would then have to use a richer structure (for example, a 2-complex with face boundaries), or a transport rule with additional internal state. This distinction prevents confusing graph-theoretic tree structure with a geometric spiral's angular evolution along an open branch.

## 7. Epistemic status

| Statement | Status |
|---|---|
| Peripheral fixed-edge classification | PROVED |
| Central-spoke orbit classification | PROVED |
| No inverted edges for a 13-vertex tree with unique fixed vertex (O) | PROVED under tree and automorphism hypotheses |
| Seven-vertex, six-edge quotient tree | PROVED under the same hypotheses |
| Canonical Tree Grid is a connected tree | OPEN |
| Actual central spokes and peripheral edges | OPEN |
| Incidence equivariance for the canonical diagram | OPEN |
| Kristall transport assignment on actual branches | OPEN |

No Lean compilation, automated tests, or CI verification are claimed.

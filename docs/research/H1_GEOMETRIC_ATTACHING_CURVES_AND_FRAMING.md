# H1 — Geometric attaching curves and framing obstruction for the Q6 square-spine handlebody

**Date:** 2026-12-15  
**Scope:** T167–T168 continuation. This note formalizes what the existing combinatorics determines, what framing data mathematically requires, and the exact certificate contract for a future geometric construction.  
**Status:** exact framing-class obstruction and construction specification; explicit embedded 240-component link and its induced framings remain OPEN.

## 1. Frozen input — do not regenerate the combinatorics

T167 constructs a smooth compact 4D 0/1/2-handlebody whose spine is the Q6 square 2-skeleton. T168 fixes:
- the lexicographic breadth-first spanning tree of Q6 rooted at vertex 0;
- 63 tree edges and 129 oriented chord generators;
- all 240 oriented square attaching words;
- the exact rational boundary rank 129 and H2 rank 111.

The 240 words determine 240 conjugacy/free-homotopy classes in the boundary of the 4D 0/1-handlebody, identified with the closed oriented 3-manifold
\[
Y=\partial H_1\cong \#^{129}(S^1\times S^2).
\]
They do **not** determine a link embedding or a framing. T168 already states this distinction; H1 must respect it.

## 2. Exact framing obstruction

Let \(K\subset Y\) be an oriented embedded circle in an oriented 3-manifold. Its normal bundle \(\nu K\to S^1\) is an oriented real rank-two bundle. Since every oriented rank-two bundle over \(S^1\) is trivial, framings exist.

However, homotopy classes of oriented framings form a torsor for
\[
[S^1,SO(2)]\cong\pi_1(SO(2))\cong\mathbb Z.
\]
Thus a framing is not a property of the free-homotopy class of \(K\). Given one framing, every integer twist produces another, and no integer is distinguished until a reference normal trivialization or equivalent geometric structure is supplied.

For a 240-component oriented link \(L=\bigsqcup_{i=1}^{240}K_i\), the framing choices form a torsor for \(\mathbb Z^{240}\) once the embeddings and orientations are fixed. When the relevant homological hypotheses hold, off-diagonal linking data depend on the embedded link; diagonal framing coefficients depend on the chosen reference normal trivializations. Ordinary integer linking is not defined for arbitrary non-null-homologous components in this boundary, as detailed in Section 8.

**Consequence.** The 240 T168 words alone cannot determine 240 canonical integers. Setting every framing to zero without specifying a reference field/normal section would silently add 240 conventions and cannot be labelled a Q6-derived geometric result.

## 3. What general position does and does not provide

Because \(Y\) is three-dimensional, finitely many loop representatives of prescribed free-homotopy classes can be perturbed into a pairwise disjoint link. This is an existence statement. It does not by itself provide:
1. a frozen triangulation of \(Y\);
2. a deterministic polygonal representative for each of the 240 words;
3. a certificate that the resulting component reads back to its prescribed word;
4. a normal section that defines its framing;
5. the resulting linking data, including a full 240×240 matrix only if the required homological hypotheses and pairing are specified.

The phrase “the curves can be made disjoint” must therefore not be reported as “the 240 attaching curves have been constructed.”

## 4. A reproducible geometric construction contract

The next implementation must freeze the following data before reporting numerical framings.

### G1 — Handle atlas and boundary triangulation — CONSTRUCTED

The finite PL boundary atlas is specified in `Q6_G1_PL_BOUNDARY_ATLAS.md`. It realizes \\(Y=\\partial H_1\\cong\\#^{129}(S^1\\times S^2)\\) as the join \\(C_{516}*C'_{516}\\cong S^3\\), with 258 pairwise vertex-disjoint tetrahedral 3-balls removed and paired by 129 explicitly triangulated \\(S^2\\times I\\) tubes. The model has 1032 vertices and 267546 tetrahedra. Each tube is labelled by one T168 chord generator. The standard-library audit and tests check the finite counts, disjointness, prism tetrahedra, and exact tube boundary faces.

This fixes the ambient PL boundary and handle labels. It does not yet specify the 240 generator loops as polygonal edge paths in the boundary; a collar and explicit connector arcs are still needed.

### G2a — Embedded graph spine and exact word realization — CONSTRUCTED

The deterministic dual-BFS construction in Q6_H1_G2A_EMBEDDED_GRAPH_SPINE.md embeds a connecting tree in the punctured join sphere and adds the 129 G1 tube arcs. The surviving dual graph has 265998 vertices and a BFS tree with 265997 edges; the 258 boundary ports are distinct. Adding the 129 tube arcs gives an embedded graph \(\Gamma\subset Y\) with \(\beta_1(\Gamma)=129\), a chosen basis of \(\pi_1(Y)\).

Every signed T168 generator is represented by the corresponding tree–tube–tree graph loop. All 240 square words expand to closed based graph walks, and the audit reads back the exact signed tube labels. The deterministic parent-tree hash is recorded in the G2a certificate.

### G2b — Disjoint polygonal link — OPEN

The 240 graph walks can share edges and vertices and may self-revisit. They are not yet 240 embedded, pairwise-disjoint circles. The next construction must triangulate a regular neighborhood of \(\Gamma\), route parallel strands through each edge tube, resolve all vertex-ball pairings by deterministic rational PL arcs, and certify in a common subdivision:
1. no self-intersections;
2. pairwise disjointness;
3. exact free-group word read-back after perturbation;
4. preservation of the assigned free-homotopy classes.

Only this G2b output closes the attaching-link construction.

### G3 — Reference normal field and induced framing

Freeze an explicit oriented trivialization (parallelization) of \(TY\), or another explicit normal-reference structure, in the same handle atlas. For each oriented tangent vector to \(K_i\), use the reference structure to define a nonzero normal vector field and push \(K_i\) slightly in that direction.

The framing integer is computed as the winding class of the chosen normal section relative to this frozen reference trivialization. It is not automatically a self-linking number: an attaching component can represent a nonzero class in H_1(Y;Z), in which case the ordinary bounding-chain definition of linking is unavailable. The reference trivialization is part of the input and must be versioned and hashed. A different parallelization can shift the integers; the output is therefore **canonical relative to the published atlas**, not absolute or intrinsic to the abstract Q6 words.

### G4 — Linking and 2-handle certificate

Publish:
- the 240 component edge paths and their word read-back;
- the reference normal field and push-off paths;
- the 240 diagonal framing/winding values relative to the fixed reference trivialization;
- off-diagonal linking data only for pairs for which the declared homological hypotheses make the pairing well-defined, or a separately defined equivariant/intersection pairing;
- exact or certified intersection/linking computations (not floating visual estimates);
- the resulting cellular/handle boundary maps and integral homology of the post-attachment boundary and 4-manifold.

Only after these outputs are present can the T167 2-handle stage be called geometrically instantiated.

## 5. Invariants and validation gates

The following checks are mandatory:
- **G1:** every attaching path lies in the frozen boundary triangulation and is closed;
- **G2:** each path decodes to exactly its assigned T168 conjugacy class;
- **G3:** all 240 paths are embedded and pairwise disjoint;
- **G4:** every push-off is disjoint from its core and its normal-section winding is reproducible; ordinary self-linking is used only when its homological hypotheses hold;
- **G5:** changing a framing by one full twist changes only the corresponding diagonal coefficient by ±1, under the fixed orientation convention;
- **G6:** reordering components conjugates any well-defined linking matrix by the corresponding permutation matrix;
- **G7:** reversing a component orientation applies the standard row/column sign changes and leaves the underlying unoriented surgery data consistently represented.

The existing exact invariants remain the baseline:
\[
(h_0,h_1,h_2)=(1,129,240),\qquad
(H_0,H_1,H_2)=(\mathbb Z,0,\mathbb Z^{111}),\qquad \chi=112.
\]
They do not determine the framed-link matrix or the boundary after surgery.

## 6. Relation to T166, T167, T168 and T170

- **T166:** exact local vertex-link obstruction for the raw cubical 4-skeleton.
- **T170:** exact global obstruction \(H_4(K)=\mathbb Z^{11}\); no connected compact 4-manifold can preserve the raw 4-skeleton homotopy type.
- **T167:** valid smooth 4D handlebody carrier for the Q6 square spine, with noncanonical framing choices not yet geometrically selected.
- **T168:** exact deterministic 240 square words, but no link embedding or framing.
- **H1 (this note):** proves why the missing framing data cannot be recovered from words alone and specifies the geometric data/certificates needed to construct it.

This does not close H1. It converts the vague request “construct the 240 curves and do not assign arbitrary framings” into a finite, reproducible geometric input/output contract.

## 7. Evidence classification

- **PROVED EXACTLY:** the framing classes of an oriented knot in an oriented 3-manifold form a \(\mathbb Z\)-torsor.
- **PROVED EXACTLY:** T168 words determine free-homotopy classes, not embeddings or integer framings.
- **EXISTENCE:** the finite family of loop classes admits pairwise disjoint representatives in a 3-manifold after general-position perturbation.
- **CONSTRUCTED:** frozen PL boundary triangulation and labelled 129-handle atlas (G1).
- **CONSTRUCTED:** embedded graph spine of rank 129 and exact graph-walk realization/read-back of all 240 T168 words (G2a).
- **OPEN:** 240 disjoint polygonal link components (G2b), reference normal field, computed framing integers and well-defined linking data, post-attachment boundary homology, and H2/H3/H4 extension.


## 8. Homology restriction on ordinary linking numbers

For the standard boundary (Y=\#^{129}(S^1\times S^2)), (H_1(Y;\mathbb Z)\cong\mathbb Z^{129}). The T168 square words are cycles in the graph spine and need not be null-homologous in (Y). Therefore an ordinary integer linking number defined by bounding one component with an integral 2-chain cannot be assumed for every pair. The geometric audit must first compute the homology class of every component under the fixed boundary-to-handlebody map. It may report ordinary linking only when the relevant class is zero (or after a specified surgery/quotient); otherwise it must use a precisely defined alternative pairing.

This restriction is part of H1, not a cosmetic convention. A full symmetric integer linking matrix is not a valid default output for this boundary.

# Q6 ambient 3-manifold: regular-neighborhood double construction

**Status: PL construction specified; finite relative triangulation generator and exact link certificate remain implementation gates.** This replaces the unnecessarily restrictive first target of forcing the ambient manifold to be S^3.

## 1. Why the ambient manifold need not be S^3

Theorem 9.2 is stated for a combinatorial manifold; the Q6 graph need not be placed in a triangulated 3-sphere specifically. The already audited rational straight-line embedding in R^3 is tame and supplies a PL embedding
\[
|Q_6|\hookrightarrow S^3.
\]
Let \(H=N(|Q_6|)\) be a closed PL regular neighborhood in \(S^3\). Since Q6 is connected, \(H\) is a handlebody whose spine is Q6. Its genus is the first Betti number of the graph:
\[
g=\beta_1(Q_6)=|E|-|V|+1=192-64+1=129.
\]
Now form the double
\[
M= D(H)=H\cup_{\partial H} H.
\]
This is a closed orientable PL 3-manifold, homeomorphic to
\[
\#^{129}(S^1\times S^2).
\]
The original Q6 graph is contained in the first copy of H and remains a subcomplex after a triangulation relative to the spine. Thus the correct initial ambient target is this explicit PL double, not necessarily S^3.

## 2. Finite relative triangulation recipe

Input: the rational coordinates \(p_t=(t,t^2,t^3)\), \(t=0,\ldots,63\), and the 192 straight edge segments specified by the Q6 cubical edge list.

1. Use the exact nonintersection certificate to regard the union of segments as an embedded finite PL graph.
2. Choose a rational polyhedral regular neighborhood of this graph: disjoint small vertex 3-balls and disjoint edge 1-handles, attached along pairwise disjoint boundary disks. The radii/offsets must be selected by exact rational separation bounds, not floating-point tolerances.
3. Triangulate each vertex ball relative to its six incident core arcs and port disks. Triangulate each edge 1-handle relative to its two port disks and core arc. Glue along the port triangulations. The resulting finite simplicial complex K triangulates H and contains the original graph as a simplicial subcomplex (subdivide each graph edge only if required by the relative triangulation).
4. Retain the induced triangulation of \(\partial H\). Take a second copy K' and identify corresponding boundary simplices by the identity simplicial map. The quotient is a finite triangulation of the double M. If the boundary triangulation is not initially simplicial after identification, apply a common barycentric subdivision before gluing.
5. Certify the resulting closed complex: every triangle lies in exactly two tetrahedra; every edge link is a simplicial circle; every vertex link is a triangulated 2-sphere; the complex is connected and orientable; the Q6 vertex/edge map is injective and preserves all 192 edges.

The core graph is a spine of H, so it is homotopy equivalent to H. The double has the stated homeomorphism type. This gives a legitimate closed combinatorial 3-manifold ambient space without requiring the complement of the embedded graph in S3 to be a handlebody.

## 3. Exact arithmetic requirements

All input coordinates and graph incidences are integral. The implementation must compute:
- exact determinants / orientation signs for the rational PL embedding;
- exact lower bounds for distances between disjoint compact edge segments and between nonincident vertex/edge pieces;
- rational offsets smaller than the certified separation bounds;
- exact face incidence and link isomorphisms in the output triangulation;
- the boundary pairing map used in the double.

Do not accept a floating-point-only intersection or link check. If a robust exact polyhedral regular-neighborhood implementation is unavailable, stop at the PL existence proof and label the triangulation generator pending; do not emit a fabricated tetrahedron list.

## 4. Consequences for the Theorem 9.2 pipeline

Once K and its double are materialized and pass the link audit, Q6 is literally a subcomplex of a closed combinatorial 3-manifold. The railway construction can then be made geometrically inside the handlebody neighborhood, using the existing Gray order as an ordering candidate, but the actual neighborhoods and complementary manifolds still need to be constructed.

For a 1-dimensional Q6 subcomplex in dimension d=4, the railway parameter in (5′)–(6′) is k=2, so those clauses require injections only through H0 (k-2=0). This does not discharge the other hereditary/octavian railway conditions.

The dimension-four algebraic gate remains
\[
\mathcal B^1(M)\xrightarrow{\cdot\ell^2}\mathcal B^3(M),
\]
together with the relevant biased Poincaré nondegeneracy conditions.

## 5. Acceptance status

- [x] Exact rational straight-line embedding of the abstract Q6 graph in R3 (existing audit).
- [x] Connected graph and genus calculation: \(\beta_1=129\) (follows from the certified graph counts; must be asserted in the generator).
- [ ] Exact rational polyhedral regular-neighborhood construction.
- [ ] Relative triangulation of H with Q6 as a subcomplex.
- [ ] Simplicial double and complete vertex/edge-link certification.
- [ ] Geometric hereditary/octavian railway.
- [ ] Dimension-four Artinian/socle, \(\ell^2\), and biased Poincaré certificates.

**No full Q6 application of Theorem 9.2 is claimed.**


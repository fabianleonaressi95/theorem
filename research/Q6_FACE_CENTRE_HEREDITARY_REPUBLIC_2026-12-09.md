# Q6 face-centre republic: explicit hereditary ordering

**Status: PASS — simplicial republic, exact global degree-one gates, and all local link H0 gates. The codimension-zero railway U remains to be constructed.**

## 1. Preserve the cubical Q6 core while making a simplicial 2-complex

For each of the 240 square faces of the 6-cube, add one new face-centre vertex and cone the square boundary 4-cycle to it. Do not add any edge between two original cube vertices beyond the 192 Q6 edges. The resulting simplicial 2-complex \(\Gamma\) has
\[
f(\Gamma)=(304,1152,960),\qquad
\chi(\Gamma)=304-1152+960=112.
\]
Each square is a disk subdivided into four triangles, so \(|\Gamma|\) is the original cubical 2-skeleton. The induced subcomplex on the original 64 vertices is exactly the Q6 graph: 64 vertices and 192 edges, with no added core-core edges.

## 2. One global order, not 64 unrelated local orders

Start with the binary-reflected Gray order \(g(t)=t\oplus(t\gg1)\) on the 64 core vertices. A direct finite check shows that, on every square, the first two Gray-ranked corners are adjacent and the last two are adjacent.

For each square-centre vertex \(c_F\), insert it in the global order strictly between the second and third Gray-ranked corners of that square. If several centres occupy the same gap, order them by the fixed square enumeration (coordinate pair, then fixed bits). This gives one explicit order of all 304 vertices.

The construction has two useful consequences.

### 2.1 Links of original cube vertices

For an original vertex \(v\), its link in \(\Gamma\) is the subdivision of \(K_6\): the six coordinate neighbours are the six branch vertices, and each of the 15 square centres subdivides the edge corresponding to one pair of coordinate directions.

For every square through \(v\), its centre is inserted between the two other corners adjacent to \(v\). Thus every degree-two subdivision vertex has an earlier and a later neighbour in the induced link order. Every non-extreme coordinate-neighbour vertex also has an earlier and a later link neighbour, because it is joined through a square centre to every other coordinate direction. The first and last link vertices are the two endpoints of an st-ordering.

### 2.2 Links of square-centre vertices

The link of a square centre is the 4-cycle of its square's corners. The Gray order places the first two corners adjacent and the last two adjacent. Hence the induced order is an st-ordering of that 4-cycle.

It follows that every initial segment and every terminal segment in every vertex link is connected. The executable audit checks all 304 links and all
\[
64(21-1)+240(4-1)=2000
\]
proper link cuts directly.

## 3. Global degree-one gate

For every cut in the 304-vertex order, the selected original cube vertices form a Gray prefix, and the unselected original vertices form the complementary Gray suffix. The exact cubical chain audit computes
\[
\beta_1(Q_6^{(2)}[S])=
|E(S)|-|S|+1-\operatorname{rank}_{\mathbb Q}D_2(S)=0
\]
for every nonempty proper Gray prefix/suffix (with the empty and full cases handled separately).

Why do the added face-centre vertices not create first homology? In each square, the centre is inserted between the second and third corner. Therefore, at any global cut, the selected corners of that square form a path in its boundary 4-cycle, unless all four corners have been selected. A selected centre cones that path to a disk; if all four corners are selected, it cones the full cycle and fills the square. Attaching a disk along a path creates no H1, while attaching the full disk can only kill H1. Thus the induced simplicial prefix/suffix complexes also have \(H_1(-;\mathbb Q)=0\).

The script computes all 126 core ranks exactly over \(\mathbb Q\), verifies the local fan pattern at all 303 global cuts, and checks every local link cut.

## 4. Ambient S6 and the correct manifold version of the railway

The ambient manifold is the double of a coherently triangulated cubical 6-ball. Extend the face-centred square triangulation to every higher-dimensional cube face recursively: once the boundary of a face is triangulated, cone it to a new interior face-centre. Cone the resulting triangulated \(S^5=\partial[0,1]^6\) to two distinct interior points to form the two 6-balls and double them along their common boundary. This gives a combinatorial \(S^6\) containing \(\Gamma\) as a subcomplex of the equatorial \(S^5\).

**Important correction to the earlier bridge:** in §9.3 for Theorem 9.2, the railway \(U\) is codimension zero in the ambient manifold \(M\), not a 5-dimensional hypersurface. The hypersurface formulation belongs to the sphere argument in §7.1. Here \(M=S^6\), \(d=7\), \(k=3\), and \(\dim\Gamma=2\).

## 5. Exact status

**Passed:**
- a simplicial 2-dimensional republic homeomorphic to the cubical Q6 tabula;
- the original 64-vertex Q6 graph remains induced;
- one global order of all 304 republic vertices;
- all 2,000 local link prefix/suffix connectivity cuts;
- all 303 global prefix/suffix degree-one gates, reduced to exact rational cubical boundary ranks plus the path-cone lemma.

**Still open:**
- construct a single codimension-zero PL submanifold \(U\subset S^6\) and a compatible triangulation for which the star-union identity in Condition (1) holds for every prefix;
- realize Conditions (2) and (3), including the hereditary link-neighbourhoods as PL manifolds;
- the degree-three envelope identity \(\mathcal A^3(U)=\mathcal A^3(\Gamma)\) remains unproved, but it is Condition (4) for a full railway, not one of the conditions listed in the §9.3 métro definition. It is therefore an optional stronger certificate, not a blocker for the métro gate itself.
- compute the actual inclusions in (5′)–(6′) for \(N_W U\) and its complement. The core H1 audit is the necessary gate, not a substitute for these maps.

No complete railway or Theorem 9.2 proof is claimed.

# Exact degree-one screen for the simplicial Q6 republic

**Status: PASS for all induced core prefixes and suffixes; not a full §9.3 railway certificate.**

## 1. Simplicial republic and ambient sphere

Let \(C=[0,1]^6\). Triangulate each square face of its cubical 2-skeleton by the compatible Freudenthal diagonal from its lower corner to its upper corner. The resulting simplicial complex \(\Gamma\) has
\[
f(\Gamma)=(64,432,480).
\]
It is a genuine simplicial 2-complex with the 64 Q6 vertices and is a subcomplex of the compatible triangulation of the cube boundary.

A compatible triangulation of the full 6-cube is obtained by triangulating each boundary 5-face by its Freudenthal staircase triangulation and coning the resulting boundary triangulation to one interior point. Doubling this triangulated 6-ball along its boundary, with distinct interior cone points on the two sides, gives a combinatorial 6-sphere \(M\cong S^6\). The republic \(\Gamma\) lies in the common equatorial copy of the triangulated cube boundary.

Thus the target pair has the correct dimensions for Theorem 9.2: \(M\) is a triangulated rational 6-manifold, so \(d=7\), and \(\dim\Gamma=2\). For the degree \(k=3\) railway, \(\dim\Gamma=k-1\) and \(k\le d/2\).

## 2. Vertex order and exact homology computation

Order the 64 vertices by binary-reflected Gray code
\[
g(t)=t\oplus(t\!\gg\!1),\qquad 0\leq t<64.
\]
For each proper nonempty prefix \(W_r=\{g(0),\ldots,g(r-1)\}\) and suffix \(X_r=V(Q_6)\setminus W_r\), take the induced simplicial subcomplexes \(\Gamma[W_r]\) and \(\Gamma[X_r]\).

The audit constructs the exact simplicial boundary matrix
\[
D_2:C_2(\Gamma[S];\mathbb Q)\longrightarrow C_1(\Gamma[S];\mathbb Q)
\]
for every one of the 126 induced complexes. Ranks are computed over \(\mathbb Q\) by exact domain-matrix elimination. Since all prefixes and suffixes are connected,
\[
\beta_1(\Gamma[S])=|E(S)|-|V(S)|+1-\operatorname{rank}_{\mathbb Q}D_2.
\]

**Result:** all 63 prefixes and all 63 suffixes are connected and have \(\beta_1=0\). In the symmetric 32/32 cut, each side has 32 vertices, 160 edges, 160 triangles, and \(\operatorname{rank}_{\mathbb Q}D_2=129\), hence \(\beta_1=0\).

The executable audit is in `scripts/audits/q6_gray_prefix_suffix_h1.py`, with regression tests and a dedicated GitHub Actions workflow.

## 3. Relation to Adiprasito's railway construction

For the Q6 application, set \(d=7\) and \(k=3\). Adiprasito's Proposition 7.1 starts with a \((k-1)\)-dimensional republic \(\Gamma\), chooses an order that is \((k-2)\)-acyclic, and enlarges it to a tabula \(\Delta\) whose deletions of initial vertex sets retain the required acyclicity. Here \(k-2=1\). The exact audit verifies the rational degree-one acyclicity of every Gray prefix and suffix of the simplicial republic itself. Since adding 2-faces cannot create first homology, this is a compatible starting point for the tabula-extension step.

The construction still has to produce the actual hereditary railway hypersurface and its repaired vertex-link pieces. In particular, this audit does not certify:
- Conditions (1)-(3), including regular-neighbourhood and hereditary link requirements;
- the degree-three envelope identity \(\mathcal A^3(U)=\mathcal A^3(\Delta)\);
- the manifold-adapted maps (5′)-(6′) for the actual railway pieces in the double \(S^6\).

This is therefore a real necessary-condition gate passed on the correct simplicial republic, not a claim that Theorem 9.2 has been proved.

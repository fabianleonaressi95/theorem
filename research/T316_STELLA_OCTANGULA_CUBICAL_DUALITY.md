# T316 — Stella octangula and the cubical boundary duality

## Exact local model

Use the cube \(C=[-1,1]^3\). Its vertices split by sign product:
\[
V_+=\{(x,y,z)\in\{\pm1\}^3:xyz=1\},\qquad
V_-=\{(x,y,z)\in\{\pm1\}^3:xyz=-1\}.
\]
Each set is the vertex set of a regular tetrahedron. The two tetrahedra are the two parity classes of the cube.

## The central octahedron is the exact intersection

The tetrahedron with sign product \(+1\) is described by
\[
s\cdot X\ge -1\quad(s\in\{\pm1\}^3,\ s_1s_2s_3=1),
\]
and the other tetrahedron by the same four inequalities for sign product \(-1\). Their intersection is therefore
\[
s\cdot X\ge-1\quad\text{for all }s\in\{\pm1\}^3,
\]
which is equivalent to
\[
\boxed{|X_1|+|X_2|+|X_3|\le1.}
\]
This is the regular octahedron with vertices \(\pm e_1,\pm e_2,\pm e_3\). Those six vertices are exactly the six face centres of the cube.

## Face-poset duality

The incidence correspondence is exact:

| Cube boundary | Central octahedron |
|---|---|
| 6 square faces | 6 vertices |
| 12 cube edges | 12 octahedron edges |
| 8 cube vertices | 8 triangular faces |

A cube edge is the intersection of two cube faces; the corresponding octahedron edge joins their face centres. A cube vertex is incident to three cube faces; the corresponding octahedron triangle is the triangle on those three face centres. The script verifies all 6, 12, and 8 incidences explicitly.

There is a second correspondence with the two tetrahedra:
- Each tetrahedron has 6 edges.
- Each tetrahedron edge is a diagonal of exactly one cube square face.
- Each square face contains one diagonal from each tetrahedron.
- The midpoint of either tetrahedron diagonal is the centre of that square face, hence a vertex of the central octahedron.

The 12 cube edges join one \(V_+\) vertex to one \(V_-\) vertex. Of the 16 cross-pairs between the tetrahedra, 12 are cube edges and 4 are opposite body diagonals. This is the bipartite graph \(K_{4,4}\) with a perfect matching removed.

## Exact volume identities

For side length 2:
\[
V_C=8,\qquad V_T=\frac83,\qquad V_O=\frac43.
\]
Thus
\[
\frac{V_T}{V_C}=\frac13,\qquad
\frac{V_O}{V_C}=\frac16,
\]
and the union (stella octangula) has
\[
V_{T_+ \cup T_-}=2\frac83-\frac43=4=\frac12V_C.
\]

For a cube of side \(a\), scale these identities by \(a^3/8\):
\[
V_T=\frac{a^3}{3},\quad V_O=\frac{a^3}{6},\quad
V_{T_+\cup T_-}=\frac{a^3}{2}.
\]

## Relation to Q6 and scope

For a three-bit factor \(\mathbb F_2^3\), map a bit vector \(u\) to the cube vertex
\[
X(u)=((-1)^{u_1},(-1)^{u_2},(-1)^{u_3}).
\]
Then the parity split of \(u\) is precisely the \(V_+/V_-\) tetrahedral split. The four points of one parity class form a tetrahedron; the other four form its complement. In the product \(Q_6=\mathbb F_2^3\times\mathbb F_2^3\), the 49 mixed states are still ordered pairs of nonzero vectors. The local octahedral/cubical duality is exact in each factor, but this does **not** make the 49 mixed states Euclidean points of one stella octangula, nor does it by itself prove a chain-complex equivalence or a new boundary identity in Q6.

The existing Q6 boundary-squared audits are not duplicated here. This PR adds the missing local geometric incidence certificate.

## Reproducibility

    python scripts/audits/t316_stella_octangula_cubical_duality.py
    python -m unittest discover -s tests -p 'test_t316_stella_octangula_cubical_duality.py' -v

All calculations use exact integers and rational numbers; no external dependency and no Lean.

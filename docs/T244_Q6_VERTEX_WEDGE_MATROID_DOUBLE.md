# T244 — Vertex-wedge PL double of the cubical 2-skeleton Q6 and its cellular matroid

**Status:** EXACT_CERTIFICATE for the finite chain/matroid and barycentric f-vector calculations; PROVED for the topological pushout and its homology using the stated input theorem; OPEN for the full toric/nested-set realization as a geometric model of the PL polyhedron.

**Frozen choices**
- Interface: exactly the 64 vertices (0-cells), no edges or squares are identified.
- Matroid: the rational column matroid of the integral square-boundary matrix.
- Geometry: factorwise maximal nested-set fans of the two connected matroid factors.

## 1. Input complex and conventions

Let K = Q6^(2) be the 2-skeleton of the 6-dimensional cube, regarded first as a regular cubical CW complex. Its cells are indexed by (v,I), where v is a six-bit vector, I is a subset of coordinate directions, and v_i=0 for every i in I. The cell counts are

\[
(f_0,f_1,f_2)(K)=(64,192,240).
\]

The repository's canonical matrices use increasing binary vertex labels and increasing coordinate subsets. D0 has shape 192 x 64, D1 has shape 240 x 192, and D2 has shape 160 x 240. The square boundary map is

\[
B_2=\partial_2=D_1^{\mathsf T}:\mathbb Z^{240}\longrightarrow\mathbb Z^{192}.
\]

This distinction matters: D1 is the cochain coboundary matrix, while the column matroid below is represented by D1.T.

## 2. The vertex-only pushout

Take two labelled copies K+ and K-. Identify corresponding 0-cells and make no other identifications:

\[
W_{64}(K)=K_+\cup_{V(K)}K_-.
\]

This is a regular-CW pushout, not an abstract simplicial-complex pushout before subdivision: two distinct 1-cells can have the same pair of endpoints, and an abstract simplicial complex cannot retain both as the same 1-simplex.

Use the barycentric subdivision of the regular-CW face poset. A vertex of sd(K) is a nonempty cell of K; a simplex is a strictly increasing chain of cells. Since only 0-cells are shared, the two barycentric subdivisions intersect in exactly the 64 vertices corresponding to the original 0-cells. Thus

\[
\operatorname{sd}(K_+)\cap\operatorname{sd}(K_-)=V(K),
\]

and their union is an honest finite simplicial complex. This gives a PL polyhedron representing the selected pushout while preserving each half as a subdivided subcomplex.

### Exact f-vector

For one half, the barycentric subdivision has:
- vertices: 64+192+240 = 496;
- edges: cell chains of types 0<1, 0<2, 1<2, hence 2*192 + 4*240 + 4*240 = 2304;
- triangles: chains 0<1<2, hence 8*240 = 1920.

After gluing only the 64 original vertices:

\[
\boxed{f(\operatorname{sd}W_{64}(K))=(928,4608,3840)},
\qquad \chi=928-4608+3840=160.
\]

## 3. Topological invariants of the pushout

The 2-skeleton of a contractible cubical 6-cube is simply connected: attaching cells of dimension at least three does not change the fundamental group, and the full cube is contractible. Its integral homology is

\[
H_0(K;\mathbb Z)=\mathbb Z,\quad H_1(K;\mathbb Z)=0,
\quad H_2(K;\mathbb Z)=\mathbb Z^{111}.
\]

Apply Mayer–Vietoris to K+ union K- with intersection the 64-point set. The map

\[
H_0(V(K))=\mathbb Z^{64}\longrightarrow
H_0(K_+)\oplus H_0(K_-)=\mathbb Z^2
\]

has kernel of rank 63. Consequently

\[
H_1(W_{64}(K);\mathbb Z)=\mathbb Z^{63},\qquad
H_2(W_{64}(K);\mathbb Z)=\mathbb Z^{222}.
\]

Equivalently, van Kampen gives a free fundamental group of rank 63. The Betti vector is (1,63,222), agreeing with the Euler characteristic 160. In particular, this vertex-wedge double is not simply connected and is not a closed manifold.

## 4. Cellular matroid of one half

Define

\[
M_2(K)=M_{\mathbb Q}(B_2),
\]

with 240 ground-set elements, one for each square. Its rank function is

\[
r(S)=\operatorname{rank}_{\mathbb Q}(B_2[:,S]).
\]

The exact matrix audit gives

\[
\operatorname{rank}_{\mathbb Q}(B_2)=129,
\qquad |E|-r=240-129=111.
\]

The rank also follows from rank(D0)=63, D1 D0=0, and exactness at C^1 for the 2-skeleton: im(D1^T)=ker(D0^T), so rank(B2)=192-63=129.

### Connectedness certificate

Each of the 160 cubical 3-cells has a boundary consisting of six square faces. Its row in D2 gives a dependence among the corresponding six columns of B2. The audit checks, for every 3-cube:

1. exactly six nonzero coefficients, all integral;
2. the six columns have rank five;
3. each of the six five-column subfamilies has rank five.

Thus each 3-cube boundary is a six-element circuit. The graph on the 240 square elements in which two elements are adjacent when they occur in one of these circuits has one connected component. Since circuit adjacency connects elements within a matroid component, this proves that M2(K) is connected. The certificate records 160 circuit witnesses and 960 exact minimality checks.

## 5. The doubled cellular matroid

The interface contains no 1-cells or 2-cells. Therefore the 1-cell and 2-cell chain groups split as direct sums:

\[
C_1(W_{64}(K))=C_1(K_+)\oplus C_1(K_-),\quad
C_2(W_{64}(K))=C_2(K_+)\oplus C_2(K_-).
\]

With the inherited orientations, the doubled boundary matrix is block diagonal:

\[
B_2(W_{64}(K))=B_2(K)\oplus B_2(K),
\]

of shape 384 x 480. Hence

\[
\boxed{M_2(W_{64}(K))=M_2(K)\oplus M_2(K)},
\]

with 480 elements, rank 258, nullity 222 and exactly two connected components. Each half is a restriction isomorphic to the original matroid; no square or edge element is identified across the interface.

## 6. Nested-set and Chow construction — factorwise statement

Because M2(K) is connected and loopless, its proper nonempty flat lattice is a connected geometric lattice. Let G_max be its maximal building set, consisting of all nonzero proper flats. The associated maximal nested-set fan is the fine nested-set refinement of the Bergman fan. For the doubled matroid, use the product of the two factor fans:

\[
\Sigma_D=\Sigma_{\mathcal G_{\max}}(M_2(K))
\times
\Sigma_{\mathcal G_{\max}}(M_2(K)).
\]

Each factor has dimension 129-1=128; the product fan has dimension 256. At the level of matroid Chow algebras, the factorwise object is

\[
A_D^\bullet=A^\bullet(M_2(K))\otimes_{\mathbb Q}
A^\bullet(M_2(K)),
\]

with top degree 128+128=256. AHK supplies Poincaré duality, Hard Lefschetz and Hodge–Riemann for each connected factor; the product carries the corresponding product Lefschetz structure.

**Logical boundary:** this defines the nested-set/Chow geometry factorwise. The present finite certificate does not enumerate the flat lattice, construct the fan rays/cones explicitly, certify a projective completion, or prove that the toric variety is PL-homeomorphic to sd(W64(K)). The nested-set toric model is a matroidal geometric realization associated to the two factors, not an asserted embedding of the PL double itself. A comparison map between these objects remains an explicit next theorem.

## 7. Exact certificate and reproducibility

Run:

    python scripts/audits/q6_vertex_wedge_matroid_double.py
    python -m unittest discover -s tests -p 'test_q6_vertex_wedge_matroid_double.py'

The script imports the repository's canonical generator scripts/generate_q6_adiprasito_matrices.py, performs exact SymPy arithmetic over ZZ/QQ, and writes:

    data/q6_vertex_wedge_matroid_double_certificate.json

The certificate includes matrix shapes and SHA-256 digests, chain identities, exact ranks, all 960 circuit-minimality checks, circuit-graph connectivity, the PL barycentric f-vector, the topological Betti vector and the direct-sum matroid dimensions.

## 8. Theorem status

- **PROVED (topological):** the vertex-only regular-CW pushout has the stated Mayer–Vietoris homology and free fundamental group.
- **EXACT_CERTIFICATE:** the cubical chain identities, rational ranks, connectedness of M2(K), 160 circuit witnesses, 960 minimality checks, direct-sum dimensions and barycentric f-vector.
- **PROVED (PL):** barycentric subdivision of the regular-CW pushout is a finite simplicial complex, with the two subdivided halves intersecting exactly in the 64 shared vertices.
- **CONDITIONAL / OPEN:** the nested-set toric construction is specified factorwise; its explicit fan, toric variety, and comparison with the PL polyhedron remain to be constructed and checked.
- **OPEN:** any identification with the Adiprasito métro algebra or transfer to a separate manifold/railway target.

## References

- Adiprasito, Huh, Katz, *Hodge Theory for Combinatorial Geometries*, Ann. of Math. 188 (2018), 381–452, https://annals.math.princeton.edu/2018/188-2/p04.
- Feichtner, Yuzvinsky, *Chow Rings of Toric Varieties Defined by Atomic Lattices*, Invent. Math. 155 (2004), 515–536, https://doi.org/10.1007/s00222-003-0327-6.
- Feichtner, Sturmfels, *Matroid Polytopes, Nested Sets and Bergman Fans*, Port. Math. 62 (2005), 437–468, https://arxiv.org/abs/math/0411260.
- Duval, Klivans, Martin, *Cuts and Flows of Cell Complexes*, J. Algebraic Combin. 41 (2015), 969–999, https://doi.org/10.1007/s10801-014-0546-0.

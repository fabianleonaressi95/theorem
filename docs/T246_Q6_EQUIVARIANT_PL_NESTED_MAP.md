# T246 — Equivariant PL comparison map from the Q6 vertex-wedge double to the nested-set fan

**Status:** PROVED for the incidence-closure map and its sheet equivariance; EXACT_CERTIFICATE for all 496 cell closures and all 1,920 full flags; PROVED that no equivariant PL homeomorphism identifies the 2-dimensional PL double with the 256-dimensional product-fan support; OPEN for injectivity, embedding, image-subcomplex status, and a Chow-ring morphism.

## 1. Objects

Let K=Q6^(2). The PL double is the barycentric subdivision of the regular-CW pushout K+ union over its 64 vertices with K-. Its simplicial dimension is 2 and its f-vector is (928,4608,3840).

Let B2=D1 transpose in Z^(192x240), and M be its rational column matroid of rank 129. Let Sigma be the maximal nested-set fan of M, with Bergman support dimension 128. The target is |Sigma| x |Sigma|, of dimension 256, with factor exchange.

For a proper flat F, write u_F for its indicator vector modulo the all-ones vector.

## 2. Incidence-to-flat assignment

For every nonempty cell c of K, define S(c) to be the set of square 2-cells containing c, and put F(c)=cl_M(S(c)), where closure is computed by exact rational rank preservation.

The cubical incidence structure gives |S(v)|=15, |S(e)|=5, and |S(q)|=1. The audit checks for all 496 cells that S(c) is independent and computes its exact closure F(c). It does not assume S(c)=F(c): a closure may strictly enlarge the incidence set. The resulting flats are proper, with ranks respectively 15, 5 and 1.

If c is a face of c', then S(c') is contained in S(c). Monotonicity of matroid closure gives F(c') contained in F(c). The ranks are distinct, so every strict cell chain maps to a strict chain of proper flats, hence to a nested set for the maximal building set.

## 3. The sheet-equivariant PL map

The barycentric subdivision has a vertex for each nonempty cell in each half. Its 64 shared vertices are original 0-cells. Define the map on barycentric vertices by

- shared vertex v: (u_F(v),u_F(v));
- nonshared cell c in the plus half: (u_F(c),0);
- nonshared cell c in the minus half: (0,u_F(c)).

Extend affinely over each barycentric simplex.

For a chain v<e<q in the plus half, the images lie in the product cone

cone(u_F(v),u_F(e),u_F(q)) times cone(u_F(v)).
This is a cone because F(q) is strictly contained in F(e), which is strictly contained in F(v). The minus case is symmetric. Chains of length one or two lie in faces of these cones. Therefore the affine extensions define a continuous PL map into the product fan support.

The map is equivariant:
Psi composed with the PL sheet exchange equals the fan factor exchange composed with Psi. Shared vertices map to diagonal points; nonshared cells exchange their two factor placements.

Injectivity, embedding and homeomorphism are not claimed.

## 4. Obstruction to equivariant PL equivalence

The PL double has dimension 2, while the product fan support has dimension 256, so they cannot be PL-homeomorphic.

There is also a fixed-locus obstruction. Sheet exchange on the PL double fixes exactly the 64 shared vertices, a zero-dimensional set. Factor exchange on |Sigma| x |Sigma| fixes the diagonal copy of |Sigma|, of dimension 128. An equivariant homeomorphism would induce a homeomorphism of fixed sets, which is impossible.

Thus no equivariant PL homeomorphism identifies these two spaces. This does not exclude the comparison map, an embedding into a lower-dimensional subcomplex, or a different geometric target.

## 5. Exact certificate and reproducibility

Run:

    python scripts/audits/q6_equivariant_pl_nested_map.py
    python -m unittest discover -s tests -p 'test_q6_equivariant_pl_nested_map.py'

The audit reconstructs the canonical cubical cells and B2, computes all 496 closures exactly over Q, checks all 384 vertex-edge incidences and all 1,920 full chains v<e<q. It also invokes the T244 and T245 audits and cross-checks the f-vector and fan dimensions. The generated JSON is data/q6_equivariant_pl_nested_map_certificate.json; CI uploads it as an artifact.

## 6. Status ledger

- PROVED: incidence closure is order-reversing.
- EXACT_CERTIFICATE: all 496 incidence closures are proper flats, ranks 15/5/1, 384 vertex-edge incidences and 1,920 full flags.
- PROVED: the affine extension is a continuous sheet-equivariant PL map into the product fan support.
- PROVED: no equivariant PL homeomorphism exists, by total and fixed-set dimension obstructions.
- OPEN: injectivity and embedding of Psi.
- OPEN: whether the image becomes a subcomplex under compatible subdivisions.
- OPEN: a natural morphism to the Chow ring.
- OPEN: identification with Adiprasito's metro/railway algebra.

## References

- Adiprasito, Huh, Katz, Hodge Theory for Combinatorial Geometries, Annals of Mathematics 188 (2018), 381–452.
- Feichtner, Yuzvinsky, Chow Rings of Toric Varieties Defined by Atomic Lattices, Inventiones Mathematicae 155 (2004), 515–536.
- Feichtner, Sturmfels, Matroid Polytopes, Nested Sets and Bergman Fans, Portugaliae Mathematica 62 (2005), 437–468.

# T247 — PL embedding of the Q6 double and the Chow-transfer obstruction

**Scope:** T247 upgrades the T246 comparison map from a continuous equivariant PL map to an embedding, conditional on the exact finite audit passing. It also isolates the obstruction to a faithful Chow transfer.

## 1. Distinct flat rays

For each cell c of Q6^(2), let S(c) be the set of square 2-cells containing c. T246 computes the matroid closure over Q, F(c)=cl_M(S(c)), and verifies F(c)=S(c) as sets (without relying on list order). Thus each incidence set is itself a flat, of rank 15 for vertices, 5 for edges and 1 for squares.

T247 checks that the 496 closure flats F(c) are pairwise distinct; T246 independently certifies that these equal the incidence sets S(c). Thus the 64 shared vertices, 192 edges and 240 squares determine distinct rays in the maximal nested-set fan. Every full flag v<e<q gives a strict chain F(q)<F(e)<F(v). The four strata F(q), F(e) minus F(q), F(v) minus F(e), and E minus F(v) are all nonempty. Their indicator vectors prove that the three nested-set ray generators are linearly independent modulo the all-ones vector.

## 2. Injectivity on one sheet

For a plus-sheet simplex corresponding to v<e<q, its affine image has coordinates
x = a_v u_F(v) + a_e u_F(e) + a_q u_F(q),
y = a_v u_F(v),
where coefficients are nonnegative and sum to one.

If a_v is positive, the second coordinate identifies the unique vertex ray because the 64 vertex flats are distinct. The fan property and simpliciality then give unique coordinates in the first-factor cone. If a_v is zero, the image lies in the edge-square face, where the same fan-intersection argument applies. Thus the map is injective on the plus half. The minus half is symmetric.

## 3. Intersection of the two sheets

A plus image has second coordinate on a single vertex ray, while a minus image has first coordinate on a single vertex ray. If a point belongs to both images, the fan property forces those rays to coincide. Since vertex, edge and square flats have distinct ranks, neither can be confused with a lower-dimensional cell ray. The remaining coordinate equations force all edge and square coefficients to vanish. Hence the intersection consists exactly of the 64 shared diagonal vertex images.

Consequently the two sheet embeddings glue along precisely the original vertex set. The global map is injective. Since the domain is compact and the target is Hausdorff, it is a topological embedding; because it is affine on each simplex, it is a PL embedding.

Its image is a finite embedded simplicial complex, with each simplex contained in a cone of the product nested-set fan. It need not be a subcomplex of the original fan without subdivision. A common polyhedral subdivision of the finite image complex and the finite fan makes it a subcomplex.

## 4. Chow algebra: what transfers and what cannot

The product Chow algebra A(M) tensor A(M) has top degree 256. The PL double is 2-dimensional, so H^k(W64(Q6);Q)=0 for k>2.

Under the standard degree-doubling convention for divisor classes, a graded map sends Chow degree k to cohomological degree 2k. Degree 2 therefore maps to H^4, which is zero. But the product Chow algebra has nonzero degree 2: it is generated in degree 1 and has nonzero top degree 256, so a nonzero top-degree monomial has a nonzero degree-2 prefix. Therefore every such graded homomorphism has a nontrivial kernel.

This rules out an injective degree-doubling Chow-to-PL-cohomology transfer and, a fortiori, a Poincare-duality-preserving isomorphism. It does not rule out noninjective ring maps, maps to a different target, or a correspondence in a larger ambient geometric model. No canonical ring homomorphism is asserted in T247.

## 5. Reproducibility

Run:
    python scripts/audits/q6_pl_embedding_image_chow.py
    python -m unittest discover -s tests -p 'test_q6_pl_embedding_image_chow.py'

The audit first runs T246, then checks pairwise distinctness of all 496 closure flats and all 1,920 full flags in the closure poset. The JSON certificate is generated at data/q6_pl_embedding_image_chow_certificate.json and uploaded by CI.

## 6. Status ledger

- EXACT_CERTIFICATE: 496 distinct closure flats, 1,920 strict flags and four nonempty strata.
- PROVED: injectivity and PL embedding, from the exact distinct-ray certificate and the simplicial fan intersection property.
- PROVED: the two sheet images meet exactly at the 64 shared vertices.
- PROVED OBSTRUCTION: no injective degree-doubling graded ring homomorphism from the product Chow algebra to the PL cohomology of the 2-complex.
- OPEN: explicit list of all fan cones cut by the image and the resulting common subdivision.
- OPEN: any canonical noninjective Chow-to-PL ring homomorphism.
- OPEN: a Poincare-duality-preserving transfer into a higher-dimensional target.

## References

- Adiprasito, Huh, Katz, Hodge Theory for Combinatorial Geometries, Annals of Mathematics 188 (2018), 381–452.
- Feichtner, Yuzvinsky, Chow Rings of Toric Varieties Defined by Atomic Lattices, Inventiones Mathematicae 155 (2004), 515–536.
- Feichtner, Sturmfels, Matroid Polytopes, Nested Sets and Bergman Fans, Portugaliae Mathematica 62 (2005), 437–468.

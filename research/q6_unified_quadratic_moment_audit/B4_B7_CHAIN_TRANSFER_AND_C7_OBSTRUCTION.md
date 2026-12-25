# B4 -> B7: exact simplicial chain transfer and the C7 obstruction

**Status:** EXACT_CERTIFICATE for the integral chain-map identities and rational injectivity; THEOREM for the natural C7-action obstruction; OPEN for a non-natural auxiliary representation or a different spectral transfer.

## 1. Canonical combinatorial transfer

Write the vertices of the square bipyramid B4 as apices N,S and equatorial vertices v0,v1,v2,v3. Split the three consecutive equatorial edges
(v0,v1), (v1,v2), (v2,v3), inserting w0,w1,w2. The resulting equatorial order is

v0,w0,v1,w1,v2,w2,v3,

which is the 7-cycle of B7. This is a sequence of three stellar edge subdivisions. The f-vectors are

f(B4)=(6,12,8),   f(B7)=(9,21,14).

## 2. Chain maps

Use oriented simplicial chain groups over Z. Define T0:C0(B4)->C0(B7) by inclusion of the six old vertices. Define T1:C1(B4)->C1(B7) by sending each split equatorial edge to its oriented two-edge path, and every other old edge to its corresponding edge. Define T2:C2(B4)->C2(B7) by sending each split triangle to the sum of its two oriented subtriangles, and every other triangle to its corresponding triangle.

With boundary maps d_q, the exact identities are

d1(B7) T1 = T0 d1(B4),
d2(B7) T2 = T1 d2(B4).

The accompanying standard-library script constructs all matrices and checks both identities entry-by-entry over Z. Exact rational elimination gives

rank_Q(T0)=6, rank_Q(T1)=12, rank_Q(T2)=8.

Thus this is an injective chain map in each degree. It is the usual subdivision chain map: internal edges cancel in the boundary of the subdivided 2-chain, while the old boundary is reproduced. Subdivision maps induce the expected homology maps; this is standard simplicial homology, not a new homology theory.

## 3. What is preserved, and what is not

The map is a combinatorial chain transfer. It proves that the old triangulated sphere is represented inside the refined chain complex and that the fundamental 2-cycle is subdivided consistently. It does not preserve the ordinary graph adjacency spectrum, Euclidean edge lengths, or a regular heptagonal metric. Those are different structures.

The chain transfer also does not produce a C7 action on B4. The full simplicial automorphism group of the square bipyramid (the octahedron) has order 48. Since 7 does not divide 48, there is no nontrivial homomorphism C7 -> Aut(B4); the only simplicial C7 action on B4 is trivial.

Consequently, if the source chain groups carry this natural (trivial) C7 action and the target carries its usual cyclic action, every C7-equivariant chain map has image in the C7-fixed subspace. Its projection onto any nontrivial character space, in particular the k=1 Fourier mode, is zero. Therefore:

**NO-GO under the natural simplicial requirement:** the B4 -> B7 subdivision chain map cannot be C7-equivariant in a way that transports the nontrivial DH7/Fano k=1 mode.

This is not a no-go for every conceivable linear map. One could put an artificial C7 representation on the B4 chain groups, or enlarge the source by an auxiliary cyclic module, but then the representation is extra structure and is not induced by the B4 simplicial geometry.

## 4. Consequence for the sqrt(14) question

The exact sqrt(14) certificate in PR #1954 belongs to the product of two explicitly defined C7-circulant operators: the DH7 coefficient convolution and the Fano difference-set incidence operator. It cannot be said to descend from B4 by stellar subdivision, because B4 has no nontrivial natural C7 simplicial action and the selected k=1 component has no source under that action.

The defensible bridge is therefore:

B4 --(integral subdivision chain map)--> B7
B7 --(existing C7-equivariant signed incidence factorization)--> Heawood/Fano incidence
DH7 --(independent C7 Fourier operator)--> |lambda_1|^2=14.

The arrows are different mathematical constructions. A composite chain-level or spectral map linking the first and third arrows remains OPEN; it must introduce and justify additional cyclic representation data.

## 5. Literature context

- Stellar subdivision is a standard local refinement of a simplicial complex. The 2-sphere literature distinguishes stellar subdivisions from bistellar/Pachner flips; see the discussion of 2-dimensional bistellar moves in *Separation index of graphs and stacked 2-spheres*: https://www.sciencedirect.com/science/article/pii/S0097316515000886.
- Pachner's theorem states that triangulations of the same PL manifold are related by bistellar moves; it does not assert preservation of graph spectra. A recent accessible formulation is https://link.springer.com/article/10.1007/s41468-025-00221-z.
- The chain-map identity for simplicial subdivision is standard: the subdivided simplex is sent to the signed sum of its subsimplices, with internal faces cancelling. See Armstrong, *Basic Topology*, section 8.5: https://math.mit.edu/~hrm/palestine/armstrong-basic-topology.pdf.
- The chain homotopy equivalence of subdivision and the identity is also treated in Hatcher's *Algebraic Topology*, section on subdivision and small chains: https://deicyde.github.io/hatcher-at/roadmap/homology/simplicial-and-singular/relative-homology/small-chains-and-excision/index.html.

## 6. Reproducibility

Run:

    python3 scripts/audits/b4_b7_chain_transfer.py

Expected output begins with five PASS lines and then records the C7 no-go theorem and its scope. The script uses only the Python standard library and exact integer/rational arithmetic.

## 7. Epistemic labels

- **EXACT_CERTIFICATE:** f-vectors; both integral chain-map identities; ranks and injectivity of T0,T1,T2.
- **THEOREM:** no nontrivial C7 simplicial action on B4; no k=1 Fourier transfer through a C7-equivariant map from the natural B4 source module.
- **OPEN:** transfer after adding an explicitly justified auxiliary C7 module; a spectral/chain map connecting this subdivision with the DH7/Fano convolution.
- **NOT CLAIMED:** regular metric deformation induced by subdivision; isospectrality; a natural C7 symmetry of B4; geometric derivation of sqrt(14) from B4.

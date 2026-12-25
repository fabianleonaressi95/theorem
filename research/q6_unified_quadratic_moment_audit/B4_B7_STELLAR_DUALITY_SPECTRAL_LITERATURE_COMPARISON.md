# B4 -> B7: stellar edge subdivision, polar duality, and spectral comparison

**Date:** 2026-12-25  
**Status:** EXACT_COMBINATORIAL for the f-vectors and subdivision counts; EXACT_SPECTRAL_DERIVATION for the displayed adjacency spectrum; LITERATURE_COMPARISON for the cited framework; OPEN for a canonical transfer preserving the DH7/Fano mode.

## 1. Objects and f-vectors

Let B_n be the simplicial 2-sphere obtained as the suspension of the cycle C_n: two apices N,S are joined to every equatorial vertex, and the equatorial cycle is retained. For n >= 3,

- f_0(B_n) = n+2,
- f_1(B_n) = 3n,
- f_2(B_n) = 2n,
- f_0-f_1+f_2 = 2.

Thus B_4 has (V,E,F)=(6,12,8), while B_7 has (9,21,14).

## 2. The three-step edge-subdivision sequence

Choose an equatorial edge uv. Its two incident triangles are Nuv and Suv. Insert a new vertex w in the relative interior of uv, replace uv by uw and wv, and join w to N and S. The two incident triangles are each replaced by two triangles.

The local change is
(Delta V, Delta E, Delta F) = (1,3,2).
It preserves Euler characteristic. Repeating on three equatorial edges gives (3,9,6), hence the f-vector of B_7.

This is the standard stellar edge subdivision of a triangulated 2-manifold, not a new type of PL move. The stellar-subdivision literature describes edge split/weld and relates stellar exchanges to PL homeomorphism; Pachner's theorem concerns bistellar moves connecting triangulations of the same PL manifold. See:
- https://www.visgraf.impa.br/Data/RefBib/PS_PDF/sgp03/stellar.pdf
- https://www.sciencedirect.com/science/article/pii/S0097316515000886

**Metric caveat.** If w is placed on the old straight edge uv, the subdivision is geometrically valid as a triangulated surface but creates coplanar adjacent subfaces and collinear equatorial triples. It is not a strictly convex regular heptagonal bipyramid. To obtain the regular B_7 metric, the seven equatorial vertices must be repositioned on a regular heptagon; this is a subsequent metric deformation, not part of the stellar subdivision.

## 3. Polar/combinatorial dual

The polar dual of an n-gonal bipyramid is an n-gonal prism. Therefore B_4^* is the square prism/cube and B_7^* is the heptagonal prism. The dual f-vectors are:
- P_4: (V,E,F)=(8,12,6),
- P_7: (14,21,9).

The dual increment is (6,9,3). This follows by exchanging vertices and facets and preserving edge incidence under polyhedral duality. It does not identify D_4 and D_7 as nested symmetry groups, and does not provide a metric isometry between the two dual solids.

## 4. Adjacency spectrum: an exact obstruction to naive spectral conservation

Let A_n be the adjacency matrix of the 1-skeleton of B_n. The equatorial cycle contributes the nonconstant Fourier modes
2 cos(2 pi k/n), k=1,...,n-1.
The remaining three-dimensional subspace consists of equator-constant vectors and the two apex coordinates. The antisymmetric apex vector has eigenvalue 0; on the symmetric subspace the characteristic polynomial is lambda^2 - 2 lambda - 2n. Hence
Spec(A_n) = {1+sqrt(1+2n), 1-sqrt(1+2n), 0} union {2 cos(2 pi k/n): 1<=k<=n-1},
with multiplicities understood.

For B_4 this is {4, -2, -2, 0, 0, 0}. For B_7 it is {1+sqrt(15), 1-sqrt(15), 0} together with the six nonconstant heptagonal-cycle modes. The spectra are not equal. In particular, the three edge subdivisions do not preserve the adjacency spectrum, and no isospectral identification B_4 -> B_7 is available from the combinatorial move alone.

The cycle eigenvalue formula is standard Fourier diagonalization of a circulant adjacency matrix; see https://aeb.win.tue.nl/2WF02/easyspectra.pdf and https://www.math.auckland.ac.nz/~waldron/Preprints/G-matrices/g-matrices.pdf.

This does **not** rule out a different transfer operator, a compression, a quotient, or a selected-mode intertwiner. Those require an explicit map and a separately stated inner product.

## 5. Relation to the existing Fano–Heawood and DH7 certificates

The repository already contains an exact C7-equivariant, non-invertible factorization
B_face-edge V = R_Fano-Heawood
with rank(V)=13, and an exact rank obstruction:
rank(R_Fano-Heawood)=13, rank(B_face-edge)=14.
Thus no invertible left/right changes of basis can identify these incidence operators, while the displayed signed non-invertible factorization does exist. See:
- research/fano_singer_oriented_incidence/C7_EQUIVARIANT_INCIDENCE_FACTORIZATION.md
- research/fano_singer_oriented_incidence/C7_LINEAR_INCIDENCE_RANK_OBSTRUCTION.md

Separately, PR #1954 defines a period-7 additive convolution operator A_DH7 and a cyclic Fano difference-set operator B_Fano=I+P+P^3. Their common Fourier mode gives |lambda_1(A_DH7 B_Fano)|^2=14, hence sqrt(14), for those explicitly defined cyclic operators. That certificate is not the adjacency spectrum of B_7 and is not automatically transported by the B_4 -> B_7 stellar subdivision.

Consequently, the correct research question is not "does subdivision preserve sqrt(14)?" (the ordinary bipyramid adjacency spectrum already shows that naive spectral preservation fails), but:
**Can one define a natural chain/face-edge transfer from the B_4 subdivision sequence to the C7-circulant Fano operator whose selected Fourier mode has squared norm 14?**
Such a map is OPEN. It must specify its source/target spaces, orientation conventions, inner products, and whether it is an intertwiner, quotient, or compression.

## 6. Jessen boundary

Jessen's orthogonal icosahedron is a separate 12-vertex, 30-edge, 20-face nonconvex polyhedron with dihedral angles 90 or 270 degrees. Its vertex coordinates and rigidity/flex properties are metric data, not consequences of the B_n stellar subdivision. The current quadratic-moment audit in this PR compares its centered tensor with the regular heptagonal bipyramid tensor, but a common equivariant realization remains OPEN.

References:
- B. Jessen, "Orthogonal Icosahedra", Nordisk Mat. Tidskr. 15 (1967), 90-96.
- https://mathworld.wolfram.com/JessensOrthogonalIcosahedron.html
- https://math.dartmouth.edu/~doyle/docs/rigidity-examples/

## 7. Epistemic status

- **EXACT_COMBINATORIAL:** f-vectors, Euler characteristic, local edge-subdivision increments, and dual prism f-vectors.
- **EXACT_SPECTRAL_DERIVATION:** adjacency spectrum of the abstract graph B_n and its B_4/B_7 specializations.
- **LITERATURE_STANDARD:** stellar edge subdivision, bistellar moves, circulant/Fourier diagonalization, and Jessen's orthogonal icosahedron data.
- **EXACT_CERTIFICATE (existing repository):** C7-equivariant signed factorization B V=R_F and rank obstruction 13 versus 14.
- **EXACT_CERTIFICATE (PR #1954):** the selected DH7/Fano cyclic Fourier mode has squared modulus 14.
- **OPEN:** a canonical transfer connecting the subdivision sequence to the selected DH7/Fano Fourier mode, or a theorem ruling such a transfer out under natural constraints.
- **NOT CLAIMED:** isospectrality B_4/B_7; a metric regularization induced by stellar subdivision; a Fano-plane Euclidean realization; an incidence-preserving bijection; a direct Jessen identification.

No tests or CI runs are claimed for this literature note.

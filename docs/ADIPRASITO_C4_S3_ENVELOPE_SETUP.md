# C4 degree-two envelope: explicit 3-sphere ambient candidate

**Status:** exact ambient-complex audit passed; the hypersurface/envelope itself is not yet constructed.

## 1. Why this ambient space

For degree k=2, Adiprasito's §5.6 asks for a (k-1)-complex inside a (2k-1)-dimensional combinatorial manifold in R^(2k). Thus the target is a 1-complex inside a 3-manifold in R^4, not the existing 2-dimensional torus.

Take M3 = C4 * C3. The join of two polygonal 1-spheres is a combinatorial 3-sphere. It contains the first factor C4 as an induced subcomplex.

Geometrically, realize the square and triangle in two complementary 2-planes in R^4. The boundary of their free sum is the join of their boundaries, giving the desired realization.

## 2. Exact combinatorial certificate

The script scripts/audits/adiprasipto_c4_s3_envelope_setup.py verifies over Q:

- f(M3)=(7,19,24,12) and chi(M3)=0;
- 12 tetrahedra and every triangle is incident to exactly two tetrahedra;
- every edge link is a cycle;
- every vertex link is a closed triangulated 2-sphere (the two join factors give f-vectors (5,9,6) and (6,12,8), both with Euler characteristic 2);
- the induced subcomplex on vertices 0,1,2,3 is exactly C4;
- the free-sum coordinates have rank 4 and all 12 maximal tetrahedron determinants are nonzero.

This certifies the correct ambient combinatorial dimension and a proper rational realization.

## 3. What follows from Adiprasito §5.6

Proposition 5.8 states that a (k-1)-subcomplex in a (2k-1)-manifold in R^(2k) lies, after subdivision, in a 2(k-1)-dimensional hypersurface. Corollary 5.9 then gives a hypersurface with boundary E_Delta containing Delta in a refinement, with A^k(Delta) isomorphic to A^k(E_Delta).

For k=2, this applies to C4 inside C4*C3 and predicts a 2-dimensional hypersurface-with-boundary E_C4 satisfying A^2(E_C4) isomorphic to A^2(C4). The existing exact audit gives dim A^2(C4)=1.

The theorem's existence statement is not itself an explicit triangulation or an executable certificate of the resulting stress map. We therefore do not mark the envelope construction complete merely from the ambient audit.

## 4. Next exact task

Construct the subdivision and hypersurface explicitly, then certify:
1. E_C4 is a 2-dimensional PL manifold with boundary and contains the designated copy of C4;
2. its induced boundary is as required;
3. the restriction/inclusion map on degree-two face-ring reductions is well-defined;
4. the induced map A^2(E_C4) to A^2(C4) is an isomorphism over Q, or identify the exact correction needed for the chosen coordinatization.

Only after these checks can the object be called an explicit envelope. The railway and its hereditary/octavian conditions are a subsequent, separate construction.

Reference: Karim Adiprasito, Combinatorial Lefschetz Theorems Beyond Positivity, §5.6, Proposition 5.8 and Corollary 5.9.

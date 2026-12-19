# 600-cell incidence operator versus Q6 antipodal-square incidence

**Result:** the two 120-vertex incidence graphs are not isomorphic. Their exact
regular degrees are 12 and 16, respectively. Their graph-Laplacian spectra
also differ numerically. This does not obstruct general linear intertwiners.

## 1. 600-cell graph from H4

The 120 vertices are the H4 roots in \(\mathbb Q(\varphi)^4\), represented
exactly by coordinates \((a+b\varphi)/2\). The 96-root family uses even
coordinate permutations of \((0,1,\varphi,\varphi^{-1})/2\), with all
independent signs on nonzero coordinates; the other 24 roots are the
coordinate roots and half-sign roots. Two vertices are adjacent exactly
when their inner product is \(\varphi/2\). The dot-product test is carried
out exactly in \(\mathbb Z[\varphi]\), not by a floating-point threshold.

The resulting 1-skeleton has:
- 120 vertices;
- 720 edges;
- degree 12 at every vertex;
- oriented incidence matrix \(B_{600}\) of size \(120\times720\).

## 2. Q6 target graph

Q6 has 240 square 2-faces, paired by the antipodal involution into 120
unordered pairs. Define two pair-vertices to be adjacent when at least one
representative square from one pair shares a 1-cell with a representative
square from the other pair. This is a deliberately explicit incidence
convention; it is not asserted to be the unique possible quotient incidence.

The graph has:
- 120 antipodal square-pair vertices;
- 960 edges;
- degree 16 at every vertex;
- oriented incidence matrix \(B_{Q6/\pm}\) of size \(120\times960\).

## 3. Exact obstruction and spectral comparison

Since graph isomorphisms preserve vertex degrees, the degree mismatch
\(12\ne16\) proves that these two incidence graphs are not isomorphic under
any relabelling. The edge counts and incidence-matrix dimensions differ as
well. Both graphs are connected, so their real graph-Laplacians
\(L=BB^T\) have rank 119.

The audit computes their Laplacian eigenvalue fingerprints numerically from
the integer incidence matrices. The numerical spectra differ; these
eigenvalues are labelled **NUMERIC**, not exact algebraic certificates.
The exact non-isomorphism result does not depend on the eigensolver.

## 4. What this does and does not say

- **PROVED:** no graph isomorphism for this specified 600-cell/Q6 pair
  incidence convention, by the exact degree obstruction.
- **EXACT:** H4 root enumeration, 600-cell edge test, Q6 square pairing,
  and graph edge/degree counts.
- **NUMERIC:** displayed Laplacian eigenvalue fingerprints.
- **NOT EXCLUDED:** a non-invertible linear map, a general intertwiner, a
  weighted correspondence, a higher-cell incidence map, or a two-sheet
  construction.
- **OPEN:** a canonical incidence-preserving map and any PSU–Anti-Twin
  interpretation.

The next legitimate step is to specify a geometric kernel or a chain map
between the full cell complexes and test its commutation with boundary
operators. No arbitrary vertex ordering or forced bijection is used here.

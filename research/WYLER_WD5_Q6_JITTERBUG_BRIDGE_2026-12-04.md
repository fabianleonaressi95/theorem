# Exact Weyl-group bridge from Q6 to the Gray Jitterbug symmetry

**Date:** 4 December 2026  
**Status:** exact finite-group construction, independently enumerated and tested. This identifies the arithmetic/group-theoretic meaning of 1920; it does not derive Wyler's fine-structure formula.

## 1. The 1920 factor

The Weyl group of type D5 is
\[
W(D_5)\cong (\mathbb Z_2)^4\rtimes S_5,
\qquad |W(D_5)|=2^4\,5!=16\cdot120=1920.
\]
It acts on the first five coordinates by signed permutations with an even number of sign changes, leaving the sixth coordinate fixed. This is an exact subgroup of the hypercube automorphism group of Q6.

The action on Q6's 64 vertices has four orbits of size 16, distinguished by the sixth coordinate and the product of the first five signs.

## 2. The geometric D3 subgroup and the cuboctahedron

There are two matrix realizations that must not be conflated. The canonical root-system realization of W(D3) is the even-signed-permutation group. The geometric subgroup needed by the Jitterbug is instead the proper octahedral rotation group O of the cube, also of order 24 and abstractly isomorphic to W(D3).

Embed this geometric O into W(D5) as follows: act by a proper signed permutation on coordinates 1–3, leave coordinate 5 fixed, and use coordinate 4 as a parity compensator. If the first-three-coordinate signed permutation has sign product -1, flip coordinate 4 as well. The resulting five-coordinate signed permutation has an even number of sign changes, so it lies in W(D5). This gives an injective order-24 subgroup.

Its determinant-positive tetrahedral subgroup is the order-12 group T used by the Gray Jitterbug orbit construction.

The eight vertices of Q3 are the cube vertices. The cuboctahedron is their rectification: the 12 edge midpoints are exactly
\[
\left\{\frac{(\pm1,\pm1,0)}{\sqrt2}\text{ and coordinate permutations}\right\}.
\]
The geometric O acts transitively on these 12 points; the Gray subgroup T also acts transitively. Thus the 12 Jitterbug joints have an exact group-theoretic origin from Q3.

## 3. Equivariance checks on the actual 64-TG data

The audit enumerates all 1920 W(D5) elements, all 24 geometric octahedral elements and the 12 Gray rotations. It verifies:
- the Q6 action preserves Hamming adjacency and has four 16-vertex orbits;
- the Q6-to-Q3 projection is equivariant under the embedded geometric O;
- the cuboctahedron is exactly the Q3 edge-midpoint set;
- the 63-vertex FCC set and its 240-edge graph are invariant under O;
- the two Gray edge-orbit quadratic constraints are preserved as an unordered pair by O.
- the partition of the 24 cuboctahedral edges into the two Gray T-orbits is preserved as an unordered pair by O.

The canonical root-system matrix realization of W(D3), embedded naively on the first three coordinates, does **not** preserve the Gray constraint pair. The parity-compensated geometric O subgroup is compatible with the cuboctahedral set and the FCC graph, but a further check shows that its naive linear action on the orbit representative (w\in\mathbb R^3) does **not** preserve the two quadratic forms as an unordered pair. Thus one must still derive the induced action/cocycle on the orbit parameter; the current Gray continuation is certified under T, not under all 24 elements of O. This distinction prevents us from overstating full W(D3)-equivariance.

## 4. What this says about Wyler — and what it does not

The denominator in the Wyler factor can now be written exactly as
\[
1920=|W(D_5)|=2^4\,5!.
\]
This is an exact group-order identification. It is **not yet** a derivation of the geometric factor \(\pi^5/1920\), the measure of Wyler's domain, or the fine-structure constant. To establish that, one must construct the relevant D5 domain, prove its measure and quotient/stabilizer normalization, and show that the same measure enters the physical coupling without fitted constants.

## 5. Relation to the dynamic 64-TG lift

The harmonic and radial candidate maps are driven by the 12 cuboctahedral vertices. The present group audit supplies the exact geometric O/T symmetry of the anchor set and confirms that the FCC graph is O-invariant. It does not repair the local folds found in either candidate extension. The next geometric task is to seek a cellwise orientation-preserving lift that is equivariant under the verified subgroup.

It also does not identify the 64 vertices of Q6 with the 63 FCC vertices or with the 64 tetrahedral cells. That intertwining map remains OPEN and must be specified rather than assumed.

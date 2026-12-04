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

## 2. The D3 subgroup and the cuboctahedron

Embed W(D3) into W(D5) by acting on the first three coordinates and fixing coordinates four and five (and the sixth Q6 coordinate). Its order is
\[
|W(D_3)|=2^2\,3!=24.
\]
Its determinant-positive subgroup has order 12 and is exactly the tetrahedral rotation group T used by the Gray Jitterbug orbit construction.

The eight vertices of Q3 are the cube vertices. The cuboctahedron is their rectification: the 12 edge midpoints are exactly
\[
\left\{\frac{(\pm1,\pm1,0)}{\sqrt2}\text{ and coordinate permutations}\right\}.
\]
W(D3) acts transitively on these 12 points; the Gray subgroup T also acts transitively. Thus the 12 Jitterbug joints have an exact group-theoretic origin from Q3, and the Gray tetrahedral group is the order-12 rotation subgroup inside W(D3).

## 3. Equivariance checks on the actual 64-TG data

The audit enumerates all 1920 W(D5) elements, all 24 W(D3) elements and the 12 Gray rotations. It verifies:
- the Q6 action preserves Hamming adjacency and has four 16-vertex orbits;
- the Q6-to-Q3 projection is equivariant under the embedded W(D3);
- the cuboctahedron is exactly the Q3 edge-midpoint set;
- the 63-vertex FCC set and its 240-edge graph are invariant under W(D3);
- the two Gray edge-orbit quadratic constraints are preserved as an unordered pair by W(D3).

These finite checks connect the Weyl symmetry to the same 64-TG FCC graph and the 12 Jitterbug anchors used in the dynamic-lift audit.

## 4. What this says about Wyler — and what it does not

The denominator in the Wyler factor can now be written exactly as
\[
1920=|W(D_5)|=2^4\,5!.
\]
This is a non-accidental group-order identification at the arithmetic level. It is **not yet** a derivation of the geometric factor \(\pi^5/1920\), the measure of Wyler's domain, or the fine-structure constant. To establish that, one must construct the relevant D5 domain, prove its measure and quotient/stabilizer normalization, and show that the same measure enters the physical coupling without fitted constants.

## 5. Relation to the dynamic 64-TG lift

The harmonic and radial candidate maps are driven by the 12 cuboctahedral vertices. The present group audit supplies the exact W(D3)/T symmetry of the anchor set and confirms that the FCC graph is W(D3)-invariant. It does not repair the local folds found in either candidate extension. The next geometric task is to seek a cellwise orientation-preserving lift that is equivariant under the verified subgroup.

It also does not identify the 64 vertices of Q6 with the 63 FCC vertices or with the 64 tetrahedral cells. That intertwining map remains OPEN and must be specified rather than assumed.

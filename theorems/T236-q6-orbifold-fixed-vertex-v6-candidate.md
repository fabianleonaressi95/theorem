# T236 — Candidate orbifold fixed-vertex sectors for the Q6 V6 channel

**Status: OPEN.**  
**Related work:** T201, T216, T217; Adiprasito H1 issue #1231.

## Question

For the order-4608 Q6 symmetry group (G_0) acting on the 64 vertices (X=V(Q_6)), does the direct sum of induced fixed-vertex permutation modules contain the six-dimensional rational irreducible (V_6), and with what multiplicity?

## Candidate statement (not yet certified)

A supplied, not-yet-reproduced computation reports 65 conjugacy classes, nine with nonempty fixed vertex sets, and total induced-sector multiplicity 16, of which 15 comes from nonidentity sectors. The reported centralizer-invariant dimension is one in each of the nine nonempty sectors.

The precise candidate module for a class representative (g) is
\[
\operatorname{Ind}_{C_{G_0}(g)}^{G_0}\mathbb Q[X^g],
\]
where the centralizer acts by permutation on the fixed vertices. Its (V_6)-multiplicity must be computed as
\[
\dim\operatorname{Hom}_{C_{G_0}(g)}
(\operatorname{Res} V_6,\mathbb Q[X^g]).
\]
This is not the dimension of centralizer invariants.

## Known distinctions

- T216 reports zero (V_6)-multiplicity in every graded piece of (H^*(T^6;\mathbb Q)).
- T217 studies fixed subtori and labels its earlier all-elements calculation a screening test, not the final orbifold multiplicity.
- The present candidate concerns fixed **vertices** in a finite permutation set. A result here neither contradicts T216 nor proves Borel equivariant or orbifold cohomology.

## Proof obligations

1. Reconstruct (G_0), its exact multiplication and 64-point action.
2. Reconstruct (V_6) over (\mathbb Q) and certify irreducibility using exact character arithmetic.
3. Reproduce the 65 conjugacy classes and centralizers.
4. Compute fixed sets and centralizer permutation characters exactly.
5. Compute the induced (V_6)-multiplicities by exact Frobenius reciprocity, separately from invariant dimensions.
6. Verify representative independence and publish deterministic tests and JSON.
7. Explain precisely whether and how this diagnostic enters any hypothesis used in the Q6 application of Adiprasito 9.2.

## Current conclusion

The proposed values 15 (nonidentity fixed-vertex sectors) and 16 (including the identity fixed-vertex sector) are **candidate values only**. Until the exact implementation and certificates are present and independently reproducible, the result remains OPEN.

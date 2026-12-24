# T239 — Integral two-sheet transfer from the Q6 Johnson surface to the genus-11 PSU interface

**Status:** EXACT_CERTIFICATE for the finite integral cellular transfer; homology injectivity and physical realization are not claimed.  
**Depends on:** [T228](T228-nonorientable-johnson-surface.md), [T229](T229-orientation-double-cover.md), [T238](T238-genus11-psu-throat-collar.md).  
**Audit:** `audits/q6_t239_johnson_surface_transfer_to_genus11_interface.py`.  
**Tests:** `tests/test_q6_t239_johnson_surface_transfer_to_genus11_interface.py`.

## Construction

T228 identifies the 20 vertices and all 90 edges of the Johnson graph (J(6,3)) with the 1-skeleton of its explicit closed nonorientable surface (Sigma_J), with 60 triangular faces. T229 constructs its connected orientation double cover (widetildeSigma_J), with 40 vertices, 180 edges and 120 faces. T238 places this cover as the spatial section of the shared PSU–Anti-Twin interface.

For each base simplex (sigma) (vertex, edge, or face), let (sigma^+) and (sigma^-) be its two distinct lifts. Define the integral transfer on cellular generators by
[
operatorname{Tr}(sigma)=sigma^++sigma^-.
]
The two lifts are determined by T229's orientation-cocycle corner identifications; edge signs are chosen so each lifted edge inherits the orientation of its base edge. Embed the lifted cells into the (t=0) slice of the T238 shared interface:
[
j(widetildesigma)=widetildesigma	imes{l=0}	imes{t=0}.
]
The proposed Q6/Johnson-to-interface chain map is (J=jcircoperatorname{Tr}).

## Exact finite checks

The audit reconstructs the T229 corner quotient from the 60 T228 faces and verifies:
- each of the 20 base vertices has exactly two distinct lifted vertices;
- each of the 90 Johnson edges has exactly two distinct lifted edges, giving all 180 cover edges;
- each of the 60 base faces has exactly two distinct lifted faces, giving all 120 cover faces;
- different base cells have disjoint lifted-cell supports in each degree;
- the deck involution exchanges the two lifts of every base cell;
- at each of the 40 lifted vertices, the nine incident lifted edges map bijectively to the nine incident Johnson edges (the local graph-covering condition);
- the transfer commutes with the integral simplicial boundary in degrees 1 and 2, checked on every generator;
- inclusion into the T238 (t=0), (l=0) interface slice preserves these boundary identities.

In particular,
[
partial J_1=J_0partial,qquad
partial J_2=J_1partial.
]
The chain-group maps are injective because their columns have pairwise disjoint supports. Projection back to the base after transfer is exactly
[
p_*operatorname{Tr}=2,mathrm{id}
]
on each cellular chain group.

## Integral scope and limitation

This is a two-sheet **chain transfer**, not a single-valued simplicial section of the nontrivial orientation cover. It retains both lifts of every base edge rather than selecting one. Chain-group injectivity does not imply injectivity on integral homology: T228 has (H_1(Sigma_J;mathbb Z)congmathbb Z^{11}oplusmathbb Z/2), while T229 has torsion-free (H_1congmathbb Z^{22}); the order-two class cannot inject into a torsion-free group.

The construction therefore certifies the complete 90-edge Johnson 1-skeleton and its 180 lifted edges as an integral cellular transfer into the T238 interface. It does not claim that the 90 base edges are individually mapped to single edges, that the induced (H_1) map is injective, or that a smooth/metric/Lorentzian embedding exists. The physical PSU–Anti-Twin interpretation remains separate.

## Classification

- **EXACT_CERTIFICATE:** explicit two-lift incidence data in dimensions 0, 1 and 2.
- **EXACT_CERTIFICATE:** integral chain-map identities on all 20 vertices, 90 edges and 60 faces.
- **EXACT_CERTIFICATE:** deck-equivariant two-sheet transfer and chain-level identity (p_*operatorname{Tr}=2,mathrm{id}).
- **OPEN:** any single-sheet section, integral (H_1)-injectivity, metric/coframe/Cartan realization, Lorentzian dynamics, and physical traversability.

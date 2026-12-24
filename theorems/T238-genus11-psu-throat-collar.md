# T238 — Genus-11 PSU–Anti-Twin throat collar

**Status:** EXACT_CERTIFICATE for the finite cellular collar; metric and Lorentzian realization are outside the scope of this certificate.  
**Depends on:** [T228](T228-nonorientable-johnson-surface.md), [T229](T229-orientation-double-cover.md), [T235](T235-cellular-psu-throat-target.md), [T237](T237-johnson-to-torus-homology-obstruction.md).  
**Audit:** `audits/q6_t238_genus11_psu_throat_collar.py`.  
**Tests:** `tests/test_q6_t238_genus11_psu_throat_collar.py`.

## Construction

Replace the torus cross-section of T235 by the connected orientation double cover from T229:
[
K_{11}=widetilde{Sigma}_J	imes L	imes I_t,
]
where (widetilde{Sigma}_J) is the explicit orientable genus-11 Johnson cover, (L=[-1,1]) is split at (l=0), and (I_t=[0,1]) is the finite time collar.

The two radial sectors are
[
K_-=widetilde{Sigma}_J	imes[-1,0]	imes I_t,qquad
K_+=widetilde{Sigma}_J	imes[0,1]	imes I_t,
]
and their common worldtube is
[
mathcal I_{11}=widetilde{Sigma}_J	imes{0}	imes I_t.
]
The interface is included once, not duplicated.

## Exact cellular data

T229 supplies the integral simplicial surface with f-vector ((40,180,120)), Euler characteristic (-20), genus 11, and
[
H_*(widetilde{Sigma}_J;mathbb Z)=(mathbb Z,mathbb Z^{22},mathbb Z).
]
Using the product cellular differential, the audit constructs (K_{11}) and verifies every identity (partial^2=0) over the integers.

The chain-group ranks of the four-dimensional product are
[
(operatorname{rank}C_0,ldots,operatorname{rank}C_4)
=(240,1360,2060,1200,240).
]
The shared interface has ranks
[
(operatorname{rank}C_0(mathcal I_{11}),ldots,
operatorname{rank}C_3(mathcal I_{11}))
=(80,400,420,120).
]

## Retraction and homology

The radial interval contracts onto its midpoint. The audit implements the integral chain homotopy (H) on the radial factor (with the product Koszul sign) and checks on every product cell:
[
partial H+Hpartial=operatorname{id}-ip,
]
where (p:K_{11}	omathcal I_{11}) collapses the radial interval and (i) is the interface inclusion. Thus the interface inclusion is a chain-homotopy equivalence, not merely a rational homology equivalence.

Consequently
[
H_*(K_{11};mathbb Z)cong H_*(mathcal I_{11};mathbb Z)
cong(mathbb Z,mathbb Z^{22},mathbb Z).
]
The rank-22 first homology removes the rank-two bottleneck certified by T237 for the toroidal interface. It makes a homology-faithful realization of the T229 surface possible at the level of the selected section; it does not yet construct the Q6-to-interface map on all 90 base edges or prove that its 180 lifted edges are the required equatorial diagonals.

## Anti-Twin involution

Radial reflection exchanges the two sectors, fixes the shared interface pointwise, and sends each oriented radial edge to the negative of its partner. The audit verifies the reflection is an integral chain involution commuting with the product boundary.

## Scope and open obligations

- **EXACT_CERTIFICATE:** finite product CW complex, integral chain boundaries, (partial^2=0), explicit chain contraction, and Anti-Twin radial involution.
- **Inherited EXACT_CERTIFICATE:** T229's orientation cover, deck involution, genus 11, and integral homology.
- **OPEN:** an explicit Q6-to-(widetilde{Sigma}_J) cellular map preserving the selected 90 equatorial diagonals and their lifts; metric collar data; coframe and Cartan connection; Lorentzian field equations; asymptotic completion and physical interpretation.
- **Not claimed:** a smooth embedding, a traversable wormhole, a PSU/Anti-Twin solution of Einstein or teleparallel equations, or a completed physical identification of the orientation sheets.

T238 is therefore a topological target enlargement with exact finite-chain certification, not a physical solution.

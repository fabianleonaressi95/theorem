# T326 — S4 orbits of M_T endpoint pairing assignments

**Epistemic status: EXACT_COMBINATORIAL.**

T325 gives six tetrahedron-edge midpoints, with two candidate local pairings at each midpoint. Encoding the interior continuation choice by bit 0 and the alternative by bit 1 gives (2^6=64) labelled endpoint assignments.

## Symmetry quotient

The tetrahedral symmetry group (S_4), of order 24, permutes the four tetrahedron vertices and therefore the six unordered edges of (K_4). Transporting the six bits under this action partitions the 64 assignments into **11 orbits**. This is precisely the classification of simple graphs on four unlabelled vertices.

The audit enumerates all 24 permutations and all 64 bitstrings, constructs each orbit, and checks
[
|S_4cdot x|,|operatorname{Stab}_{S_4}(x)|=24
]
for every representative. The orbit-size histogram is (1^2,3^2,4^2,6^2,12^3), whose weighted sum is 64.

## Important limitation

This is a coarse combinatorial quotient of edge-choice data. It does **not** yet include possible branch-label changes induced by oriented face cycles. In particular, the 11 orbits are not asserted to be 11 physically distinct endpoint mechanisms, nor are all 64 assignments asserted to be mechanically realizable.

No endpoint Jacobian rank, nonlinear integrability, or finite (M_T\to M_O) path is proved. Those remain separate tasks.

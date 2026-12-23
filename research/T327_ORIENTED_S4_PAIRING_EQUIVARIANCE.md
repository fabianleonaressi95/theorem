# T327 — Oriented S4 action on M_T endpoint pairings

**Epistemic status: EXACT_COMBINATORIAL.**

T326 used the natural permutation action of (S_4) on the six unordered edges of (K_4). T327 checks whether the orientation convention on the four tetrahedron faces induces extra flips of the two branch labels and therefore changes the action on the six local pairing bits.

## Orientation convention

Use the boundary orientation of the ordered tetrahedron ([0,1,2,3]):
[
\partial[0,1,2,3]=[1,2,3]-[0,2,3]+[0,1,3]-[0,1,2].
]
For each of the 24 vertex permutations, transport each of the four oriented face cycles and compare it with the canonical outward cycle on the image face.

The exhaustive result is that **all four face cycles flip together exactly for odd permutations**. Thus every face receives the same branch-label flip \\(\varepsilon=\operatorname{sgn}(p)\\).

## Why the local pairing bit does not flip

At an edge, let (F_a,F_b) be its two incident faces. Encode the local matching by (b=0) for continuation (opposite branch labels) and (b=1) for the alternative (equal branch labels). Under face relabellings \\(\varepsilon_a,\varepsilon_b\\), the transformed bit is
[
b'=b\oplus\varepsilon_a\oplus\varepsilon_b.
]
But the two face flips are equal, so their XOR vanishes. The bit is therefore unchanged; only the edge itself is transported.

Consequently, **T326's ordinary edge-permutation action is the correct oriented action** under this convention. The 64 assignments still form 11 orbits, with orbit-size histogram (1^2,3^2,4^2,6^2,12^3).

## Exhaustive checks

The audit checks all 24 permutations, all 4 face cycles, all 6 edge cancellations per permutation, all 64 assignments under all 24 permutations, and the group composition law for all 64 assignments and all 24×24 permutation pairs.

## Scope

This is an exact combinatorial equivariance result for the specified orientation convention. It does not prove that the 64 assignments are physically realizable mechanisms. It does not compute endpoint Jacobian ranks, prove nonlinear integrability, or establish a finite (M_T\to M_O) path.

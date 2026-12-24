# T316 — Exact obstruction to an S4-equivariant Jessen-to-Q6 state map

**Status:** EXACT_FINITE_SET_OBSTRUCTION. This result concerns the specified abstract S4 actions on the 24 Jessen/Jitterbug vertex labels and the 64 Q6 state labels. It is not a claim about arbitrary non-equivariant maps, geometric embeddings, or the standard cubical cell action.

## 1. Source action: the 24 Jessen vertices are a regular S4-set

At the Jessen/Jitterbug landmark, the vertex labels are the signed cyclic permutations of (2,1,0). The proper cube-rotation group consists of the 24 signed permutation matrices of determinant +1. It acts freely and transitively on these 24 vertices: the stabilizer of (2,1,0) is trivial, and the orbit therefore has size 24.

Equivalently, as an abstract group action, the source vertex set is the regular S4-set S4/{1}.

## 2. Target action: the natural/dual S4 action on Q6 labels

Use the T314 action on
`Q6 = F_2^3 × F_2^3`:
`g.(x,y) = (g x, (g^{-1})^T y)`,
where `g` ranges over the order-24 subgroup of GL(3,2) stabilizing the first basis vector. This subgroup is isomorphic to S4.

The exact orbit census on the 64 target labels is:

| Orbit size | Number of orbits |
|---:|---:|
| 1 | 2 |
| 3 | 2 |
| 4 | 2 |
| 6 | 2 |
| 12 | 3 |

Thus the largest target orbit has size 12; there is no orbit of size 24.

## 3. The obstruction theorem

Let G be a finite group, let X=G/{1} be its regular left G-set, and let Y be any finite G-set. If an equivariant map f:X→Y exists, then for any x∈X the image f(x) has trivial stabilizer:

If h·f(x)=f(x), equivariance gives f(h·x)=h·f(x)=f(x). Since f need not be injective, this alone is insufficient to force h=1. The correct argument is instead that the image of f is a transitive G-invariant subset only when f is surjective onto its image, and its orbit size is |G|/|Stab(f(x))|. Equivariance does **not** force the stabilizer to be trivial. Therefore the existence of an equivariant map from a regular G-set to Y is equivalent simply to Y being nonempty.

**Important correction:** there is no obstruction to an arbitrary equivariant map from the regular 24-set to Q6: every choice of target point defines one by g↦g·y. What the orbit census rules out is an **injective** equivariant map (and hence an equivariant embedding of the 24 source labels into the 64 target labels), because an injective equivariant map must preserve orbit size 24.

Accordingly, under the stated actions:

- an S4-equivariant map from the 24 Jessen vertices to Q6 labels exists (many, generally non-injective);
- no S4-equivariant injective map from the 24 Jessen vertices into the 64 Q6 labels exists;
- no S4-equivariant identification of the 24-vertex Jessen torsor with a Q6 state subset exists.

This is the precise finite-set obstruction. It does not rule out non-equivariant injections, equivariant maps after changing the target action, or correspondences that retain multiplicity/fibres.

## 4. Consequences for the geometric/sheaf programme

1. A proposed one-to-one S4-equivariant assignment of the 24 Jessen/Jitterbug vertices to distinct Q6 state labels is impossible for the T314 target action.
2. A non-injective equivariant map is possible, but it necessarily has nontrivial fibres; its fibre structure must be recorded before attempting a sheaf pushforward.
3. The T315 state-label S4 action is not asserted to preserve the standard six coordinate directions of the Hamming cube. This result therefore does not establish or obstruct a cellular map into the standard cubical Q6 complex.
4. To pursue a cellular/sheaf comparison, either supply a different target action with a 24-point orbit, reduce the source symmetry, or formulate a quotient/ correspondence with explicit fibres and verify incidence separately.

## 5. Reproduction

Run:

```bash
python3 scripts/audits/t316_s4_equivariant_obstruction.py
```

The standard-library script independently constructs the 24 proper signed coordinate permutations, verifies their regular action on the Jessen vertex labels, reconstructs the T314 S4 subgroup and contragredient action, and checks the target orbit census and the absence of a 24-element target orbit.

## 6. Epistemic boundary

- **EXACT_FINITE_CERTIFICATE:** source regularity, target orbit decomposition, and nonexistence of an injective equivariant map.
- **NOT_CLAIMED:** nonexistence of equivariant maps in general (such maps do exist), a cellular map, a sheaf pullback/pushforward, a common subdivision, or curvature transport.

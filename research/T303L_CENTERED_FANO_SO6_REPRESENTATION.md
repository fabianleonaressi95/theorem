# T303l — The centered Fano representation in SO(6)

## Construction

Let G=GL(3,2) act on the seven nonzero vectors of F_2^3. Its permutation matrices P(g) in O(7) fix the all-ones vector 1=(1,1,1,1,1,1,1)^T. Therefore
R^7 = span(1) direct_sum V0, where V0=1^perp and dim(V0)=6.

Let B be the 7-by-6 Helmert matrix, an orthonormal basis of V0. Define
rho_6(g)=B^T P(g) B.

The seven-point permutations are even, so det P(g)=+1. The fixed line has determinant 1, hence det rho_6(g)=+1. Orthogonality is inherited from P(g). Thus rho_6(G) is contained in SO(6).

## Faithfulness

If rho_6(g) is the identity, P(g) is the identity on V0. It is also the identity on span(1), so it is the identity on R^7. The seven-point action is faithful, hence g is the identity. Consequently
GL(3,2) embeds faithfully in SO(6).

This refines the SO(7) representation in T303k by removing the invariant trivial direction without losing faithfulness. It does not produce a representation in SO(3), and it does not contradict the SO(3) finite-rotation-group obstruction.

## Audit

The script enumerates all 168 elements, constructs their seven-point permutation matrices, restricts them using the Helmert basis, and checks basis orthonormality, 168 distinct restricted matrices, orthogonality, determinant +1, and the representation law on all 168 squared (28,224) ordered pairs.

The matrix checks use floating-point arithmetic with stated tolerances. The invariant decomposition and faithfulness argument are exact mathematical statements; the numerical audit is a reproducibility check, not the proof by itself.

## Relation to Jitterbug and Q6

This gives a canonical six-dimensional carrier for the full Fano symmetry. Jitterbug panel frames remain in SO(3). A coupling must therefore be additional data (for example an equivariant map, a family of subspaces, or a correspondence), not a faithful SO(3) realization of GL(3,2).

No canonical Jitterbug-to-SO(6) map is asserted. No physical spin, actuator, or continuous-motion interpretation follows from this finite representation alone.

## Epistemic status

- EXACT: invariant splitting R^7 = span(1) direct_sum 1^perp.
- EXACT: faithful representation GL(3,2) -> SO(6).
- NUMERIC_AUDIT: matrix orthogonality, determinant, and multiplication checks.
- OPEN: Jitterbug-to-SO(6) intertwiner or geometric lift.
- OPEN: physical spin/actuator interpretation.

## Reproduction

~~~bash
python -m unittest tests.test_t303l_centered_fano_so6_representation -v
python scripts/audit_t303l_centered_fano_so6_representation.py
~~~

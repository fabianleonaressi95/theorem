# Q6 covariant cubical adjoint: exact discrete pairing

## Definition

The existing cubical operator is
D_A:C^2(Q6;Lambda^2 R^(1,3)) -> C^3(Q6;Lambda^2 R^(1,3)),
with parallel transport to the lower vertex of each oriented coordinate
3-cell and alternating cubical boundary signs.

This addition defines diagonal positive inner products
< B1,B2 >_k = sum_{k-cells sigma} w_k(sigma) sum_ab
(B1)_(sigma,ab) (B2)_(sigma,ab), with w_k(sigma)>0,
and the unique finite-dimensional Hilbert adjoint
D_A*:C^3 -> C^2, satisfying <D_A B,C>_3 = <B,D_A* C>_2.

For an upper face, the forward coefficient is Ad^(2)_P. Its Frobenius
adjoint is B -> L(P)^T B L(P). Lower-face coefficients are signed identity
maps. The implementation includes the ratio of 3-cell to 2-cell weights.

## Established

- An executable adjoint of the implemented covariant 2-to-3 coboundary.
- Exact weighted pairing identity up to floating-point roundoff.
- Correct degree: the adjoint maps 3-cochains to 2-cochains.

## Explicit non-claim

The link Euler-Lagrange derivative of the current 4D Log-holonomy action
is an edge 1-cochain with values in sl(2,C)*. Therefore D_A* C^(3), a
face 2-cochain, is still not that edge covector. A further derived
link-variation/Jacobian and a 4D primal-dual pairing (including boundary
terms and transport conventions) are required. This module does not invent
a degree-changing identification or claim a discrete Palatini
integration-by-parts theorem.

Nor does this adjoint identity prove equivalence to variation of the
existing one-point, truncated-Log action, a discrete graded Leibniz rule,
vanishing torsion, or a continuum/refinement limit.

## Reproducibility

Run: python -m unittest tests.test_rgs_q6_cubical_cartan_adjoint -v

Tests cover unweighted and nonuniform positive weighted adjoint identities,
bivector antisymmetry, and rejection of nonpositive weights.

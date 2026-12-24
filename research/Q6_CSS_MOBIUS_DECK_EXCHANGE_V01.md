# Q6/CSS Möbius deck exchange and signed local system (v0.2)

Follow-up to #1522, #1591, and the signed-cocycle audit merged in #1595.
This note separates three finite statements that must not be conflated:
the 24-state deck-exchange model, the nontrivial sign local system on the
relative CSS complex, and the still-open 600-cell/Anti-Twin equivariance.

## 1. Exact deck-exchange certificate

An explicit 12-cycle in the 6-cube and its antipodal complement translate
form a disjoint 24-vertex set. Label positions 0..11 by the first cycle and
12..23 by its complement translate. Then Q6 complement acts by
`j -> j+12 mod 24`, the T254 deck exchange on `Z24 -> Z12`.

Consequences checked exactly:

- fixed-point-free involution with 12 transpositions;
- eigenspace multiplicities +1:12 and -1:12 on this 24-dimensional set;
- quotient by deck orbits is C12;
- under the #1522 CSS isometry, complement agrees with the induced syndrome/logical permutation on all 24 selected states.

The 24-set is two disjoint cycles inside the 6-cube, not itself a connected
24-cycle subgraph. The abstract connected double cover is represented by
the deck action, not by claiming extra Q6 edges.

## 2. Signed Z2 local system: now certified

The earlier v0.1 statement that transport of the negative sign was still
open is superseded by the exact audit
`scripts/audit_q6_signed_chain_map_holonomy.py`, introduced in #1595.

Use the original #1522 relative complex:

- 62 relative vertices;
- 192 relative edges/qubits;
- 240 relative faces;
- edge-incidence rank 62 and face-boundary rank 129 over F2;
- the logical-Z path has six edges, with support indices
  `[0, 112, 160, 180, 188, 191]`.

The audit solves for a 1-cochain
`sigma in C^1(K_rel; F2)` satisfying:

1. `<sigma, boundary(face)> = 0` for every one of the 240 relative faces;
   hence sigma is a cocycle and defines a flat Z2 sign local system;
2. `<sigma, logical_Z> = 1`; hence the sign monodromy on the logical-Z
   meridian is `(-1)^1 = -1`;
3. `sigma(e) = sigma(tau(e))` on all 96 antipodal edge pairs; the
   deck-invariant constrained system is reported as FOUND by the solver.

Nontriviality is not inferred from the sign vector's appearance: adding the
logical-Z cycle to the face-boundary row span raises its rank by one, so
logical-Z is nonzero in H1 of this relative complex and the cocycle cannot
be a coboundary.

**Status: EXACT_CERTIFICATE.** The merged #1595 workflow
`devin1522-signed-chain-map.yml` ran all four regression tests successfully
and executed the exact audit on commit
`2a3765ab585cb94c286dfdff9485f5a619c2950c`. Recorded check:
`signed-chain-map-holonomy` — PASS.

### Terminology boundary

This certificate constructs a deck-invariant Z2 1-cocycle (equivalently a
flat sign local system) on the #1522 relative complex and proves its
meridional holonomy is -1. It is **not** by itself a chain map from the
abstract T255 Möbius double cover, and it does not identify that local system
with a geometric Kerr/PSU Anti-Twin connection. The workflow's
`chain_map_status.boundary_commutation` is explicitly
`N/A_COCYCLE_LEVEL_CERTIFICATE`; retain that qualification.

## 3. What remains open

- **600-cell/A5 equivariance:** PR #1552 constructs the sum of 15 explicit
  integer chain maps from the 600-cell boundary complex to Q6, one for each
  coordinate-pair square. The source construction still uses the first two
  H4 coordinates and is not A5-equivariant or canonical. Its exact boundary
  audit is a separate CI gate.
- **Geometric T255 identification:** no chain map from the abstract Möbius
  double cover, with its deck/sign data, to the Q6/CSS relative complex has
  been established by the cocycle audit alone.
- **Kerr/PSU Anti-Twin physical origin:** OPEN; the finite algebraic
  certificates do not derive a spacetime metric, connection, or dynamics.

## 4. Epistemic ledger

| Claim | Status |
|---|---|
| Q6 complement realizes the deck shift on the explicit 24-state set | EXACT_CERTIFICATE |
| CSS isometry intertwines complement on the selected 24 states | EXACT_CERTIFICATE |
| A Z2 1-cocycle on the #1522 relative complex has logical-Z holonomy -1 | EXACT_CERTIFICATE |
| The cocycle can be chosen invariant under all 96 antipodal edge pairs | EXACT_CERTIFICATE |
| This cocycle is a chain map from the abstract T255 double cover | OPEN |
| The 600-cell map is A5-equivariant/canonical | OPEN |
| Kerr/PSU Anti-Twin identification | OPEN |

The Q6 degree-one sheaf-Hodge operator in PR #1883 is a separate result and
is not used as a proof of any of the claims above.

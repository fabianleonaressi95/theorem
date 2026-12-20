# Q6-S6-MOBIUS-001 — Coordinate-permutation equivariance

## Purpose

This contribution formalizes and independently audits the natural action of
the symmetric group S6 on Q6 = (Z2)^6, the Boolean lattice B6, and the 720
maximal chambers of the type-A5 permutohedron.

It is deliberately separate from the GL(3,2) x GL(3,2) representation audit
and from the T247 Möbius-cycle / A5 braid-fan construction.

## Exact structures

A vertex is a six-bit vector. A permutation sigma acts by
`(σ.x)_i = x_{σ^{-1}(i)}`.
The action commutes with bitwise complement:
`σ(x + 1) = σ(x) + 1`.

The Boolean-lattice Möbius function is a different object:
`μ(A,B)=(-1)^{|B|-|A|}` for A subseteq B, and zero otherwise.
Its S6 invariance follows because coordinate permutations preserve inclusion
and cardinalities.

The maximal chambers of the type-A5 permutohedron are indexed by the 6!
orderings of the six coordinate labels. S6 acts on these chambers by left
multiplication; the action is free and transitive.

## Artifacts

- `formalization/Quantum/Q6S6MobiusEquivariance.lean`: Lean statements for complement equivariance, Boolean-lattice
  Möbius equivariance, and the 720-chamber action.
- `scripts/audits/q6_s6_mobius_equivariance.py`: exact integer audit.
- `tests/test_q6_s6_mobius_equivariance.py`: pytest regression.

## Validation

The Python audit exhausts all 64 Q6 vertices, all 720 coordinate permutations,
all 729 intervals of B6, and all 729 x 720 permutation-interval pairs. It also
checks the zeta–Möbius convolution identity on every interval using exact
integers.

Lean compilation is not claimed in this contribution until the repository's
Lean workflow runs successfully on this branch.

## Epistemic status

- `EXACT_CERTIFICATE`: finite Python enumeration and integer
  Möbius-convolution checks, conditional only on execution of the included audit.
- `FORMALIZATION_CANDIDATE`: Lean theorem statements and proofs,
  pending CI compilation.
- `OPEN`: intertwining this S6 action with the separate
  GL(3,2) x GL(3,2) action; equivariance of the full connection-dependent
  Hodge operator; a Weitzenböck decomposition; Cartan curvature/torsion terms.

No physical or continuum claim is made.

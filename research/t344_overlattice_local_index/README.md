# T344 — Exact local-prime profile of the T343 overlattice

## Input certificate

T343 constructs a noncanonical rational section with common denominator
`10,810,800` and an overlattice whose exact index over the original
rank-15 lattice is
`267205347496484071240686120000000000000`.
The original pairing cokernel has order
`1153437570130726371582000000000000`.

## Exact arithmetic

The local factorizations are:

- Section denominator: `2^4 · 3^3 · 5^2 · 7 · 11 · 13`;
- Overlattice index: `2^15 · 3^17 · 5^13 · 7^8 · 11 · 13^8`;
- Original cokernel order: `2^13 · 3^13 · 5^12 · 7^8 · 13^7`.

The overlattice index is exactly divisible by the original cokernel order,
with quotient
`231660 = 2^2 · 3^4 · 5 · 11 · 13`.
In particular, the prime 11 occurs in the chosen section denominator and
overlattice index, although it is absent from the original cokernel order.

## Interpretation boundary

**EXACT_CERTIFICATE:** integer factorizations and quotient reconstruction
are checked by deterministic trial division and exact multiplication.

**NONCANONICAL:** this is the local profile of the specific T343 rational
section (free parameters set to zero), not an invariant of every possible
section or every possible overlattice.

**OPEN:** the arithmetic does not explain geometrically why the prime 11
appears, nor does it produce a preferred/functorial integral structure.
No canonical saturation or symplectic splitting is claimed.

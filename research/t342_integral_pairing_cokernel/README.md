# T342 — Integral pairing cokernel

## Input certificate

T341 reconstructs the integral quotient lattices and computes the Smith
invariants of the map from the degree-two quotient into the integral dual
of degree one. Its exact output is

`[1, 21, 273, 6825, 81900, 81900, 163800, 163800, 163800]`.

The image index is the product of these invariant factors.

## Exact classification

The finite cokernel is

`Z/21 ⊕ Z/273 ⊕ Z/6825 ⊕ (Z/81900)^2 ⊕ (Z/163800)^3`.

Its order is

`2^13 · 3^13 · 5^12 · 7^8 · 13^7`.

Thus the obstruction to an integral perfect pairing is supported exactly
at the primes 2, 3, 5, 7 and 13. This is an exact classification of the
cokernel associated with the T341 Smith certificate.

## Epistemic boundary

**EXACT_CERTIFICATE:** the invariant-factor decomposition and prime
factorization are checked by integer arithmetic.

**OPEN:** this does not prove that a different, geometrically preferred
integral lattice should be used, nor does it construct a canonical
overlattice/underlattice that makes the pairing unimodular. No integral
hyperbolic splitting is claimed.

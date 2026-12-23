# T343 — Primary decomposition of the integral pairing obstruction

## Input

T341/T342 provide the Smith invariant factors

`[1, 21, 273, 6825, 81900, 81900, 163800, 163800, 163800]`.

T343 decomposes the resulting finite cokernel into its prime-primary cyclic
summands, checking the CRT reconstruction invariant by invariant.

## Elementary divisors

- 2-primary: `Z/4 ⊕ Z/4 ⊕ (Z/8)^3`, order `2^13`.
- 3-primary: `(Z/3)^3 ⊕ (Z/9)^5`, order `3^13`.
- 5-primary: `(Z/25)^6`, order `5^12`.
- 7-primary: `(Z/7)^8`, order `7^8`.
- 13-primary: `(Z/13)^7`, order `13^7`.

The group exponent is `lcm(21,273,6825,81900,163800)=163800`.

## Interpretation

This identifies the local finite obstructions at the primes 2, 3, 5, 7
and 13, including their elementary divisors and ranks. It is an exact
re-expression of the T342 Smith certificate, not a new geometric theorem.

**EXACT_CERTIFICATE:** CRT reconstruction, primary orders, ranks, and
global exponent are checked with integer arithmetic.

**OPEN:** no canonical alternative integral lattice, saturation procedure,
or unimodular symplectic complement is constructed.

# T347 — Integral D12-module actions and equivariant splitting

T346 established that the new T345 Artinian multiplication pairing is an
integral surjection of rank 9, with Smith invariants all equal to 1, and
that it is equivariant over the rational quotient bases. T347 moves the
group actions to the actual integral quotient-lattice bases.

## Exact checks

For each of the 24 simplicial automorphisms, the audit:
- conjugates the rational quotient action into the integral HNF lattice basis;
- verifies the degree-one and degree-two matrices lie in GL(9,Z) and
  GL(15,Z), respectively;
- verifies the top-degree character is integral and equals ±1;
- checks (T_1^t P T_2=\chi_3(g)P) exactly in the integral bases.

It then constructs a rational right inverse (R) to (P) and applies
Reynolds averaging for the finite group representation. The resulting
section is checked exactly for both (PR=I_9) and equivariance.

## Interpretation

An integral Reynolds average certifies an integral equivariant section.
If its entries have denominators, that only says this averaged section is
not integral; it does **not** prove that no different integral equivariant
section exists. That latter question remains open unless separately solved
as an integer linear system.

Labels: **EXACT_CERTIFICATE** for all asserted matrix identities;
**OPEN** for nonexistence of other integral equivariant splittings if the
Reynolds section is nonintegral. No Lean changes; no merge.

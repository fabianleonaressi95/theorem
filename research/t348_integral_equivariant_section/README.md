# T348 — Exact integer feasibility of a D12-equivariant section

T347 proved that the Reynolds-averaged rational right inverse is equivariant,
but its denominator is 12. That fact alone does not exclude a different
integral equivariant section.

T348 encodes the full unknown matrix R in Z^(15 x 9) as 135 integer variables.
It imposes both:

- P R = I_9;
- T_2(g) R = R S(g) for every one of the 24 simplicial automorphisms,
  where S(g) = chi_3(g) T_1(g)^(-T).

The system has 81 right-inverse equations and 24*15*9 equivariance equations,
for 3321 equations in 135 integer unknowns.

## Exact decision

Let A x = b be this integer system. The audit computes the canonical
column-Hermite-normal-form of A and of [A | b]. Equality holds exactly when
b belongs to the integer column lattice of A. This is an integer-lattice
membership test, not a rational rank test and not an inference from the
Reynolds denominator.

The script reports the exact feasibility decision. It deliberately does not
claim a particular outcome until the computation and CI complete.

Labels: **EXACT_CERTIFICATE** for the deterministic integer-lattice decision.
No Lean changes. No merge.

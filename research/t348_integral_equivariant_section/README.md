# T348 — Exact integer feasibility of a D12-equivariant section

T347 certified the integral D12 actions and equivariance of the degree-one /
degree-two pairing. The Reynolds-averaged rational right inverse has
denominator 12, but that alone does not exclude another integral equivariant
section.

T348 first computes an exact Smith decomposition of the integral surjection
\(P:\mathbb Z^{15}\to\mathbb Z^9\). Since all nine Smith invariants are
units, it obtains:

- an integral right inverse \(R_0\in\mathbb Z^{15\times9}\);
- an integral kernel basis \(K\in\mathbb Z^{15\times6}\).

Every integral right inverse is therefore uniquely parameterized as
\(R=R_0+KC\), with \(C\in\mathbb Z^{6\times9}\): 54 integer unknowns.
The D12-equivariance conditions give 3240 exact integer equations.

The audit decides whether this system is feasible by comparing the canonical
column-Hermite-normal forms of its coefficient matrix and its augmentation.
Equality is equivalent to integer column-lattice membership. No rational-rank
surrogate or inference from the Reynolds denominator is used.

The mathematical outcome remains unclassified until the computation and CI
complete successfully.

Labels: **EXACT_CERTIFICATE** for the deterministic Smith and integer-lattice
certificates. No Lean changes. No merge.

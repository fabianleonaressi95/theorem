# T347 — Finite discriminant group and linking form

## Input

T346 gives a free rank-16 quotient lattice with a nondegenerate integral
alternating form (J). Its Smith invariants are the paired symplectic
elementary divisors from T346.

## Finite discriminant group

Define
[
A_J=\mathbb Z^{16}/J\mathbb Z^{16}.
]
The audit computes its Smith invariant factors, exact order, and
prime-primary elementary divisors. The exact primary factors are:

- 2-primary: four cyclic factors of order 4 and six of order 8;
- 3-primary: six cyclic factors of order 3 and ten of order 9;
- 5-primary: twelve cyclic factors of order 25;
- 7-primary: sixteen cyclic factors of order 7;
- 13-primary: fourteen cyclic factors of order 13.

The exact group order is
[
|A_J|=2^{26}3^{26}5^{24}7^{16}13^{14}.
]

## Canonical linking form

Because (J) is nonsingular over (\mathbb Q), define
[
\lambda_J([x],[y])=x^T J^{-1}y\pmod{\mathbb Z}
\quad\in\mathbb Q/\mathbb Z.
]
The audit computes (J^{-1}) exactly and verifies that it is alternating.
Changing (x) or (y) by an element of (J\mathbb Z^{16}) changes the
value by an integer, so the pairing is well-defined on (A_J).
Nonsingularity of (J) gives the canonical perfect finite linking
pairing on the discriminant group.

## Epistemic status

- **EXACT_CERTIFICATE:** finite group invariant factors, primary
  decomposition, and rational linking matrix.
- The finite linking pairing is perfect as a pairing on the discriminant
  group; this does **not** make the original integral alternating lattice
  unimodular.
- No rescaling, Lean formalization, or merge is claimed.

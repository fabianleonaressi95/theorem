# T348 — Finite symplectic decomposition and Lagrangian subgroup

## Input

T347 certifies the finite discriminant group
\[
A_J=\mathbb Z^{16}/J\mathbb Z^{16}
\]
with its perfect alternating linking pairing
\[
\lambda([x],[y])=x^T J^{-1}y\pmod{\mathbb Z}.
\]

## Symplectic elementary divisors

T346 gives the eight elementary divisors
\[
(d_i)=(21,273,6825,81900,81900,163800,163800,163800).
\]
T348 checks that the sixteen Smith factors occur in equal adjacent pairs:
\[
(d_1,d_1,d_2,d_2,\ldots,d_8,d_8).
\]
Thus the finite symplectic normal form is
\[
A_J\cong\bigoplus_{i=1}^{8}
  (\mathbb Z/d_i\mathbb Z)\oplus(\mathbb Z/d_i\mathbb Z),
\]
with each pair carrying the standard hyperbolic alternating pairing.

## Lagrangian existence

For a finite abelian group with a perfect alternating pairing, the
primary decomposition splits into hyperbolic planes. In each plane
\((\mathbb Z/d_i)^2\), either cyclic factor is isotropic and is its own
orthogonal complement. Their direct sum therefore gives a Lagrangian
subgroup. Its invariant factors are the eight \(d_i\), and its order is
\[
|L|=\prod_i d_i=\sqrt{|A_J|}.
\]

The audit checks this order identity and the primary factors of \(L\):
- 2-primary: \(4,4,8,8,8\);
- 3-primary: \(3,3,3,9,9,9,9,9\);
- 5-primary: six factors of 25;
- 7-primary: eight factors of 7;
- 13-primary: seven factors of 13.

## Epistemic status

- **EXACT_CERTIFICATE:** Smith pairing, elementary divisors, group order,
  square-root/Lagrangian order, and primary factors.
- **THEOREM-BACKED EXISTENCE:** the finite symplectic normal-form theorem
  yields an isotropic subgroup equal to its orthogonal complement.
- **OPEN:** explicit generators of this subgroup in the original
  \(\mathbb Z^{16}/J\mathbb Z^{16}\) coordinates are not constructed.
- This does not imply that the original integral alternating lattice is
  unimodular or that the ambient integral symplectic splitting is complete.

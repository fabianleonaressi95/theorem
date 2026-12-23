# T343 — Exact obstruction for the fixed marked class

## Question

T341 found that the chosen geometric pair (u, beta) has pairing
163800. T343 asks whether keeping the degree-one class u fixed but
choosing a different integral beta-star could produce pairing one.

## Exact result

Let P be the exact 9 x 15 integral pairing matrix from T341. The
marked class u is its first degree-one basis vector. The audit computes
the gcd d of the 15 entries in the first row and constructs a Bezout
witness c with

`row(P,u) · c = d`.

It also checks that every entry of the row is divisible by d. Therefore
the ideal of all possible integer pairings `<u,beta>`, as beta ranges
over the integral degree-two lattice, is exactly `d Z`. Since d>1,
there is no integral beta-star with `<u,beta-star>=1`.

The T340 geometric beta is retained and its original pairing is
reported; it is not silently replaced.

## Interpretation and boundary

This is an exact obstruction for the **fixed marked class u**. It
corrects the proposed T343 construction: the local unit hyperbolic
plane through this particular u does not exist in the current
integral lattice.

It does not rule out unit partners for other degree-one classes,
does not alter the T342 finite cokernel, and does not establish a
global integral symplectic splitting. No rescaling or change of
integral lattice is assumed.

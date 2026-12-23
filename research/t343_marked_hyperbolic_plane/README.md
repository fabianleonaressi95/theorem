# T343 — An integral hyperbolic plane through the marked class

## Question

T341 showed that the particular marked pair (u, beta) is not
hyperbolic integrally: its pairing is 163800. T342 classified the
nontrivial cokernel of the full map B2 -> Hom_Z(B1,Z).

T343 asks a different, local question: can the fixed primitive class u
have some other integral partner beta_star in B2 with pairing one?

## Construction

The audit takes the row of the exact T341 pairing matrix corresponding
to u. It computes the gcd of its 15 entries and constructs Bezout
coefficients. If the gcd is one, these coefficients define an integral
vector beta_star with <u,beta_star>=1.

On the direct sum B1 (+) B2 it uses the alternating cross-pairing

`Omega((x,y),(x',y')) = x^T P y' - x'^T P y`.

For a=u and b=beta_star, the plane has Omega(a,b)=1. The audit
checks the explicit integral projection

`z -> z - Omega(z,b)a + Omega(z,a)b`

on every standard basis vector of B1 (+) B2. This proves that the
rank-two plane is a unimodular direct orthogonal summand of this
alternating module.

## What this does and does not establish

If CI confirms the construction, the fixed u does admit an integral
unit partner, even though the originally marked beta does not. This
distinguishes a poor choice of partner from a genuine obstruction.

It does **not** make B2 -> B1* surjective: the T342 finite cokernel
remains unchanged. Nor does it prove a full integral symplectic
splitting of all 24 generators. It proves only the explicit local
rank-two hyperbolic summand.

The original T340 beta is retained and its pairing is printed for
comparison. No replacement of that geometric marking is silently made.

# T340 — Integral lattice audit of the marked carrier

## Question

T336 exhibits a rational perfect pairing and a marked rank-two hyperbolic
plane. T339 extends the Hesse matrices over the rational symplectic ambient
space. Neither result alone proves that the marked plane splits off
integrally from the original T326 lattice.

T340 begins the arithmetic audit by reconstructing the integral degree-two
quotient lattice rather than treating the 15 RREF coordinates as an
automatically integral basis.

## Exact computation

The script:

1. reconstructs the (36\times48) degree-two relation matrix over
   (mathbb Z);
2. computes its Smith normal form, including any torsion invariants;
3. maps the original monomial lattice (mathbb Z^{48}) into the
   15-dimensional rational RREF quotient-coordinate space;
4. computes an exact Hermite basis for that image lattice;
5. expresses the marked T336 representative
   [
   \beta=(0,72,100,0,48,60,-7,8,0,0,0,0,39,0,0)^T
   ]
   in the actual integral quotient lattice and tests whether its line is
   primitive/saturated;
6. rechecks the exact pairing (B\beta=e_1).

## Epistemic boundary

The Smith/Hermite computations are exact integer arithmetic. The result
concerns the integral degree-two quotient and the marked vector only.
It does **not** by itself prove that the full rank-two hyperbolic plane
splits as an integral direct summand of the complete 18-dimensional
symplectic lattice. In particular, the compatible integral lattice on
(B^1\oplus B^2), the saturation of the full plane, and an integral
unimodular symplectic complement remain separate obligations.

Classification is assigned only after the CI output is inspected.

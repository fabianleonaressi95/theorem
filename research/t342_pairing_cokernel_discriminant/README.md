# T342 — Exact cokernel and discriminant group of the integral pairing

## Question

T341 found a full-rank integral pairing map
`P : Z^15 -> Z^9` whose image has index greater than one in the
integral dual lattice. T342 identifies the finite cokernel exactly.

## Exact computation

The audit reconstructs the same normalized pairing matrix as T341 and:

1. computes its Smith normal form over `Z`;
2. checks the divisibility chain of invariant factors;
3. computes the HNF index of the image and verifies that it equals the
   product of the Smith invariants;
4. factors the cokernel order and lists its prime-primary elementary
   divisors;
5. records the saturation of the image in the ambient dual lattice.

The predicted Smith factors are

`[1, 21, 273, 6825, 81900, 81900, 163800, 163800, 163800]`.

Thus the finite cokernel is the direct sum of the nontrivial cyclic
factors. Its order is

`1153437570130726371582000000000000
 = 2^13 * 3^13 * 5^12 * 7^8 * 13^7`.

Prime-primary decomposition:

- 2-primary: `Z/4 + Z/4 + Z/8 + Z/8 + Z/8`;
- 3-primary: `Z/3 + Z/3 + Z/3 + (Z/9)^5`;
- 5-primary: `(Z/25)^6`;
- 7-primary: `(Z/7)^8`;
- 13-primary: `(Z/13)^7`.

## Interpretation and boundary

This is the cokernel of the map from the degree-two integral lattice
into the dual of the degree-one integral lattice. It is not torsion in
the degree-two quotient itself (T340 found that quotient torsion-free).

Changing integral bases cannot remove the obstruction: unimodular
changes preserve Smith invariants. Saturating the image makes its
ambient saturation equal to the full dual lattice, but that changes the
image lattice; it does not make the original pairing perfect.

No canonical rescaling, new integral structure, or full integral
symplectic splitting is inferred. Those require additional geometric or
algebraic input, not a basis change.

Classification is assigned only from the CI output.

# T344 — Exact symmetry stabilizer of the T341/T343 l.s.o.p.

## Question

Can the rational right inverse used in T343 be required to be equivariant
under the symmetries of the underlying triangulated torus?

Before testing an equation of the form
`rho_15(g) R = R rho_9(g)`, the group action must actually descend to the
Artinian quotient and its integral lattices. In T341 the quotient depends
on the selected linear system of parameters (l.s.o.p.), so a simplicial
automorphism must preserve the row space of its coefficient matrix.

## Exact audit

The script enumerates automorphisms of the 1-skeleton, filters those
preserving the set of 2-simplices, and checks the l.s.o.p. row-space
condition over exact rational arithmetic.

Certified output:

- 12 vertices and 24 triangular faces;
- graph automorphism group order 24;
- simplicial automorphism group order 24;
- stabilizer of the marked vertex v2 has order 2;
- stabilizer of the chosen l.s.o.p. row space has order 1.

Thus the chosen l.s.o.p. breaks every nonidentity simplicial symmetry.
No nontrivial simplicial action descends to the particular Artinian
quotient used in T341/T343. Consequently, an equivariant-section test
for that quotient cannot be meaningfully imposed using the full
triangulation symmetry group: the required representation on the
quotient is absent.

## Mathematical boundary

For a finite group G over Q, an equivariant surjection of Q[G]-modules
splits: average any rational section by

`R_G = |G|^{-1} sum_{g in G} rho_15(g) R rho_9(g)^{-1}`.

This gives an equivariant rational section whenever both representations
and the equivariant pairing map are genuinely defined. It does not by
itself make the section unique or the resulting overlattice canonical.

**EXACT_CERTIFICATE:** the stabilizer calculation for the fixed l.s.o.p.

**OPEN:** choose or construct a symmetry-compatible l.s.o.p. (or an
intrinsic replacement for it), derive the induced integral actions, and
then test whether an invariant metric/orthogonal complement supplies a
preferred section. T344 does not prove that no intrinsic geometric
overlattice exists.

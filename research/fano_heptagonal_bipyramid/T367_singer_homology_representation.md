# T367 — Singer representation on the incidence-graph homology

## Result

The T366 chain map is equivariant for the Singer action C7, which shifts every cyclic index i to i+1 mod 7. The audit checks equivariance on both graph chain groups C0,C1 and checks that the chain map commutes with the action.

For each power r^k, k=0,...,6, the rational H1 characters of both incidence graphs are

  chi_H1(1)=8,  chi_H1(r^k)=1 for k=1,...,6.

This follows from the exact chain-level trace identity for a connected graph:

  tr(H1) = tr(C1) - tr(C0) + tr(H0),   tr(H0)=1.

For nonidentity Singer powers, the action is free on the graph vertices and incidence edges, so tr(C0)=tr(C1)=0. At the identity, the dimensions are 35 vertices/42 edges for the source and 14 vertices/21 edges for the target, giving H1 dimension 8.

The T366 induced map on H1 has rank 1. Its image is therefore the one-dimensional trivial representation. Subtracting characters, its kernel has character

  [7,0,0,0,0,0,0],

which is the regular rational representation Q[C7]. By Maschke's theorem / the cyclotomic decomposition of Q[C7], this is a direct sum of a trivial line and the irreducible six-dimensional cyclotomic representation.

Thus, as rational C7-modules:

  H1(source) ~= 1_triv + Q[C7],
  H1(target) ~= 1_triv + Q[C7],
  ker(H1(map)) ~= Q[C7],
  im(H1(map)) ~= 1_triv.

## Meaning and limits

The chain map preserves Singer symmetry exactly, but its induced H1 map retains only the invariant one-dimensional component. The seven-dimensional regular summand is killed. Equal source/target characters do not make the map an isomorphism.

This is a representation-theoretic statement about the two incidence graphs only. It is not a statement about the homology of the original bipyramid surface, the Fano plane as a 2-complex, or Q6.

Status: exact finite chain equivariance and exact rational character computation.

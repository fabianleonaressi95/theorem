# T343 — Exact noncanonical pairing-perfect overlattice

## Construction

Let the T341 integral pairing be the rank-nine map
`P : Z^15 -> Z^9`, with finite cokernel of order

`1153437570130726371582000000000000`.

Choose an exact rational right inverse `R : Q^9 -> Q^15` satisfying
`P R = I_9`. The script makes this choice deterministically by setting
all free Gauss–Jordan parameters to zero, then defines

`L+ = Z^15 + R Z^9`.

This is a finite-index overlattice of the original degree-two lattice.
The exact audit verifies `Z^15 subset L+` and computes the index
`[L+ : Z^15]` from the Hermite basis. This index is a separate quantity
from the cokernel order of the original map; it is not assumed to equal it.

Since `P R = I_9`, the extended pairing map `P|L+ : L+ -> Z^9` is
surjective. Its kernel has rank six, and the induced map
`L+ / ker(P|L+) -> Z^9` is an isomorphism of free abelian groups.
Equivalently, the pairing is unimodular on the radical quotient. The
full rank-15 map is not an isomorphism because the radical is retained.

## Exact certificates

The audit checks:
- the original T341 Smith invariants and cokernel index;
- `P*R = I_9` over exact rationals;
- `Z^15 subset L+` and the exact overlattice index;
- integrality, Smith invariants, and image index of the extended pairing;
- surjectivity onto `Z^9`, hence unimodularity after quotienting by the kernel.

## Epistemic boundary

**EXACT_CERTIFICATE**, if CI passes: this explicit, algorithmically chosen
overlattice gives a surjective pairing map and a unimodular induced map
on the quotient by its rank-six radical.

**NONCANONICAL:** the rational section depends on a coordinate choice and
a choice of free-parameter normalization. This is not yet a geometrically
preferred lattice, and it does not prove that the original integral
Stanley–Reisner/Artinian lattice was unimodular.

**OPEN:** identify a natural geometric or functorial construction yielding
the same overlattice, or prove that no such preferred construction exists.

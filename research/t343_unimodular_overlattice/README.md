# T343 — Exact unimodular overlattice construction

## Construction

Let the T341 integral pairing be the full-rank map
`P : Z^15 -> Z^9`, with finite cokernel of order

`1153437570130726371582000000000000`.

Choose an exact rational right inverse `R : Q^9 -> Q^15` satisfying
`P R = I_9`. The script makes this choice deterministically by setting
all free Gauss–Jordan parameters to zero, then defines

`L+ = Z^15 + R Z^9`.

This is a finite-index overlattice of the original degree-two lattice.
Its pairing image is all of `Z^9`, so the induced map onto the integral
dual of degree one is unimodular. The six-dimensional radical/kernel
directions are retained from the original lattice.

## Exact certificates

The audit checks:
- the original T341 Smith invariants and cokernel index;
- `P*R = I_9` over exact rationals;
- `Z^15 subset L+` and the overlattice index;
- the Smith invariants and image index of the new pairing.

## Epistemic boundary

**EXACT_CERTIFICATE**, if CI passes: this explicit, algorithmically chosen
overlattice makes the pairing surjective/unimodular.

**NONCANONICAL:** the rational section depends on a coordinate choice and
a choice of free-parameter normalization. This is not yet a geometrically
preferred lattice, and it does not prove that the original integral
Stanley–Reisner/Artinian lattice was unimodular.

**OPEN:** identify a natural geometric or functorial construction yielding
the same overlattice, or prove that no such preferred construction exists.

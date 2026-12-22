# T303o — The S4 residual plane is not invariant under full Fano symmetry

## Question

T303n split the three-dimensional orthogonal complement of the T303m panel
module as a fixed line plus an irreducible two-dimensional S4 module. Does
that two-plane remain invariant under the full Fano group GL(3,2)?

## Exact answer: no

The residual two-plane has the exact orthogonal projector

P_2 = I_7 - J_7/7 - AA^T/16 - ww^T/84,

where A and w are the integer data in T303m/T303n. In the point order
001,010,011,100,101,110,111, the scaled matrix 336 P_2 is

[ 0, 0,   0, 0,   0,   0, 0 ]
[ 0, 0,   0, 0,   0,   0, 0 ]
[ 0, 0, 224, 0,-112,-112, 0 ]
[ 0, 0,   0, 0,   0,   0, 0 ]
[ 0, 0,-112, 0, 224,-112, 0 ]
[ 0, 0,-112, 0,-112, 224, 0 ]
[ 0, 0,   0, 0,   0,   0, 0 ].

Its image is the two-dimensional zero-sum subspace supported on the diagonal
Fano line {011,101,110}. It is invariant under the line stabilizer S4.

Consider the following invertible matrix over F2:

g = [ [1,0,1], [0,1,0], [1,0,0] ].

It belongs to GL(3,2), but not to the stabilizer S4 of that particular Fano
line. Its induced seven-point permutation moves the support line, and exact
integer multiplication gives

P(g) (336 P_2) P(g)^T != 336 P_2.

Thus the residual two-plane is an S4-local component, not a GL(3,2)-invariant
subrepresentation.

## Independent structural explanation

GL(3,2) acts 2-transitively on the seven nonzero vectors of F2^3: any two
distinct nonzero vectors are linearly independent, so an ordered pair of
distinct vectors can be sent to any other such pair by an invertible linear
map.

The permutation representation on seven points therefore has exactly two
orbits on ordered pairs (diagonal and off-diagonal). Its commutant has
dimension two, spanned by the identity and all-ones matrices. Removing the
trivial all-ones line leaves a six-dimensional real representation with
scalar commutant. Since the representation is orthogonal, any invariant
proper subspace would give a non-scalar commuting orthogonal projection.
Therefore the centered six-dimensional Fano module is irreducible under
the full GL(3,2).

This explains why the 1+2 decomposition appears after restriction to S4 but
cannot be promoted to a decomposition under all of GL(3,2).

## Interpretation

The two-dimensional residual plane is attached to the selected diagonal
Fano line. The full Fano group moves that line through its seven possible
positions. The seven conjugate S4-local planes are therefore a family of
local decompositions, not seven summands inside the same six-dimensional
module.

This is a useful distinction for Q6: a channel-local S4 decomposition must
not be mistaken for an invariant of the full independent GL(3,2) action.
No identification with a continuous Jitterbug mode, Vesica phase, spin
degree of freedom, or Q6 factor is claimed.

## Epistemic status

- EXACT_INTEGER_CERTIFICATE: explicit projector and symmetry-breaking matrix.
- EXACT_2_TRANSITIVITY_ARGUMENT: irreducibility of the full centered Fano module.
- OPEN: continuous geometric realization and Q6-channel interpretation.

## Reproduction

~~~bash
python -m unittest tests.test_t303o_full_fano_symmetry_breaks_s4_residual_plane -v
python scripts/audit_t303o_full_fano_symmetry_breaks_s4_residual_plane.py
~~~

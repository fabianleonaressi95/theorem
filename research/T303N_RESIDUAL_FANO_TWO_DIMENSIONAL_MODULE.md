# T303n — The residual Fano module: an exact 1+2 decomposition

## Starting point

T303m constructs an equivariant isometric embedding
A/4 : R^3 -> 1^perp subset R^7
for the signed-coordinate S4 action, with A^T A=16 I_3 and P(g)A=A D(g).
The centered Fano permutation module has dimension six. Its orthogonal
complement to im(A) therefore has dimension three.

This note identifies that residual module exactly.

## The fixed line

Order the seven nonzero F_2^3 points as
001, 010, 011, 100, 101, 110, 111.
The diagonal Fano line consists of the three even-parity nonzero points
011, 101, 110. Its complement is the four-point odd-parity cap.

The S4 subgroup preserves both sets. The vector
w=(-3,-3,4,-3,4,4,-3)^T
is constant on each of these two orbits, has coordinate sum zero, and is
fixed by S4. Its squared norm is 84. It spans the unique trivial summand
inside the centered Fano module.

## Exact orthogonal projectors

Let J_7 be the all-ones matrix and let A be the T303m 7-by-3 integer
intertwiner. The orthogonal projection onto the residual three-space is

P_res = I_7 - (1/7)J_7 - (1/16)AA^T.

The projection onto the fixed line is

P_1 = (1/84)ww^T.

Therefore the remaining two-dimensional projection is

P_2 = P_res - P_1.

All three are exact rational matrices. They satisfy
P_res^2=P_res, P_1^2=P_1, P_2^2=P_2,
P_res P_1=P_1, P_1 P_2=0,
tr(P_res)=3, tr(P_1)=1, tr(P_2)=2.

For every one of the 24 elements g in S4, with seven-point permutation
matrix P(g), the projectors are invariant:
P(g)P_iP(g)^T=P_i, for i=res,1,2.

## The residual two-dimensional representation

The character of the two-dimensional image of P_2, on the S4 classes
1, (12), (12)(34), (123), (1234), is

chi_2 = [2, 0, 2, -1, 0].

This is the irreducible two-dimensional representation of S4. Thus the
orthogonal complement of the T303m panel image is not an unexplained
three-space: it splits canonically under this S4 as

R^3_residual = R w ⊕ V_2.

Equivalently, the centered Fano module decomposes as

V_Fano,6 = V_panel,3 ⊕ 1 ⊕ 2.

The decomposition is orthogonal and is specified by exact rational
projectors, not by numerical eigenvectors.

## Scope

This is a finite representation-theoretic result for the T303e S4 subgroup.
It does not yet identify the 2D component with a continuous Jitterbug
degree of freedom, a Vesica phase, a spin axis, or one of the two independent
Q6 factors. Those identifications require additional equivariant maps and
must not be inferred from dimension matching alone.

## Epistemic status

- EXACT_RATIONAL_PROJECTOR_CERTIFICATE: residual 3D projection and 1+2 split.
- EXACT_CHARACTER_CERTIFICATE: the residual 2D module has irreducible S4 character.
- OPEN: geometric/physical interpretation and extension from S4 to the full
  independent GL(3,2) x GL(3,2) action.

## Reproduction

~~~bash
python -m unittest tests.test_t303n_residual_fano_two_dimensional_module -v
python scripts/audit_t303n_residual_fano_two_dimensional_module.py
~~~

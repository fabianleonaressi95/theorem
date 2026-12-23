# T316 — Factor exchange on the relative Q6 complex

Let X = ∂I⁶ and K = ∂I³_L × ∂I³_R. The coordinate block permutation
S(x_L,x_R) = (x_R,x_L) preserves X and K, hence induces a map of the
relative cellular chain complex C_*(X,K).

## Orientation convention

A cubical cell has p free coordinates in the left block and q free
coordinates in the right block. Reordering its oriented free-coordinate
axes after exchanging the two blocks contributes the Koszul sign
[
S[c_L	imes c_R] = (-1)^{pq}[c_R	imes c_L].
]
This is the sign of the permutation moving the p left axes past the q
right axes. It is an orientation sign on each cell, not an additional
global sign attached to the ambient 6-dimensional block permutation.

## Exact chain-level checks

The audit checks, cell by cell and in degrees 1 through 5:

- S preserves the subcomplex K and the relative cell basis;
- S∂ = ∂S in the relative quotient;
- S² = id on every relative cell.

These are EXACT_COMBINATORIAL checks using integer coefficients.

## Induced action on the explicit relative homology bases

Using the representatives from the preceding T316 audit,
[
z^A_3=[(-1,-1,-1;0,0,0)],qquad
z^B_3=[(0,0,0;-1,-1,-1)],
]
and
[
z^A_5=(partial I^3_L)	imes I^3_R,qquad
z^B_5=I^3_L	imes(partial I^3_R),
]
the free-coordinate bidegrees are (0,3) for z³ representatives and
(2,3)/(3,2) termwise for the z⁵ representatives. The corresponding
Koszul signs are all +1. Therefore
[
S(z^A_3)=z^B_3,quad S(z^B_3)=z^A_3,
]
[
S(z^A_5)=z^B_5,quad S(z^B_5)=z^A_5.
]
In the ordered bases (A,B), both induced matrices are
[
egin{pmatrix}0&1\\1&0\end{pmatrix}.
]

The factor exchange is an involution, so its ± eigenspaces over Q each
have dimension one in H₃ and one in H₅. This is a consequence of the
displayed exact swap matrices.

## Scope

This proves the factor-exchange symmetry of the specified relative
cellular pair and its action on the four explicit relative generators.
It does not identify this relative complex with the full Q6 chain
complex and does not establish a global Q6 chain equivalence or
continuous mechanical kinematics.

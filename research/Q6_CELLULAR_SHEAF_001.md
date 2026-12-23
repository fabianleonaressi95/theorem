# T-Q6-SHEAF-001 — Explicit equivariant cellular local systems

## Scope

This experiment upgrades the existing rank-two vertex sheaf to an explicit
cellular cochain complex on the complete 2-skeleton of the six-cube:

| Cells | Count | Rank-two cochains |
|---|---:|---:|
| vertices | 64 | 128 |
| edges | 192 | 384 |
| square faces | 240 | 480 |

The code uses the cubical local-system convention in which each coordinate
direction has an invertible transport matrix (T_i). For an oriented edge
from (v) to (v+e_i),

[
(d_0x)_i(v)=T_i x(v)-x(v+e_i).
]

For a square in directions (i<j), with base vertex (v),

[
(d_1y)_{ij}(v)=T_i y_j(v)-y_j(v+e_i)
               -T_j y_i(v)+y_i(v+e_j).
]

All four terms are expressed in the frame at the top corner. Therefore

[
d_1d_0x=(T_iT_j-T_jT_i)x(v)=0
]

when the six transports commute. This is the flatness/compatibility condition,
not a property of arbitrary independent edge matrices.

## Three comparisons

1. Scalar trivial system: rank one, all (T_i=1).
2. Rank-two trivial system: all (T_i=I_2).
3. Rank-two flat nontrivial systems: commuting diagonal (GL(2,mathbb R))
   transports. The isotropic choice (T_i=mathrm{diag}(2,3)) is invariant
   under the full coordinate-permutation group (S_6). The anisotropic
   assignment (T_i=mathrm{diag}(s_i,s_i^{-1})) is not fully (S_6)-equivariant
   unless all (s_i) coincide.

The isotropic example is nontrivial as a local system (there are no nonzero
global parallel sections because neither diagonal entry is 1), yet it is flat:
all 240 square holonomies are the identity.

## Operators and tests

The implementation assembles sparse (d_0,d_1) and

[
L_0=d_0^T d_0,quad
L_1=d_0d_0^T+d_1^Td_1,quad
L_2=d_1d_1^T.
]

Tests check cell/cochain dimensions, (d_1d_0=0), rejection of noncommuting
transports, (S_6)-equivariance in the isotropic case, symmetry and
positive-semidefiniteness of the Hodge Laplacians, and the zero-dimensional
(H^0) of the chosen nontrivial rank-two local system.

## Gauge and curvature boundary

A change of stalk frames acts on edge transports by endpoint conjugation
(T'_i(v)=G_{v+e_i}T_iG_v^{-1}). The coboundary is gauge-covariant. Ordinary
Euclidean spectra are invariant under orthogonal frame changes; under general
(GL(r)) frame changes the inner products must be transported as well, so
one must not claim naive spectral gauge invariance.

Because the complex is flat, local square holonomy is trivial. A model with
nontrivial face holonomy cannot simultaneously use this flat local-system
coboundary with (d_1d_0=0); it needs a separately defined curved connection
and a corresponding curvature term. This is deliberately deferred.

## Epistemic status

- Cell counts and dimensions: exact combinatorics.
- Formula (d_1d_0=0): algebraic identity under commuting transports.
- Sparse matrix residuals and numerical ranks/eigenvalues: NUMERIC.
- Full (GL(3,2)\times GL(3,2)) equivariance: OPEN; this first experiment certifies
  only the coordinate-permutation (S_6) subgroup.
- Curved face-holonomy extension and degree-one Bochner–Weitzenböck formula: OPEN.

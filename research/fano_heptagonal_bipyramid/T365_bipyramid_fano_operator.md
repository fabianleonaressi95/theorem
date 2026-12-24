# T365 — Bipyramid-to-Fano operator: exact rank and obstruction

**Status: exact rational linear-algebra certificate.** This note constructs the
operator suggested by the T364 face-to-line correspondence and records its
precise image and kernel. It does not identify this operator with the Fano
incidence matrix.

## 1. Oriented bipyramid chain complex

Let the bipyramid have apices (N,S), equatorial vertices (v_i), and
indices (i\in\mathbb Z/7\mathbb Z). Orient equatorial edges from
(v_i) to (v_{i+1}), north spokes from (N) to (v_i), and south spokes
from (S) to (v_i).

Orient the north and south faces coherently by
[
F_i^N=[N,v_i,v_{i+1}],\qquad
F_i^S=[S,v_{i+1},v_i].
]
The boundary formulas are
[
\partial F_i^N=[N,v_i]+[v_i,v_{i+1}]-[N,v_{i+1}],
]
[
\partial F_i^S=[S,v_{i+1}]-[v_i,v_{i+1}]-[S,v_i].
]
The executable audit builds the integer matrices
(\partial_2:C_2\to C_1) (21 by 14) and
(\partial_1:C_1\to C_0) (9 by 21), and checks
(\partial_1\partial_2=0).

## 2. Face-pairing map and the operator

T364 associates both faces above the equatorial edge
([v_i,v_{i+1}]) to the same Singer-indexed Fano line (L_i).
On face cochains define
[
P:C^2\longrightarrow\mathbb Q^7,qquad
(Pu)_i=u(F_i^N)+u(F_i^S).
]
Thus every Fano-line coordinate has exactly two face preimages.

The coboundary (\delta_1=\partial_2^T) maps edge cochains to face
cochains. The induced edge-to-line operator is
[
T=P\delta_1:\mathbb Q^{21}\longrightarrow\mathbb Q^7.
]
For an edge cochain (z), direct substitution of the two oriented face
boundaries gives
[
(Tz)_i=z(N,v_i)-z(N,v_{i+1})
       +z(S,v_{i+1})-z(S,v_i).
]
The equatorial-edge terms cancel exactly.

## 3. Factorization, image, and kernel

Define the spoke-contrast map
[
Cz=(z(N,v_i)-z(S,v_i))_{i=0}^6
]
and the cyclic difference operator
[
(Dc)_i=c_i-c_{i+1}.
]
Then the exact matrix identity is
[
\boxed{T=DC}.
]

The cycle difference matrix (D) has rank 6 and image
[
\operatorname{im}D=
\{w\in\mathbb Q^7:\sum_i w_i=0\}.
]
The contrast map (C) has rank 7, so
[
\boxed{\operatorname{rank}T=6},\qquad
\boxed{\dim\ker T=21-6=15}.
]
More explicitly,
[
\ker T=
\{z:\ z(N,v_i)-z(S,v_i)\text{ is independent of }i\}.
]
The seven equatorial-edge coordinates are unrestricted. The image is
exactly the six-dimensional augmentation subspace of line-indexed
coordinates:
[
\boxed{\operatorname{im}T=
\{w\in\mathbb Q^7:\sum_iw_i=0\}}.
]
In particular, the seven output coordinates always satisfy one linear
relation. This is stronger than merely observing that their sum vanishes:
the exact rank computation proves there are no further independent
relations.

## 4. What this does — and does not — identify

The output coordinates are indexed by the seven Fano lines using the
Singer correspondence from T364. But (T) is a (7\times21) operator
whose image has dimension 6. It is **not** the (7\times7) Fano
point-line incidence matrix (B), which is invertible over
\(\mathbb Q\) because (BB^T=2I+J) has eigenvalues 9 and 2.

Thus this construction gives a genuine exact linear operator from
bipyramid edge cochains to Fano-line-indexed coordinates, together with
a rank-six obstruction to identifying its image with all of
\(\mathbb Q^7\). It does not provide a Q6-to-bipyramid cellular map,
a Hodge-Laplacian intertwiner, or a curvature statement.

## 5. Reproduction

From the repository root:
```bash
python -m unittest discover -s research/fano_heptagonal_bipyramid -v
python research/fano_heptagonal_bipyramid/bipyramid_fano_operator.py
```
The test and certificate use only the Python standard library and exact
integer/rational arithmetic.

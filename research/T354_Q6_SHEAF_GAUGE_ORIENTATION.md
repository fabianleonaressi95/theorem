# T354 — Q6 sheaf gauge covariance and orientation invariance

This extension starts from the already merged Q6/Borgi graph-sheaf operator
(PR #1881). It does not duplicate the Q6 cell enumerator or the established
covariant D0 convention.

## Gauge transformation

For an orthogonal change of frame (G_v) at each vertex stalk, the canonical
edge transport transforms as

[
T'_{u\to v}=G_v T_{u\to v}G_u^{-1}
            =G_v T_{u\to v}G_u^T.
]

A vertex cochain transforms by (x'_v=G_vx_v). The edge coboundary transforms
in the target edge frame, so its norm/energy is unchanged. The degree-zero
sheaf Laplacian is covariant:

[
L' x' = G(Lx),qquad L'=G L G^{-1}.
]

The implementation restricts to orthogonal gauges because the existing
Q6BinocularSheaf stores orthogonal transports and uses Euclidean stalk
inner products. General GL(r) gauge changes require transforming the stalk
inner products and adjoints; they are not claimed here.

## Orientation reversal

For canonical edge (u<v), the current convention is

[
(D_0x)_e=x_v-T_{u\to v}x_u.
]

Reversing the edge gives (x_u-T_{u\to v}^{-1}x_v), which is the old edge
residual multiplied by (-T_{u\to v}^{-1}). For orthogonal transport this
is an orthogonal change of edge-stalk coordinates. Therefore (D_0^*D_0)
and the edge energy are unchanged.

## Exact scope and status

Tests use signed-permutation orthogonal matrices and integer-valued cochains,
so the covariance and orientation regressions are exact in binary arithmetic.

- **EXACT_ALGEBRAIC:** gauge transformation law and orientation-change law.
- **EXACT_CERTIFICATE (CI pending):** implementation regression for the
  finite rank-two Q6 example, once the new workflow passes.
- **OPEN:** non-orthogonal gauge covariance with transported inner products;
  square-stalk/higher-order sheaf extension; equivariant curved-connection
  classification; learned end-to-end benchmark.

The degree-zero graph-sheaf result does not imply (D_1D_0=0) for curved
connections. The Q6 face-holonomy obstruction remains separate and must be
preserved in any higher-order extension.

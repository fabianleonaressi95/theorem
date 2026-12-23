# T355 — Gauge covariance on Q6 edges, squares and curvature

T354 establishes the degree-zero gauge action and orientation invariance.
T355 extends the same frame-change bookkeeping to the existing Q6 face
operator (D_1) and square holonomy, reusing the canonical operators in
`src/q6_degree_one_cubical_weitzenboeck.py).

## Stalk frame conventions

- Vertex cochain: (x_v\mapsto G_vx_v).
- Canonical edge (u<v): edge stalk is in the target frame (v), hence
  (y_{uv}\mapsto G_vy_{uv}).
- Canonical square (f=(v_0,v_1,v_2,v_3)): face stalk is in the base frame
  (v_0), hence (z_f\mapsto G_{v_0}z_f).

For orthogonal vertex gauges, the restriction transports transform by
(T'_{u\to v}=G_vT_{u\to v}G_u^T). The expected covariance laws are

[
D'_0,G_0=G_1D_0,\qquad D'_1,G_1=G_2D_1,
]

and therefore

[
D'_1D'_0,G_0=G_2D_1D_0.
]

The final identity is important: for curved connections (D_1D_0) is a
holonomy defect, not zero. Gauge covariance preserves that obstruction; it
does not erase it.

Each square holonomy transforms by conjugation at its base vertex:
(H'_f=G_{v_0}H_fG_{v_0}^{-1}). Its Frobenius curvature energy is invariant
under these orthogonal gauges.

## Verification scope

Tests use signed-permutation orthogonal matrices and integer cochains, so
the matrix covariance checks are exact in binary arithmetic.

- **EXACT_ALGEBRAIC:** transformation laws above.
- **EXACT_CERTIFICATE (CI pending):** implementation checks for all 240
  Q6 squares and all 192 edges once CI passes.
- **OPEN:** general non-orthogonal gauges with transported inner products;
  cellular sheaf extension with face stalk restrictions compatible with
  composition; learned higher-order network and benchmark.

This is still a covariant connection complex on the Q6 2-skeleton, not a
claim that a curved connection defines an ordinary cellular sheaf with
invertible face restrictions.

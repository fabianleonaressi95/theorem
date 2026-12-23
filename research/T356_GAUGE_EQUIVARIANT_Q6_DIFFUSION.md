# T356 — A gauge-equivariant nonlinear Q6 diffusion layer

T356 turns the verified operator covariance from T354/T355 into a minimal
nonlinear feature-propagation layer.

For a vertex feature (x_v\in\mathbb R^r), first compute

[
z_v=a x_v-b(L_Fx)_v,
]

then apply an invariant scalar gate

[
y_v=\sigma(c\lVert z_v\rVert+d)z_v.
]

If (G_v\in O(r)), the Q6 transport is changed by
(T'_{u\to v}=G_vT_{u\to v}G_u^T), and (x'_v=G_vx_v), then
(L'_Fx'=G L_Fx). The Euclidean norm is invariant, so the scalar gate is
unchanged and (y'_v=G_vy_v).

This design deliberately avoids coordinatewise ReLU and fixed vector biases:
they are not equivariant under arbitrary orthogonal changes of stalk frame.

Mass normalization is restricted to a positive scalar per vertex, acting as
(m_v I_r) on the stalk. A different mass for each coordinate would select
a preferred frame and break O(r)-gauge covariance.

## Status

- **EXACT_ALGEBRAIC:** equivariance of the layer follows from the covariance
  of the sheaf Laplacian and invariance of the stalk norm.
- **NUMERIC / CI:** implementation regression on deterministic curved
  rank-two Q6 connections and nonconstant vertex gauges.
- **OPEN:** training, task benchmarks, comparison with Borgi's complete
  Sheaf-MPNN/PolyNSD implementations, learned face-stalk messages, and
  higher-order nonlinear propagation.

This is a minimal research prototype, not a trained or benchmarked neural
network and not a claim of superiority over Borgi's methods.

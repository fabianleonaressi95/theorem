"""A minimal O(r)-gauge-equivariant nonlinear diffusion layer on Q6.

The layer uses scalar coefficients and a norm gate. It intentionally avoids
coordinatewise ReLU and fixed vector biases, neither of which is equivariant
under arbitrary orthogonal changes of stalk frame.
"""
from __future__ import annotations

import numpy as np

from src.q6_sheaf_mpnn_local import apply_q6_sheaf_laplacian_local


def q6_gauge_equivariant_diffusion_layer(
    x: np.ndarray,
    links: object,
    *,
    self_weight: float = 1.0,
    diffusion_weight: float = 0.1,
    gate_scale: float = 1.0,
    gate_bias: float = 0.0,
    masses: np.ndarray | None = None,
) -> np.ndarray:
    """Apply one nonlinear gauge-equivariant Q6 sheaf-diffusion layer.

    For each vertex v:
        z_v = a x_v - b (L_F x)_v
        y_v = sigmoid(c ||z_v|| + d) z_v.

    The gate is a scalar invariant under O(r), so y transforms as a stalk
    vector. Mass normalization is restricted to one positive scalar per
    vertex (isotropic within each stalk); coordinate-dependent masses would
    break general O(r) gauge covariance.
    """
    values = np.asarray(x, dtype=float)
    if values.ndim != 2 or values.shape[0] != 64 or values.shape[1] < 1:
        raise ValueError("x must have shape (64,r) with r >= 1")
    if not np.all(np.isfinite(values)):
        raise ValueError("x must contain only finite values")
    scalars = (self_weight, diffusion_weight, gate_scale, gate_bias)
    if not all(np.isfinite(value) for value in scalars):
        raise ValueError("all layer coefficients must be finite")

    if masses is not None:
        m = np.asarray(masses, dtype=float)
        if m.shape not in ((64,), (64, 1)):
            raise ValueError("gauge-equivariant masses must have shape (64,) or (64,1)")
        if not np.all(np.isfinite(m)) or np.any(m <= 0):
            raise ValueError("all masses must be finite and strictly positive")

    lap = apply_q6_sheaf_laplacian_local(values, links, masses)
    z = float(self_weight) * values - float(diffusion_weight) * lap
    norms = np.linalg.norm(z, axis=1)
    logits = float(gate_scale) * norms + float(gate_bias)
    gates = 1.0 / (1.0 + np.exp(-np.clip(logits, -60.0, 60.0)))
    return gates[:, None] * z

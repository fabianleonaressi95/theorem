"""Algebraic polarization audit for the PSU two-sheet second-order source.

This checks identities for a generic symmetric bilinear map. It does NOT
construct an Einstein tensor, matter model, throat solution, or T x T
geometric sampling map.
"""
from __future__ import annotations

import json
import numpy as np


def symmetric_bilinear(seed: int = 20261207, dimension: int = 8):
    """Return a deterministic symmetric bilinear map R^n x R^n -> R^n."""
    rng = np.random.default_rng(seed)
    tensor = rng.normal(size=(dimension, dimension, dimension))
    # B(x,y)_i = tensor[i,j,k] x_j y_k: symmetry is in axes j and k.
    tensor = 0.5 * (tensor + tensor.swapaxes(1, 2))

    def B(x, y):
        x = np.asarray(x, dtype=float)
        y = np.asarray(y, dtype=float)
        if x.shape != (dimension,) or y.shape != (dimension,):
            raise ValueError(f"inputs must have shape ({dimension},)")
        return np.einsum("ijk,j,k->i", tensor, x, y)

    return B


def polarization_residuals(seed: int = 20261207, dimension: int = 8):
    """Check common/relative polarization identities and pure-relative parity."""
    rng = np.random.default_rng(seed + 1)
    B = symmetric_bilinear(seed, dimension)
    wc = rng.normal(size=dimension)
    wr = rng.normal(size=dimension)

    source_plus = B(wc + wr, wc + wr)
    source_minus = B(wc - wr, wc - wr)
    common_direct = 0.5 * (source_plus + source_minus)
    relative_direct = 0.5 * (source_plus - source_minus)
    common_polarized = B(wc, wc) + B(wr, wr)
    relative_polarized = 2.0 * B(wc, wr)

    pure_plus = B(wr, wr)
    pure_minus = B(-wr, -wr)
    pure_common = 0.5 * (pure_plus + pure_minus)
    pure_relative = 0.5 * (pure_plus - pure_minus)

    return {
        "common_identity_residual": float(np.linalg.norm(common_direct - common_polarized)),
        "relative_identity_residual": float(np.linalg.norm(relative_direct - relative_polarized)),
        "pure_relative_common_norm": float(np.linalg.norm(pure_common)),
        "pure_relative_difference_norm": float(np.linalg.norm(pure_relative)),
        "pure_relative_evenness_residual": float(np.linalg.norm(pure_plus - pure_minus)),
        "status": "PASS",
        "epistemic_status": "ALGEBRAIC_POLARIZATION_ONLY",
        "not_established": [
            "Einstein tensor quadratic source for the PSU metric",
            "matter stress-energy through second order",
            "continuum throat regularity or junction conditions",
            "geometric map from T x T states to continuum fields",
            "nonzero Q6 mixed-sector response or physical kappa_49",
        ],
    }


if __name__ == "__main__":
    result = polarization_residuals()
    tol = 1e-11
    for key in ("common_identity_residual", "relative_identity_residual",
                "pure_relative_difference_norm", "pure_relative_evenness_residual"):
        if result[key] > tol:
            raise SystemExit(f"{key} exceeds tolerance: {result[key]}")
    print(json.dumps(result, indent=2, sort_keys=True))

"""Gauge actions on Q6 edge and square cochains.

Edge cochains use the target frame of the canonical edge u<v. Square
cochains use the first-vertex frame of the canonical oriented square.
"""
from __future__ import annotations

from collections.abc import Mapping
import numpy as np

from src.q6_sheaf_gauge import _gauges_array
from src.q6_sheaf_vision import q6_edges, q6_squares


def gauge_transform_edge_cochain(y: np.ndarray, gauges: Mapping[int, object]) -> np.ndarray:
    """Apply the induced gauge G_v to the edge stalk of each canonical u<v edge."""
    values = np.asarray(y, dtype=float)
    was_flat = values.ndim == 1
    if was_flat:
        if values.size % (192 * 1):
            raise ValueError("flattened edge cochain has invalid length")
        if values.size == 0:
            raise ValueError("edge cochain must be nonempty")
        # Infer rank from the number of canonical Q6 edges.
        if values.size % 192:
            raise ValueError("flattened edge cochain length must be divisible by 192")
        values = values.reshape(192, values.size // 192)
    if values.ndim != 2 or values.shape[0] != 192 or values.shape[1] < 1:
        raise ValueError("edge cochain must have shape (192,r) or flattened shape (192*r,)")
    if not np.all(np.isfinite(values)):
        raise ValueError("edge cochain entries must be finite")
    frames = _gauges_array(gauges, values.shape[1])
    transformed = np.stack([frames[v] @ values[i] for i, (_u, v, _axis) in enumerate(q6_edges())])
    return transformed.reshape(-1) if was_flat else transformed


def gauge_transform_face_cochain(z: np.ndarray, gauges: Mapping[int, object]) -> np.ndarray:
    """Apply the induced gauge G_base to each square stalk at its first vertex."""
    values = np.asarray(z, dtype=float)
    was_flat = values.ndim == 1
    if was_flat:
        if values.size == 0 or values.size % 240:
            raise ValueError("flattened face cochain length must be a positive multiple of 240")
        values = values.reshape(240, values.size // 240)
    if values.ndim != 2 or values.shape[0] != 240 or values.shape[1] < 1:
        raise ValueError("face cochain must have shape (240,r) or flattened shape (240*r,)")
    if not np.all(np.isfinite(values)):
        raise ValueError("face cochain entries must be finite")
    frames = _gauges_array(gauges, values.shape[1])
    transformed = np.stack([frames[face[0]] @ values[i] for i, face in enumerate(q6_squares())])
    return transformed.reshape(-1) if was_flat else transformed

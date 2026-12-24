"""Gauge covariance and orientation changes for the Q6 graph sheaf.

The gauge group is the product of orthogonal changes of frame at the 64
vertex stalks. Edge stalks are represented in the target-vertex frame of
the canonical orientation u<v.
"""
from __future__ import annotations

from collections.abc import Mapping
from typing import Any

import numpy as np

from src.q6_sheaf_vision import Q6BinocularSheaf, q6_edges


def _gauges_array(gauges: Mapping[int, Any], rank: int) -> dict[int, np.ndarray]:
    if not isinstance(gauges, Mapping) or set(gauges) != set(range(64)):
        raise ValueError("gauges must provide exactly one frame matrix per Q6 vertex")
    result: dict[int, np.ndarray] = {}
    identity = np.eye(rank)
    for vertex, raw in gauges.items():
        G = np.asarray(raw, dtype=float)
        if G.shape != (rank, rank) or not np.all(np.isfinite(G)):
            raise ValueError(f"gauge at vertex {vertex} must be a finite ({rank},{rank}) matrix")
        if not np.allclose(G.T @ G, identity, atol=1e-12, rtol=1e-12):
            raise ValueError(f"gauge at vertex {vertex} must be orthogonal")
        result[vertex] = G
    return result


def gauge_transform_cochain(x: np.ndarray, gauges: Mapping[int, Any]) -> np.ndarray:
    """Change each vertex coordinate by x'_v = G_v x_v."""
    values = np.asarray(x, dtype=float)
    was_flat = values.ndim == 1
    if was_flat:
        if values.size % 64:
            raise ValueError("flattened cochain length must be divisible by 64")
        values = values.reshape(64, values.size // 64)
    if values.ndim != 2 or values.shape[0] != 64 or values.shape[1] < 1:
        raise ValueError("cochain must have shape (64,r) or flattened shape (64*r,)")
    if not np.all(np.isfinite(values)):
        raise ValueError("cochain entries must be finite")
    frames = _gauges_array(gauges, values.shape[1])
    transformed = np.stack([frames[v] @ values[v] for v in range(64)])
    return transformed.reshape(-1) if was_flat else transformed


def gauge_transform_sheaf(
    sheaf: Q6BinocularSheaf, gauges: Mapping[int, Any]
) -> Q6BinocularSheaf:
    """Return T'_(u->v) = G_v T_(u->v) G_u^{-1} for orthogonal gauges."""
    if not isinstance(sheaf, Q6BinocularSheaf):
        raise TypeError("sheaf must be a Q6BinocularSheaf")
    first = next(iter(sheaf.transports.values()))
    rank = len(first)
    frames = _gauges_array(gauges, rank)
    transformed = {}
    for u, v, _axis in q6_edges():
        T = np.asarray(sheaf.transports[(u, v)], dtype=float)
        T_new = frames[v] @ T @ frames[u].T
        transformed[(u, v)] = tuple(tuple(float(z) for z in row) for row in T_new)
    return Q6BinocularSheaf(transformed)


def assemble_q6_covariant_d0_oriented(
    links: Any, rank: int, reversed_edges: set[tuple[int, int]] | None = None
) -> np.ndarray:
    """Assemble D0 after independently reversing any chosen edge orientations.

    Canonical edge (u,v), u<v, has block [-T, I]. Its reversed version is
    [I, -T^{-1}], i.e. x_u - T^{-1}x_v. The edge-stalk coordinate change
    is -T^{-1}; for orthogonal Q6 connections this is an isometry.
    """
    if rank < 1:
        raise ValueError("rank must be positive")
    transports = getattr(links, "transports", links)
    if not isinstance(transports, Mapping):
        raise TypeError("links must be a Q6BinocularSheaf or transport mapping")
    expected = {(u, v) for u, v, _ in q6_edges()}
    if set(transports) != expected:
        raise ValueError("links must contain exactly one canonical transport per Q6 edge")
    reversed_set = set() if reversed_edges is None else set(reversed_edges)
    if not reversed_set <= expected:
        raise ValueError("reversed_edges must be a subset of canonical Q6 edges")

    d0 = np.zeros((192 * rank, 64 * rank), dtype=float)
    for edge_index, (u, v, _axis) in enumerate(q6_edges()):
        T = np.asarray(transports[(u, v)], dtype=float)
        if T.shape != (rank, rank) or not np.all(np.isfinite(T)):
            raise ValueError(f"transport {(u, v)} must be finite with shape ({rank},{rank})")
        rows = slice(edge_index * rank, (edge_index + 1) * rank)
        cols_u = slice(u * rank, (u + 1) * rank)
        cols_v = slice(v * rank, (v + 1) * rank)
        if (u, v) in reversed_set:
            d0[rows, cols_u] = np.eye(rank)
            d0[rows, cols_v] = -np.linalg.inv(T)
        else:
            d0[rows, cols_u] = -T
            d0[rows, cols_v] = np.eye(rank)
    return d0

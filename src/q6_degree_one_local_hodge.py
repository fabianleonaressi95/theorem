"""Matrix-free degree-one covariant Hodge Laplacian on the Q6 2-skeleton.

For rank-two orthogonal edge transports, this applies
    Delta_1 = D0 D0^T + D1^T D1
by edge/face-local gather-scatter operations.  The face operator is the
existing path-transported boundary convention in
src.q6_degree_one_cubical_weitzenboeck.  Curvature is allowed: D1 D0 is
reported as a face-holonomy defect and is not forced to vanish.
"""
from __future__ import annotations

from typing import Any
import numpy as np

from src.q6_sheaf_vision import Q6BinocularSheaf, q6_edges, q6_squares


def _transport(sheaf: Q6BinocularSheaf, source: int, target: int) -> np.ndarray:
    return np.asarray(sheaf.transport(source, target), dtype=float)


def _face_blocks(sheaf: Q6BinocularSheaf, face: tuple[int, int, int, int],
                 edge_index: dict[tuple[int, int], int]):
    """Yield the four 2x2 blocks of one row block of the established D1."""
    path = tuple(face)
    prefix_to_base = np.eye(2)
    for s in range(3):
        a, b = path[s], path[s + 1]
        lo, hi = sorted((a, b))
        ei = edge_index[(lo, hi)]
        oriented_from_canonical = (
            np.eye(2) if a < b else -_transport(sheaf, a, b)
        )
        edge_to_base = prefix_to_base @ _transport(sheaf, b, a)
        yield ei, edge_to_base @ oriented_from_canonical
        prefix_to_base = edge_to_base

    a, b = path[3], path[0]
    lo, hi = sorted((a, b))
    ei = edge_index[(lo, hi)]
    closing = np.eye(2) if a < b else -_transport(sheaf, a, b)
    yield ei, closing


def apply_q6_degree_one_hodge_local(
    edge_cochain: np.ndarray,
    sheaf: Q6BinocularSheaf,
) -> np.ndarray:
    """Apply Delta_1 locally to a rank-two Q6 edge cochain.

    Accepts shape (192,2) or flattened shape (384,), returning the same
    shape.  No dense D0/D1 matrix is assembled.
    """
    raw = np.asarray(edge_cochain, dtype=float)
    was_flat = raw.ndim == 1
    if was_flat:
        if raw.size != 384:
            raise ValueError("flattened edge cochain must have length 384")
        values = raw.reshape(192, 2)
    elif raw.shape == (192, 2):
        values = raw
    else:
        raise ValueError("edge_cochain must have shape (192,2) or (384,)")
    if not np.all(np.isfinite(values)):
        raise ValueError("edge_cochain must be finite")

    edges = q6_edges()
    edge_index = {(u, v): i for i, (u, v, _axis) in enumerate(edges)}

    # D0 D0^T: first gather D0^T y at vertices, then scatter D0.
    vertex_acc = np.zeros((64, 2), dtype=float)
    for ei, (u, v, _axis) in enumerate(edges):
        T = _transport(sheaf, u, v)
        vertex_acc[u] -= T.T @ values[ei]
        vertex_acc[v] += values[ei]

    result = np.zeros((192, 2), dtype=float)
    for ei, (u, v, _axis) in enumerate(edges):
        T = _transport(sheaf, u, v)
        result[ei] = vertex_acc[v] - T @ vertex_acc[u]

    # D1^T D1: one face residual, scattered back to its four boundary edges.
    for face in q6_squares():
        blocks = tuple(_face_blocks(sheaf, face, edge_index))
        residual = np.zeros(2, dtype=float)
        for ei, block in blocks:
            residual += block @ values[ei]
        for ei, block in blocks:
            result[ei] += block.T @ residual

    return result.reshape(-1) if was_flat else result

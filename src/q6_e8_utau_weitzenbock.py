"""Spherical rank-two Q6 sheaf induced by a supplied 64-state S2 projection.

The 64 states remain distinct even when two states project to the same
radial direction.  The geometric transport and the Z2 fiber label are
returned separately: a collapsed base edge must not erase fiber data.

This module deliberately accepts the projection directions as input;
it does not claim that a particular E8/U_tau coordinate matrix has been
reconstructed here.
"""
from __future__ import annotations

from math import asin, atan2, sqrt
from typing import Sequence

import numpy as np

from src.q6_d6_binocular import tangent_transport
from src.q6_sheaf_vision import Q6BinocularSheaf, q6_edges
from src.q6_weitzenbock import block_bochner_weitzenboeck, dense_sheaf_laplacian
from src.q6_e8_utau_projection import exact_q6_utau_projection


def _angles(direction: np.ndarray) -> tuple[float, float]:
    x, y, z = direction
    return atan2(float(x), float(z)), asin(float(np.clip(y, -1.0, 1.0)))


def projected_edge_data(
    directions: Sequence[Sequence[float]],
    fiber_labels: Sequence[int] | None = None,
    antipodal_tol: float = 1e-10,
) -> tuple[Q6BinocularSheaf, dict[tuple[int, int], int]]:
    """Build LC transports for 64 projected rays and retain Z2 edge data.

    directions[v] is the unit S2 image of Q6 state v. Coincident rays
    are allowed (the 2-to-1 U_tau projection); antipodal neighboring rays
    are rejected because the shortest geodesic and its transport are
    not unique. fiber_labels, when supplied, must be 64 bits.
    """
    p = np.asarray(directions, dtype=float)
    if p.shape != (64, 3) or not np.all(np.isfinite(p)):
        raise ValueError("directions must be a finite 64x3 array")
    norms = np.linalg.norm(p, axis=1)
    if np.any(norms < 1e-14):
        raise ValueError("zero projected direction")
    p = p / norms[:, None]
    labels = np.zeros(64, dtype=int) if fiber_labels is None else np.asarray(fiber_labels, dtype=int)
    if labels.shape != (64,) or np.any((labels != 0) & (labels != 1)):
        raise ValueError("fiber_labels must contain 64 bits")

    angles = [_angles(row) for row in p]
    transports = {}
    fiber = {}
    for u, v, _axis in q6_edges():
        dot = float(np.clip(np.dot(p[u], p[v]), -1.0, 1.0))
        if dot <= -1.0 + antipodal_tol:
            raise ValueError(f"antipodal adjacent rays at Q6 edge {(u, v)}")
        if dot >= 1.0 - antipodal_tol:
            U = ((1.0, 0.0), (0.0, 1.0))
        else:
            U = tangent_transport(angles[u], angles[v])
        transports[(u, v)] = U
        fiber[(u, v)] = int(labels[u] ^ labels[v])
    return Q6BinocularSheaf(transports), fiber


def bochner_forman_report(sheaf: Q6BinocularSheaf) -> dict:
    """Apply the existing block Bochner--Weitzenboeck split to L=delta*delta."""
    L = dense_sheaf_laplacian(sheaf, block_size=2)
    dec = block_bochner_weitzenboeck(L, block_size=2)
    return {
        "dimension": int(L.shape[0]),
        "n_vertices": 64,
        "n_edges": 192,
        "reconstruction_error_fro": dec.reconstruction_error,
        "bochner_min_eigenvalue": dec.bochner_min_eigenvalue,
        "operator_min_eigenvalue": float(np.linalg.eigvalsh(dec.operator).min()),
        "forman_fro": float(np.linalg.norm(dec.forman, ord="fro")),
        "forman_max_abs": float(np.max(np.abs(dec.forman))),
        "square_holonomy_energy": float(sheaf.curvature_energy()),
        "orthogonal_connection_expected_forman_zero": True,
    }



def build_exact_e8_utau_sheaf() -> tuple[Q6BinocularSheaf, dict, dict]:
    """Build the spherical sheaf from the exact Q6--E8--U_tau map."""
    projection = exact_q6_utau_projection()
    sheaf, fiber_edges = projected_edge_data(
        projection["directions"], projection["fiber_labels"]
    )
    return sheaf, fiber_edges, projection

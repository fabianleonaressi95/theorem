"""Oriented two-face geometry for one embedded PSU surface.

The two labels are the two sides of the same embedded 2-surface, not
independent PSU/Anti-Twin manifolds. This module records exact discrete
geometry induced by a supplied triangulated embedding. It does not construct
a Lorentzian throat or a spin lift of the orientation reversal.
"""
from __future__ import annotations
import numpy as np


def build_oriented_two_face_surface(vertices, triangles, tolerance=1e-12):
    """Build +/- oriented face data of one triangulated surface."""
    x = np.asarray(vertices, dtype=float)
    tri = np.asarray(triangles, dtype=np.int64)
    tol = float(tolerance)
    if x.ndim != 2 or x.shape[1] != 3 or not np.all(np.isfinite(x)):
        raise ValueError("vertices must be a finite array with shape (N,3)")
    if tri.ndim != 2 or tri.shape[1] != 3:
        raise ValueError("triangles must have shape (F,3)")
    if len(tri) == 0 or np.any(tri < 0) or np.any(tri >= len(x)):
        raise ValueError("triangles must be nonempty and reference valid vertices")
    if np.any(np.sort(tri, axis=1)[:, 1:] == np.sort(tri, axis=1)[:, :-1]):
        raise ValueError("each triangle must have three distinct vertices")
    if not np.isfinite(tol) or tol <= 0:
        raise ValueError("tolerance must be positive and finite")
    p0, p1, p2 = x[tri[:, 0]], x[tri[:, 1]], x[tri[:, 2]]
    e1, e2 = p1 - p0, p2 - p0
    cross = np.cross(e1, e2)
    twice_area = np.linalg.norm(cross, axis=1)
    if np.any(twice_area <= tol):
        raise ValueError("degenerate triangles are not admissible")
    area = 0.5 * twice_area
    normal_plus = cross / twice_area[:, None]
    metric = np.empty((len(tri), 2, 2), dtype=float)
    metric[:, 0, 0] = np.einsum("fi,fi->f", e1, e1)
    metric[:, 0, 1] = metric[:, 1, 0] = np.einsum("fi,fi->f", e1, e2)
    metric[:, 1, 1] = np.einsum("fi,fi->f", e2, e2)
    face_count = len(tri)
    exchange = np.concatenate((np.arange(face_count, 2 * face_count),
                               np.arange(0, face_count)))
    return {
        "vertices": x.copy(),
        "triangles_plus": tri.copy(),
        "triangles_minus": tri[:, [0, 2, 1]],
        "pairing": np.column_stack((np.arange(face_count),
                                    np.arange(face_count, 2 * face_count))),
        "side_exchange": exchange,
        "orientation": np.concatenate((np.ones(face_count, dtype=int),
                                       -np.ones(face_count, dtype=int))),
        "area_by_face": np.stack((area, area)),
        "unit_normal_by_face": np.stack((normal_plus, -normal_plus)),
        "first_fundamental_form_by_face": np.stack((metric, metric)),
        "geometric_support_shared": True,
        "epistemic_scope": {
            "exact": ["shared embedded support", "equal induced metrics and areas",
                      "opposite oriented normals", "side exchange is an involution"],
            "convention_dependent": ["extrinsic curvature changes sign under normal reversal"],
            "not_constructed": ["finite shell thickness", "PSU-Anti-Twin spacetime map",
                "wormhole throat matching", "Lorentzian Spin/Pin lift",
                "Dirac boundary conditions", "polar charge transfer"],
        },
    }


def extrinsic_curvature_side_pair(curvature_plus):
    """Return K and -K for opposite normals, same ambient connection."""
    k = np.asarray(curvature_plus, dtype=float)
    if k.ndim < 2 or k.shape[-2:] != (2, 2) or not np.all(np.isfinite(k)):
        raise ValueError("curvature_plus must be finite with trailing shape (2,2)")
    if not np.allclose(k, np.swapaxes(k, -1, -2), atol=1e-10, rtol=1e-10):
        raise ValueError("extrinsic curvature must be symmetric")
    return np.stack((k, -k), axis=0)

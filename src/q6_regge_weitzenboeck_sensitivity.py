"""Controlled SO(3)-curvature sensitivity audit for the Q6 Weitzenboeck split.

The 10/12/15 degree targets calibrate RMS plaquette holonomy on K1. They are
NOT identified with the soccer-ball's 12-degree Regge vertex deficit. The
experiment asks only whether this independently parameterized bundle
curvature changes the interior Hodge-vs-(rough+curvature) mismatch.
"""
from __future__ import annotations

import numpy as np
from scipy.sparse import diags

from src.q6_six_dimensional_covariant import build_covariant_complex
from src.q6_six_dimensional_hodge_star import weighted_hodge_matrices
from src.q6_discrete_weitzenboeck import (
    build_independent_curvature_matrix,
    build_independent_rough_matrix,
)


def _fro(a):
    return float(np.linalg.norm(a.data))


def _sym(op, mass):
    root = diags(np.sqrt(mass), format="csr")
    invroot = diags(1.0 / np.sqrt(mass), format="csr")
    return (root @ op @ invroot).tocsr()


def _rms_plaquette_angle_degrees(c):
    angles = []
    for face in c.faces:
        hol = c.face_holonomy(face)
        cosine = np.clip((np.trace(hol) - 1.0) / 2.0, -1.0, 1.0)
        angles.append(np.degrees(np.arccos(cosine)))
    return float(np.sqrt(np.mean(np.square(angles)))) if angles else 0.0


def _calibrate_scale(target_degrees, iterations=36):
    """Choose connection amplitude giving target RMS plaquette angle on K1."""
    if target_degrees <= 0 or target_degrees >= 90:
        raise ValueError("target angle must lie strictly between 0 and 90 degrees")
    lo, hi = 0.0, 1.0
    while _rms_plaquette_angle_degrees(
        build_covariant_complex(1, connection_scale=hi)
    ) < target_degrees:
        hi *= 2.0
        if hi > 64.0:
            raise RuntimeError("could not bracket requested holonomy angle")
    for _ in range(iterations):
        mid = 0.5 * (lo + hi)
        angle = _rms_plaquette_angle_degrees(
            build_covariant_complex(1, connection_scale=mid)
        )
        if angle < target_degrees:
            lo = mid
        else:
            hi = mid
    return 0.5 * (lo + hi)


def _interior_dofs(c):
    edges = []
    for i, (p, q, _axis) in enumerate(c.edges):
        if all(0 < p[k] < c.n and 0 < q[k] < c.n for k in range(6)):
            edges.append(i)
    return np.asarray([3 * e + a for e in edges for a in range(3)], dtype=int), len(edges)


def _one_case(n, scale):
    c = build_covariant_complex(n, connection_scale=scale)
    _m0, m1, _m2, hodge = weighted_hodge_matrices(c)
    mass = m1.diagonal()
    rough_energy = build_independent_rough_matrix(c)
    rough = _sym(diags(1.0 / mass, format="csr") @ rough_energy, mass)
    curvature = _sym(build_independent_curvature_matrix(c), mass)
    split = (rough + curvature).tocsr()
    residual = (hodge - split).tocsr()
    dofs, interior_edges = _interior_dofs(c)

    def principal(a):
        return a[dofs, :][:, dofs]

    h_ii, r_ii, c_ii, e_ii = map(principal, (hodge, rough, curvature, residual))
    h_ii_norm, r_ii_norm, c_ii_norm, e_ii_norm = map(
        _fro, (h_ii, r_ii, c_ii, e_ii)
    )
    return {
        "n": int(n),
        "h": 1.0 / int(n),
        "connection_scale": float(scale),
        "rms_plaquette_holonomy_degrees": _rms_plaquette_angle_degrees(c),
        "vertices": c.vertex_count,
        "edges": c.edge_count,
        "faces": c.face_count,
        "strict_interior_edges": interior_edges,
        "strict_interior_dofs": int(dofs.size),
        "global_hodge_fro": _fro(hodge),
        "global_rough_fro": _fro(rough),
        "global_curvature_fro": _fro(curvature),
        "global_split_residual_fro": _fro(residual),
        "interior_hodge_fro": h_ii_norm,
        "interior_rough_fro": r_ii_norm,
        "interior_curvature_fro": c_ii_norm,
        "interior_residual_fro": e_ii_norm,
        "interior_relative_residual": (
            e_ii_norm / max(h_ii_norm, 1.0) if dofs.size else None
        ),
        "interior_curvature_to_hodge_ratio": (
            c_ii_norm / max(h_ii_norm, 1.0) if dofs.size else None
        ),
    }


def regge_weitzenboeck_sensitivity_report(levels=(1, 2, 3), targets=(10.0, 12.0, 15.0)):
    """Sweep calibrated bundle-curvature amplitudes and a flat control."""
    if not levels or any(int(n) != n or n < 1 for n in levels):
        raise ValueError("levels must be nonempty positive integers")
    if len(set(float(x) for x in targets)) != len(targets):
        raise ValueError("targets must be distinct")
    calibrations = {
        str(float(target)): _calibrate_scale(float(target)) for target in targets
    }
    rows = []
    for n in levels:
        rows.append({"target": "flat", "target_rms_degrees_on_K1": 0.0,
                     **_one_case(int(n), 0.0)})
        for target in targets:
            scale = calibrations[str(float(target))]
            rows.append({"target": f"{float(target):g}_deg_RMS_on_K1",
                         "target_rms_degrees_on_K1": float(target),
                         **_one_case(int(n), scale)})
    return {
        "status": "NUMERIC_CONTROLLED_SO3_CURVATURE_SENSITIVITY",
        "domain": "non-periodic Euclidean [0,1]^6",
        "connection_family": "existing smooth non-Abelian so(3) connection multiplied by a scalar amplitude",
        "calibration": "each amplitude is calibrated so K1 RMS plaquette holonomy equals the listed target angle",
        "critical_nonidentification": (
            "10/12/15 degrees are RMS SO(3) plaquette-holonomy controls, NOT "
            "the soccer-ball Regge disclination at a pentagonal vertex; no "
            "geometric map between these quantities is asserted"
        ),
        "operators": "weighted Hodge, independently assembled transported rough operator, and independent plaquette-log curvature action",
        "interior_definition": "both endpoints of an edge lie strictly inside the open cube in all six coordinates",
        "calibrated_connection_scales": calibrations,
        "rows": rows,
        "epistemic_limits": [
            "All reported residuals and norms are NUMERIC finite-matrix diagnostics.",
            "The flat row isolates the mismatch surviving at zero bundle curvature.",
            "Variation with connection amplitude establishes sensitivity only for this SO(3) connection family.",
            "This experiment does not identify the soccer-ball Regge defect with bundle holonomy.",
            "No exact discrete Weitzenboeck identity or operator convergence is proved.",
        ],
    }

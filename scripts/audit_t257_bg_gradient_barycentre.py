#!/usr/bin/env python3
"""T257-BG: gradient-barycentre law integration audit.

Reproduces the exact T098 two-circle/gradient-barycentre identities, compares
the calibrated Q6 six-neighbour least-squares gradient with the barycentric P1
vertex projection (T162 operator layer), lifts a shape gradient to a
Lorentzian tangent 2-plane, and consumes the local T146 dodecahedron--Q6
dual-barycentre chain audit. T144/T145/T146 Vesica--Q6 Laplacian records are
external-branch dependencies and are reported, not recomputed here.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from audits.purcell_swimmer_wall.q6_cut_project_interface import Q6ShapeMap
from audits.q6_barycentric_gradient_bridge import (
    audit_q6_barycentric_gradient_bridge,
    barycentric_p1_vertex_projection,
    lift_shape_gradient_to_lorentzian_4d,
    q6_square_triangulation,
)
from scripts.audit_64tg_t098_gradient_barycentre_bridge import audit as audit_t098
from scripts.audit_t146_dodecahedron_q6_dual_barycentre import audit as audit_t146

CALIBRATION = np.array([[1.0, 0.2, -0.1], [0.3, 0.8, 0.4]])
OUT_JSON = ROOT / "audits" / "T257_BG_GRADIENT_BARYCENTRE.json"
OUT_NPY = ROOT / "audits" / "T257_BG_P1_PROJECTION_MATRIX.npy"


def _p1_projection_matrix(coordinates, triangles):
    """Return the (128,64) matrix of the vertex-averaged barycentric P1 gradient."""
    mat = np.zeros((128, 64), dtype=float)
    for j in range(64):
        basis = np.zeros(64)
        basis[j] = 1.0
        grad = barycentric_p1_vertex_projection(coordinates, basis, triangles)
        mat[:, j] = grad.reshape(-1)
    return mat


def _lorentzian_lift_check():
    frame = np.array([[0.0, 0.0], [1.0, 0.0], [0.0, 1.0], [0.0, 0.0]])
    eta = np.diag([1.0, -1.0, -1.0, -1.0])
    grad2 = np.array([0.7, -1.3])
    lifted = lift_shape_gradient_to_lorentzian_4d(grad2, frame, eta)
    residual = frame.T @ eta @ lifted - grad2
    return {
        "tangent_duality_residual": float(np.linalg.norm(residual)),
        "lifted_covector": lifted.tolist(),
        "status": "EXACT_CERTIFICATE",
    }


def audit_bg():
    coordinates = Q6ShapeMap(CALIBRATION).coordinates()
    triangles = q6_square_triangulation()

    t098 = audit_t098()
    t146 = audit_t146()
    q6_affine = audit_q6_barycentric_gradient_bridge(CALIBRATION)
    nonaffine_values = np.asarray(
        [(-1.0) ** (v.bit_count()) * (1.0 + v / 64.0) for v in range(64)]
    )
    q6_nonaffine = audit_q6_barycentric_gradient_bridge(CALIBRATION, nonaffine_values)

    p1_mat = _p1_projection_matrix(coordinates, triangles)
    rng = np.random.default_rng(20261124)
    x = rng.normal(size=64)
    y = rng.normal(size=64)
    a, b = 0.37, -1.13
    linearity_residual = float(
        np.linalg.norm(
            (p1_mat @ (a * x + b * y)).reshape(64, 2)
            - (a * (p1_mat @ x).reshape(64, 2) + b * (p1_mat @ y).reshape(64, 2))
        )
    )
    affine_values = coordinates @ np.array([0.73, -1.21]) + 0.44
    affine_p1 = (p1_mat @ affine_values).reshape(64, 2)
    affine_residual = float(np.max(np.linalg.norm(affine_p1 - np.array([0.73, -1.21]), axis=1)))

    checks = {
        "t098_barycentre_grid_bijection": bool(t098["barycentre_grid"]["bijection_to_4x4x4"]),
        "t098_p1_affine_reproduction": bool(t098["p1_gradient"]["affine_coordinate_fields_reproduced_on_all_64_tetrahedra"]),
        "t098_face_boundary_identity": bool(t098["t098_face_law"]["boundary_mean_gradient_identity"]),
        "t098_two_circle_reflection": bool(t098["t098_face_law"]["two_circle_reflection_and_barycentre_separation"]),
        "q6_counts": bool(
            q6_affine["q6_vertices"] == 64
            and q6_affine["q6_edges"] == 192
            and q6_affine["q6_square_faces"] == 240
            and q6_affine["p1_triangles"] == 480
        ),
        "q6_affine_operator_commutes": bool(q6_affine["affine_patch_pass"]),
        "q6_nonaffine_defect_reported": bool(q6_nonaffine["max_operator_residual"] > 1e-6),
        "p1_projection_linear": linearity_residual < 1e-10,
        "p1_projection_affine_exact": affine_residual < 1e-9,
        "lorentzian_tangent_duality": _lorentzian_lift_check()["tangent_duality_residual"] < 1e-12,
        "t146_structural_checks_pass": bool(t146["all_structural_checks_pass"]),
    }

    return {
        "certificate": "t257_bg_gradient_barycentre",
        "scope": "gradient-barycentre law integration only; no physical Kerr/Frolov or Anti-Twin claim",
        "calibration": {
            "q6_shape_map": CALIBRATION.tolist(),
            "note": "calibrated 2D shape plane; not a physical metric or Lorentzian calibration",
        },
        "t097_barycentric_kinematic_law": {
            "status": "COVERED_BY_EXISTING_TESTS",
            "theorem": "theorems/T097-barycentric-kinematic-frank-burgers-law.md",
            "test": "tests/test_t097_barycentric_kinematic_law.py",
            "note": "polar-angle, covariance PSD/tangent and semidirect rotation-transport checks are reproduced by the existing test; not duplicated here",
        },
        "t098_two_circle_gradient_barycentre": {
            "status": "EXACT_CERTIFICATE",
            "barycentre_grid": t098["barycentre_grid"],
            "tetrahedral_moments": t098["tetrahedral_moments"],
            "p1_gradient": t098["p1_gradient"],
            "t098_face_law": t098["t098_face_law"],
            "epistemic_status": t098["epistemic_status"],
        },
        "q6_t162_barycentric_p1_vs_six_neighbour": {
            "status": "EXACT_CERTIFICATE_ON_CALIBRATED_AFFINE_PATCH__NUMERIC_OFF_PATCH",
            "affine_bridge": {
                "q6_vertices": q6_affine["q6_vertices"],
                "q6_edges": q6_affine["q6_edges"],
                "q6_square_faces": q6_affine["q6_square_faces"],
                "p1_triangles": q6_affine["p1_triangles"],
                "minimum_projected_triangle_area": q6_affine["minimum_projected_triangle_area"],
                "maximum_q6_star_condition_number": q6_affine["maximum_q6_star_condition_number"],
                "max_operator_residual": q6_affine["max_operator_residual"],
                "affine_patch_pass": q6_affine["affine_patch_pass"],
            },
            "nonaffine_bridge": {
                "max_operator_residual": q6_nonaffine["max_operator_residual"],
                "interpretation": "operator mismatch is reported, not hidden; no continuum convergence claimed",
            },
            "p1_projection_matrix": {
                "path": str(OUT_NPY.relative_to(ROOT)),
                "shape": list(p1_mat.shape),
                "rank": int(np.linalg.matrix_rank(p1_mat)),
                "max_abs_entry": float(np.max(np.abs(p1_mat))),
                "linearity_residual": linearity_residual,
                "affine_residual": affine_residual,
            },
            "lorentzian_tangent_lift": _lorentzian_lift_check(),
        },
        "t146_dodecahedron_q6_dual_barycentre": {
            "status": "EXACT_CERTIFICATE_STRUCTURAL__NUMERIC_SPECTRAL",
            "all_structural_checks_pass": bool(t146["all_structural_checks_pass"]),
            "checks": t146["checks"],
            "face_barycentre_row_sum_residual": t146["face_barycentre_row_sum_residual"],
            "barycentre_antipodal_residual": t146["face_barycentre_antipodal_residual"],
            "dodecahedron_q6_edge_chain_boundary_residual": t146["dodecahedron_q6_edge_chain_boundary_residual"],
            "dodecahedron_edge_chain_antipodal_residual": t146["dodecahedron_q6_edge_chain_antipodal_residual"],
            "dodecahedron_face_boundary_squared_zero_residual": t146["dodecahedron_face_boundary_squared_zero_residual"],
            "q6_cubical_boundary_squared_zero_residual": t146["q6_cubical_boundary_squared_zero_residual"],
            "dodecahedron_to_q6_face_fill_residual": t146["dodecahedron_to_q6_face_fill_residual"],
            "q6_square_antipodal_boundary_residual": t146["q6_square_antipodal_boundary_residual"],
            "interpretation": t146["interpretation"],
        },
        "external_t144_t145_t146_vesica_laplacian": {
            "status": "TO_RECOVER_EXTERNAL_BRANCH",
            "branch": "origin/research/t146-vesica-cycle-connection-laplacian",
            "records": [
                "T144-vesica-q6-dirichlet-commutator",
                "T145-vesica-compressed-q6-laplacian",
                "T146-vesica-cycle-connection-laplacian",
            ],
            "note": "Vesica-Q6 Dirichlet/Laplacian commutator sequence is consumed as a dependency; not recomputed in this BG operator audit",
        },
        "checks": checks,
        "epistemic_labels": {
            "PROVED": "not claimed by this audit",
            "EXACT_CERTIFICATE": ["t098_two_circle_gradient_barycentre", "q6_t162_affine_patch", "lorentzian_tangent_lift", "t146_structural_chain_identities"],
            "NUMERIC": ["q6_nonaffine_operator_residual", "t146_spectral_residuals", "p1_projection_matrix_rank"],
            "CONDITIONAL": ["q6_shape_map_calibration", "t146_selected_q6_sector_interpretation"],
            "OPEN": ["physical_gradient_barycentre_law", "Anti-Twin_transport", "600-cell_global_equivariance"],
        },
        "verification": {"result": "PASS" if all(checks.values()) else "FAIL"},
    }


def main():
    report = audit_bg()
    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    coordinates = Q6ShapeMap(CALIBRATION).coordinates()
    np.save(OUT_NPY, _p1_projection_matrix(coordinates, q6_square_triangulation()))
    print(json.dumps({"result": report["verification"]["result"], "json": str(OUT_JSON), "npy": str(OUT_NPY)}, indent=2))
    if report["verification"]["result"] != "PASS":
        sys.exit(1)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Exact 64-TG bridge between tetrahedral barycentres, P1 gradients and T098.

The 3D cell layer uses the 64 FCC/D3 tetrahedra.  The 2D T098 law is
applied only to their triangular faces as a local planar gradient /
reflected-barycentre construction; its reflected triangle is not asserted
to be another physical mesh face.
"""
from __future__ import annotations

from itertools import combinations, product
from pathlib import Path
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "scripts"
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

from audit_64tg_fcc_coordinates import build_model
from audit_64tg_ivm_tetrahedral_layers import grid_coordinate


def tetra_barycentre(vertices):
    return np.mean(np.asarray(vertices, dtype=float), axis=0)


def tetra_covariance(vertices):
    """Uniform-volume covariance of a tetrahedron about its barycentre."""
    x = np.asarray(vertices, dtype=float)
    b = x.mean(axis=0)
    centered = x - b
    return centered.T @ centered / 20.0


def p1_gradient(vertices, nodal_values):
    """Exact constant gradient of the affine P1 interpolant on a tetrahedron."""
    x = np.asarray(vertices, dtype=float)
    values = np.asarray(nodal_values, dtype=float)
    matrix = x[1:] - x[0]
    return np.linalg.solve(matrix, values[1:] - values[0])


def face_mean_gradient_boundary(vertices, nodal_values):
    """T098 boundary-flux formula for an affine scalar field on a triangle."""
    x = np.asarray(vertices, dtype=float)
    values = np.asarray(nodal_values, dtype=float)
    normal = np.cross(x[1] - x[0], x[2] - x[0])
    area = np.linalg.norm(normal) / 2.0
    unit_normal = normal / np.linalg.norm(normal)
    flux = np.zeros(3)
    for i, j in ((0, 1), (1, 2), (2, 0)):
        edge = x[j] - x[i]
        length = np.linalg.norm(edge)
        outward = np.cross(edge / length, unit_normal)
        flux += 0.5 * (values[i] + values[j]) * outward * length
    return flux / area


def t098_face_pair(vertices):
    """Construct the T098 reflected pair from one oriented equilateral face."""
    x = np.asarray(vertices, dtype=float)
    c1, c2, p_plus = x
    edge = c2 - c1
    r = np.linalg.norm(edge)
    u = edge / r
    midpoint = (c1 + c2) / 2.0
    face_normal = np.cross(c2 - c1, p_plus - c1)
    face_normal /= np.linalg.norm(face_normal)
    in_plane_perp = np.cross(face_normal, u)
    height = np.dot(p_plus - midpoint, in_plane_perp)
    assert np.isclose(abs(height), np.sqrt(3.0) * r / 2.0, atol=1e-12)
    if height < 0:
        in_plane_perp = -in_plane_perp
        height = -height
    p_plus = midpoint + height * in_plane_perp
    p_minus = midpoint - height * in_plane_perp
    q_reflection = np.eye(3) - 2.0 * np.outer(in_plane_perp, in_plane_perp)
    b_plus = (c1 + c2 + p_plus) / 3.0
    b_minus = (c1 + c2 + p_minus) / 3.0
    return {
        "r": r,
        "midpoint": midpoint,
        "u": u,
        "in_plane_perp": in_plane_perp,
        "p_plus": p_plus,
        "p_minus": p_minus,
        "Q": q_reflection,
        "B_plus": b_plus,
        "B_minus": b_minus,
        "height": height,
    }


def audit():
    model = build_model()
    integer_tets = [
        tuple(tuple(int(v) for v in p) for p in tet)
        for tet in model["tetrahedra"]
    ]
    assert len(integer_tets) == 64

    # Physical scale is a=1; restore arbitrary a by dimensional scaling.
    scale = 1.0 / (2.0 * np.sqrt(2.0))
    physical_tets = [
        scale * np.asarray(tet, dtype=float) for tet in integer_tets
    ]
    q_by_index = {
        i: grid_coordinate(tet) for i, tet in enumerate(integer_tets)
    }
    q_to_index = {q: i for i, q in q_by_index.items()}
    assert len(q_to_index) == 64
    lower = {i for i, q in q_by_index.items() if sum(q) <= 3}
    upper = {i for i, q in q_by_index.items() if sum(q) >= 6}
    middle = {i for i, q in q_by_index.items() if sum(q) in (4, 5)}
    assert (len(lower), len(upper), len(middle)) == (20, 20, 24)

    # Every tetrahedron barycentre is exactly the affine image of its q-grid
    # coordinate: b_T = a/(2 sqrt(2)) * (q - (3/2,3/2,3/2)).
    barycentres = {}
    covariance_max_error = 0.0
    for i, tet in enumerate(physical_tets):
        q = np.asarray(q_by_index[i], dtype=float)
        expected = scale * (q - 1.5)
        b = tetra_barycentre(tet)
        assert np.allclose(b, expected, atol=1e-13)
        barycentres[i] = b
        covariance = tetra_covariance(tet)
        covariance_max_error = max(
            covariance_max_error,
            float(np.max(np.abs(covariance - np.eye(3) / 160.0))),
        )
        assert np.allclose(covariance, np.eye(3) / 160.0, atol=1e-13)

    # Exact central inversion pairs the two IVM candidate clusters.
    tet_index = {tuple(sorted(tet)) : i for i, tet in enumerate(integer_tets)}
    pairs = []
    for i in sorted(lower):
        reflected = tuple(sorted(
            tuple(-v for v in point) for point in integer_tets[i]
        ))
        j = tet_index[reflected]
        assert j in upper
        assert q_by_index[j] == tuple(3 - v for v in q_by_index[i])
        assert np.allclose(barycentres[j], -barycentres[i], atol=1e-13)
        pairs.append((i, j))
    assert len(pairs) == 20

    # P1 gradients reproduce all affine coordinate fields on every tetrahedron.
    affine_gradient_max_error = 0.0
    for tet in physical_tets:
        for axis in range(3):
            values = tet[:, axis]
            grad = p1_gradient(tet, values)
            expected = np.eye(3)[axis]
            affine_gradient_max_error = max(
                affine_gradient_max_error,
                float(np.max(np.abs(grad - expected))),
            )
            assert np.allclose(grad, expected, atol=1e-12)

    # T098 is checked on every oriented triangular face: exact equilateral
    # pair, reflected barycentres, and boundary-flux mean-gradient identity.
    face_count = 0
    face_gradient_max_error = 0.0
    t098_reflection_max_error = 0.0
    for tet in physical_tets:
        for face_indices in combinations(range(4), 3):
            face = tet[list(face_indices)]
            # The affine test field f(x)=g.x+c has exact tangent gradient.
            g = np.array([0.7, -1.1, 0.4])
            nodal = face @ g + 0.23
            face_normal = np.cross(face[1] - face[0], face[2] - face[0])
            face_normal /= np.linalg.norm(face_normal)
            tangent_projector = np.eye(3) - np.outer(face_normal, face_normal)
            tangent_gradient = tangent_projector @ g
            boundary_gradient = face_mean_gradient_boundary(face, nodal)
            face_gradient_max_error = max(
                face_gradient_max_error,
                float(np.max(np.abs(boundary_gradient - tangent_gradient))),
            )
            assert np.allclose(boundary_gradient, tangent_gradient, atol=1e-12)

            pair = t098_face_pair(face)
            r = pair["r"]
            expected_sep = r / np.sqrt(3.0) * pair["in_plane_perp"]
            actual_sep = pair["B_plus"] - pair["B_minus"]
            t098_reflection_max_error = max(
                t098_reflection_max_error,
                float(np.max(np.abs(actual_sep - expected_sep))),
            )
            assert np.allclose(actual_sep, expected_sep, atol=1e-12)
            assert np.allclose(
                pair["Q"] @ pair["Q"], np.eye(3), atol=1e-12
            )
            assert np.isclose(np.linalg.det(pair["Q"]), -1.0, atol=1e-12)
            face_count += 1
    assert face_count == 64 * 4

    return {
        "audit": "64TG_T098_GRADIENT_BARYCENTRE_BRIDGE",
        "model": {
            "vertices": len(model["points"]),
            "edges": len(model["edges"]),
            "tetrahedra": len(integer_tets),
            "physical_edge_length_over_a": 0.5,
            "scale_used": "a=1",
        },
        "barycentre_grid": {
            "bijection_to_4x4x4": True,
            "formula": "b_T/a = (q_T - (3/2,3/2,3/2))/(2*sqrt(2))",
            "ivm_A_count": len(lower),
            "ivm_B_count": len(upper),
            "middle_count": len(middle),
            "central_inversion_pairs": len(pairs),
        },
        "tetrahedral_moments": {
            "uniform_covariance_over_a2": "I_3/160",
            "max_abs_covariance_error_at_a_1": covariance_max_error,
            "quadratic_barycentric_rule": "E_T[rho] = rho(b_T) + (a^2/320)*Delta(rho)(b_T), exact for quadratic rho",
            "diameter_over_a": 0.5,
        },
        "p1_gradient": {
            "affine_coordinate_fields_reproduced_on_all_64_tetrahedra": True,
            "max_abs_gradient_error": affine_gradient_max_error,
            "definition": "grad_T f = sum_i f(v_i) grad(lambda_i)",
        },
        "t098_face_law": {
            "triangular_faces_audited": face_count,
            "boundary_mean_gradient_identity": True,
            "max_abs_face_gradient_error": face_gradient_max_error,
            "two_circle_reflection_and_barycentre_separation": True,
            "max_abs_reflection_error": t098_reflection_max_error,
            "scope": "T098 applied facewise; reflected negative triangle is a dual sampling triangle, not asserted to be a physical mesh face",
        },
        "epistemic_status": {
            "64TG_barycentre_grid_and_central_inversion": "EXACT",
            "uniform_tetrahedron_covariance": "EXACT",
            "P1_affine_gradient_reproduction": "EXACT",
            "T098_facewise_two_circle_identities": "EXACT",
            "nonlinear_field_reconstruction_from_measured_data": "NOT_TESTED",
            "physical_identification_of_negative_branch": "MODEL_DEPENDENT",
        },
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2, sort_keys=True))

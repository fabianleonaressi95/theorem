import numpy as np

from scripts.audits.binocular_surface_frame_transport import (
    Camera, Surface, audit, parallel_transport, projected_frame_map,
)


def test_surface_frame_is_orthonormal():
    surface = Surface()
    e1, e2, normal = surface.frame(np.array([0.2, -0.1]))
    frame = np.column_stack([e1, e2, normal])
    assert np.allclose(frame.T @ frame, np.eye(3), atol=1e-10)


def test_parallel_transport_preserves_intrinsic_norm():
    surface = Surface()
    path = np.array([[0.0, 0.0], [0.1, 0.0], [0.1, 0.1]])
    vector = np.array([0.6, 0.8])
    transported, _ = parallel_transport(surface, path, vector)
    assert np.isclose(np.linalg.norm(transported), np.linalg.norm(vector), atol=1e-12)


def test_two_camera_maps_are_distinct_but_intrinsic_coordinates_recover():
    surface = Surface()
    uv = np.array([0.2, -0.1])
    left = Camera(center=(-0.06, 0.0, 0.0), target=(0.0, 0.0, 4.0))
    right = Camera(center=(0.06, 0.0, 0.0), target=(0.0, 0.0, 4.0))
    vector = np.array([0.6, 0.8])
    A_left = projected_frame_map(surface, left, uv)
    A_right = projected_frame_map(surface, right, uv)
    assert np.linalg.matrix_rank(A_left) == 2
    assert np.linalg.matrix_rank(A_right) == 2
    assert np.allclose(np.linalg.solve(A_left, A_left @ vector), vector)
    assert np.allclose(np.linalg.solve(A_right, A_right @ vector), vector)
    assert not np.allclose(A_left, A_right)


def test_audit_reports_nonzero_curvature_holonomy_and_small_recovery_error():
    result = audit()
    assert result["frame_orthonormality_error"] < 1e-10
    assert result["intrinsic_vector_norm_after_transport"] == pytest.approx(1.0)
    assert abs(result["closed_loop_holonomy_rad"]) > 1e-8
    assert result["left_intrinsic_recovery_error"] < 1e-10
    assert result["right_intrinsic_recovery_error"] < 1e-10


import pytest

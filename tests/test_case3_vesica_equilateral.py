"""Regression tests for the exact vesica/equilateral identity."""
import numpy as np

from scripts.case3_vesica_equilateral import (
    VESICA_INTERSECTION_OFFSET,
    VESICA_CIRCLE_RADIUS,
    VESICA_CENTRE_HALF_SEPARATION,
    tangent_frame,
    vesica_panel,
    equilateral_vertices_direct,
    verify_vesica_panel,
)


def test_sqrt_three_scales_are_exactly_the_required_vesica_geometry():
    assert np.isclose(VESICA_INTERSECTION_OFFSET, 1.0 / np.sqrt(3.0), atol=1e-15)
    assert np.isclose(
        VESICA_CIRCLE_RADIUS**2 - VESICA_CENTRE_HALF_SEPARATION**2,
        VESICA_INTERSECTION_OFFSET**2,
        atol=1e-15,
    )
    assert np.isclose(2.0 * VESICA_CENTRE_HALF_SEPARATION, 2.0 / 3.0)


def test_vesica_intersections_reproduce_unit_equilateral_triangle():
    cases = [
        (np.array([0.3, -1.2, 2.0]), np.array([0.0, 0.0, 1.0]), 0.17),
        (np.array([-2.0, 0.5, 0.1]), np.array([1.0, 2.0, -3.0]), 1.234),
        (np.zeros(3), np.array([-0.2, 0.7, 0.4]), -2.1),
    ]
    for centre, normal, phase in cases:
        result = verify_vesica_panel(centre, normal, phase)
        assert result["passed"], result
        vertices, circle_centres = vesica_panel(centre, normal, phase)
        direct = equilateral_vertices_direct(centre, normal, phase)
        assert np.allclose(vertices, direct, atol=1e-12)
        for k in range(3):
            assert np.allclose(
                np.linalg.norm(vertices[k] - circle_centres[k], axis=1),
                VESICA_CIRCLE_RADIUS,
                atol=1e-12,
            )


def test_frame_is_right_handed_and_normalized():
    for normal in (np.array([1., 0., 0.]), np.array([1., 2., 3.])):
        u, v, n = tangent_frame(normal)
        frame = np.column_stack((u, v, n))
        assert np.allclose(frame.T @ frame, np.eye(3), atol=1e-12)
        assert np.linalg.det(frame) > 1.0 - 1e-12

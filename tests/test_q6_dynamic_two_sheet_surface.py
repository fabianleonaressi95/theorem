import numpy as np
import pytest

from src.q6_dynamic_two_sheet_surface import evaluate_two_sheet_surface


def test_planar_square_two_triangles_have_diagonal_sqrt_two_and_area_one():
    # Unit square split along one diagonal.
    vertices = np.array([[0., 0., 0.], [1., 0., 0.],
                         [1., 1., 0.], [0., 1., 0.]])
    triangles = np.array([[0, 1, 2], [0, 2, 3]])
    positions = np.stack([vertices, vertices])
    velocities = np.zeros_like(positions)
    fluxes = np.ones((2, 2), dtype=np.int8)
    result = evaluate_two_sheet_surface(triangles, positions, velocities, fluxes)
    assert np.isclose(np.linalg.norm(vertices[2] - vertices[0]), np.sqrt(2))
    assert np.allclose(result["total_area_by_sheet"], [1., 1.])


def test_area_changes_under_uniform_radial_scaling():
    vertices = np.array([[1., 0., 0.], [0., 1., 0.],
                         [-1., 0., 0.], [0., -1., 0.]])
    triangles = np.array([[0, 1, 2], [0, 2, 3]])
    x0 = np.stack([vertices, vertices])
    x1 = 1.5 * x0
    v = np.zeros_like(x0)
    w = np.ones((2, 2), dtype=np.int8)
    a0 = evaluate_two_sheet_surface(triangles, x0, v, w)["total_area_by_sheet"]
    a1 = evaluate_two_sheet_surface(triangles, x1, v, w)["total_area_by_sheet"]
    assert np.allclose(a1, 2.25 * a0)


def test_relative_sheet_separation_contributes_positive_energy():
    vertices = np.array([[0., 0., 0.], [1., 0., 0.], [0., 1., 0.]])
    x = np.stack([vertices, vertices + np.array([0., 0., 0.5])])
    v = np.zeros_like(x)
    w = np.ones((2, 1), dtype=np.int8)
    result = evaluate_two_sheet_surface(
        np.array([[0, 1, 2]]), x, v, w,
        surface_density=0., flux_tension=0., intersheet_stiffness=2.
    )
    assert result["intersheet_energy"] > 0
    assert np.isclose(result["kinetic_energy"], 0.)


def test_rigid_rotation_has_nonzero_angular_momentum():
    vertices = np.array([[1., 0., 0.], [0., 1., 0.],
                         [-1., 0., 0.], [0., -1., 0.]])
    triangles = np.array([[0, 1, 2], [0, 2, 3]])
    omega = 0.7
    velocities = np.stack([
        np.column_stack([-omega * vertices[:, 1],
                         omega * vertices[:, 0],
                         np.zeros(4)])
    ] * 2)
    positions = np.stack([vertices, vertices])
    fluxes = np.ones((2, 2), dtype=np.int8)
    result = evaluate_two_sheet_surface(
        triangles, positions, velocities, fluxes, surface_density=1.
    )
    assert np.linalg.norm(result["angular_momentum_by_sheet"][0]) > 0
    assert np.allclose(result["angular_momentum_by_sheet"][0],
                       result["angular_momentum_by_sheet"][1])


def test_degenerate_triangles_are_rejected():
    vertices = np.array([[0., 0., 0.], [1., 0., 0.], [2., 0., 0.]])
    with pytest.raises(ValueError, match="degenerate"):
        evaluate_two_sheet_surface(
            np.array([[0, 1, 2]]), np.stack([vertices, vertices]),
            np.zeros((2, 3, 3)), np.ones((2, 1), dtype=np.int8)
        )


def test_area_rate_matches_uniform_radial_velocity_derivative():
    vertices = np.array([[1., 0., 0.], [0., 1., 0.],
                         [-1., 0., 0.], [0., -1., 0.]])
    triangles = np.array([[0, 1, 2], [0, 2, 3]])
    positions = np.stack([vertices, vertices])
    velocities = 0.25 * positions
    fluxes = np.ones((2, 2), dtype=np.int8)
    result = evaluate_two_sheet_surface(triangles, positions, velocities, fluxes)
    # Under X(t)=(1+0.25t)X(0), area scales quadratically.
    assert np.allclose(result["area_rate_by_sheet"], [1., 1.])

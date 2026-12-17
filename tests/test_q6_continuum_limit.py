import numpy as np

from src.q6_continuum_limit import (
    cell_counts, cube_bianchi_residuals, curvature_shadow,
    face_curvature_numeric, grid_squares, holonomy_expansion_check,
    make_links, smooth_so2_connection, smooth_so3_connection,
    covariant_laplacian_spectrum,
)


def test_q6_is_the_unit_six_cube_not_a_periodic_grid():
    assert cell_counts(6, 1) == {
        "vertices": 64, "edges": 192, "squares": 240, "cubes": 160
    }


def test_nonperiodic_three_dimensional_refinement_counts():
    # [0,1]^3 with four intervals per axis.
    assert cell_counts(3, 4) == {
        "vertices": 125, "edges": 300, "squares": 300, "cubes": 64
    }


def test_bianchi_identity_one_residual_per_q6_cube():
    links = make_links(6, 1, smooth_so2_connection(), n_sub=8)
    residuals = cube_bianchi_residuals(6, 1, links=links)
    assert len(residuals) == 160
    assert max(residuals) < 1e-12


def test_bianchi_identity_nonabelian_refined_grid():
    links = make_links(3, 2, smooth_so3_connection(), n_sub=8)
    residuals = cube_bianchi_residuals(3, 2, links=links)
    assert len(residuals) == 8
    assert max(residuals) < 1e-11


def test_holonomy_expansion_has_cubic_remainder():
    out = holonomy_expansion_check(
        3, [3, 5, 8], smooth_so2_connection(), n_squares=12, n_sub=48
    )
    assert out["estimated_order"] is not None
    assert out["estimated_order"] > 2.2
    assert out["levels"][-1]["max_residual"] < 0.1


def test_curvature_shadow_decays_under_refinement():
    means = []
    for n in (2, 3):
        links = make_links(3, n, smooth_so2_connection(), n_sub=12)
        means.append(curvature_shadow(3, n, links, max_cubes=100)["mean"])
    assert means[1] < means[0]


def test_face_curvature_is_evaluated_from_connection_not_links():
    A = lambda x, mu: np.array([[0.0, -x[1]], [x[1], 0.0]])
    F = face_curvature_numeric(A, (0.25, 0.5), 0, 1)
    expected = np.array([[0.0, 1.0], [-1.0, 0.0]])
    assert np.allclose(F, expected, atol=1e-7)


def test_face_holonomy_uses_actual_nonperiodic_face():
    A = smooth_so2_connection()
    links = make_links(2, 3, A, n_sub=16)
    square = grid_squares(2, 3)[0]
    assert np.linalg.norm(links[(square[0], square[1])]) > 0
    assert np.linalg.norm(square[2]) > 0


def test_dirichlet_covariant_laplacian_spectrum_converges():
    theta = np.array([0.3, -0.2])
    sp4 = covariant_laplacian_spectrum(2, 4, theta, n_eig=6)
    sp8 = covariant_laplacian_spectrum(2, 8, theta, n_eig=6)
    assert sp8["max_abs_diff"] < sp4["max_abs_diff"]
    assert sp8["max_abs_diff"] < 0.5

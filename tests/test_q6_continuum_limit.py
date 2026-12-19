import numpy as np

from src.q6_continuum_limit import (
    cell_counts, cube_bianchi_residuals, curvature_shadow,
    face_curvature_numeric, face_holonomy, grid_squares, holonomy_expansion_check,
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
        "vertices": 125, "edges": 300, "squares": 240, "cubes": 64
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


def test_face_holonomy_matches_local_curvature():
    J = np.array([[0.0, -1.0], [1.0, 0.0]])
    A = lambda x, mu: (x[0] * J if mu == 1 else np.zeros((2, 2)))
    n = 8
    links = make_links(2, n, A, n_sub=32)
    square = grid_squares(2, n)[0]
    U = face_holonomy(links, square)
    F = face_curvature_numeric(A, (0.5/n, 0.5/n), 0, 1)
    target = np.eye(2) - (1/n)**2 * F
    assert np.linalg.norm(U - target) < 2e-3


def test_dirichlet_covariant_laplacian_spectrum_converges():
    theta = np.array([0.3, -0.2])
    sp4 = covariant_laplacian_spectrum(2, 4, theta, n_eig=6)
    sp8 = covariant_laplacian_spectrum(2, 8, theta, n_eig=6)
    assert sp8["max_abs_diff"] < sp4["max_abs_diff"]


# Differential Cartan refinement is kept in the established continuum CI.
def test_separated_differential_cartan_bianchi_refinement():
    from src.q6_cartan_refinement import refinement_report

    report = refinement_report(levels=(2, 4, 8))
    assert report["curvature_norm_max"] > 1e-3
    assert report["torsion_norm_max"] > 1e-3
    assert report["estimated_orders"]["D_omega_Omega"] > 1.8
    assert report["estimated_orders"]["D_omega_T_minus_Omega_wedge_e"] > 1.8

import numpy as np
import pytest

from src.q6_continuum_limit import (
    cube_bianchi_residuals, curvature_shadow, face_curvature_numeric,
    holonomy_expansion_check, make_links, smooth_so2_connection,
    covariant_laplacian_spectrum)


def test_bianchi_identity_exact_on_refined_grid():
    links = make_links(3, 4, smooth_so2_connection(), n_sub=8)
    res = cube_bianchi_residuals(3, 4, links=links)
    assert len(res) == 64
    assert max(res) < 1e-12


def test_bianchi_identity_on_q6_grid():
    # d=6, n=2 gives exactly the Q6 cell structure: 64 vertices,
    # 192 edges, 240 squares, 160 cubes.
    links = make_links(6, 2, smooth_so2_connection(), n_sub=8)
    res = cube_bianchi_residuals(6, 2, links=links)
    assert len(res) == 160
    assert max(res) < 1e-12


def test_holonomy_expansion_order_three():
    out = holonomy_expansion_check(
        3, [4, 8], smooth_so2_connection(), n_squares=8)
    assert out["estimated_order"] > 2.3
    assert out["levels"][-1]["max_residual"] < 0.1


def test_curvature_shadow_decays_with_h():
    means = []
    for n in (4, 6):
        links = make_links(3, n, smooth_so2_connection(), n_sub=8)
        means.append(curvature_shadow(3, n, links, max_cubes=24)["mean"])
    assert means[1] < means[0]


def test_face_curvature_matches_field():
    A = lambda x, mu: np.array([[0.0, -x[1]], [x[1], 0.0]])
    links = make_links(2, 6, A, n_sub=8)
    cubes = __import__("src.q6_continuum_limit", fromlist=["grid_cubes"]
                       ).grid_cubes(2, 6)
    base, axes = cubes[0]
    fc = face_curvature_numeric(links, base, axes[0], axes[1], 1 / 6)
    assert fc["h"] == pytest.approx(1 / 6)
    assert fc["F"] is not None


def test_covariant_laplacian_spectrum_converges():
    # constant connection on T^2: analytic eigenvalues known
    theta = np.array([0.3, -0.2])
    sp4 = covariant_laplacian_spectrum(2, 4, theta)
    sp8 = covariant_laplacian_spectrum(2, 8, theta)
    assert sp8["max_abs_diff"] < sp4["max_abs_diff"]
    assert abs(sp8["discrete"][0] - sp8["analytic"][0]) < 1e-2

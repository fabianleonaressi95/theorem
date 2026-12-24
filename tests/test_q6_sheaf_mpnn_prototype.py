import numpy as np
from scipy.linalg import expm

from src.q6_cubical_complex import b6_cell_actions, hodge_decompose
from src.q6_sheaf_mpnn_prototype import (
    certified_orthogonal_spectral_bound,
    chebyshev_filter_global,
    chebyshev_filter_local,
    chebyshev_heat_coefficients,
    sheaf_mpnn_layer,
)
from src.q6_sheaf_vision import q6_edges
from src.q6_vector_sheaf import Q6VectorSheaf


def _random_orthogonal(rng: np.random.Generator, n: int, r: int) -> list[np.ndarray]:
    return [np.linalg.qr(rng.normal(size=(r, r)))[0] for _ in range(n)]


def test_local_vs_global_chebyshev_k1_k2_k3_all_degrees():
    rng = np.random.default_rng(202)
    r = 2
    gv = _random_orthogonal(rng, 64, r)
    ge = _random_orthogonal(rng, 192, r)
    gf = _random_orthogonal(rng, 240, r)
    gc = _random_orthogonal(rng, 160, r)
    sheaf = Q6VectorSheaf.flat_gauge_sheaf(gv, ge, gf, gc)
    laps = sheaf.assemble_laplacians()

    for deg, n_cells in [(0, 64), (1, 192), (2, 240)]:
        lmax = certified_orthogonal_spectral_bound(deg, include_3_cells=True)
        evals = np.linalg.eigvalsh(laps[deg])
        assert evals.min() >= -1e-11
        assert evals.max() <= lmax + 1e-11

        x = rng.normal(size=(n_cells, r))
        for K in (1, 2, 3):
            theta = rng.normal(size=K + 1)
            y_loc = chebyshev_filter_local(sheaf, deg, x, theta, lambda_max=lmax)
            y_glb = chebyshev_filter_global(laps[deg], x, theta, lambda_max=lmax)
            assert np.allclose(y_loc, y_glb, atol=1e-10)


def test_chebyshev_heat_kernel_approximation_error_decreases():
    sheaf = Q6VectorSheaf.constant(rank=2)
    laps = sheaf.assemble_laplacians()
    lmax = certified_orthogonal_spectral_bound(0, include_3_cells=True)
    rng = np.random.default_rng(203)
    x = rng.normal(size=(64, 2))
    t = 0.25
    exact = (expm(-t * laps[0]) @ x.reshape(-1)).reshape(64, 2)

    errors = []
    for K in (1, 2, 3, 6):
        theta = chebyshev_heat_coefficients(t, K, lmax)
        approx = chebyshev_filter_local(sheaf, 0, x, theta, lambda_max=lmax)
        err = float(np.linalg.norm(approx - exact) / np.linalg.norm(exact))
        errors.append(err)
    assert errors[0] > errors[1] > errors[2] > errors[3]
    assert errors[2] < 2e-2  # K=3 relative error ~1.6% for t=0.25, lmax=12
    assert errors[3] < 1e-4  # K=6 relative error <0.01%


def test_gauge_covariance_of_chebyshev_filter_and_mpnn():
    rng = np.random.default_rng(204)
    r = 2
    transports = {
        (u, v): np.linalg.qr(rng.normal(size=(r, r)))[0]
        for u, v, _ in q6_edges()
    }
    sheaf = Q6VectorSheaf.from_edge_transports(transports, rank=r)
    gv = _random_orthogonal(rng, 64, r)
    ge = _random_orthogonal(rng, 192, r)
    gf = _random_orthogonal(rng, 240, r)
    sheaf_g = sheaf.apply_gauge(gv, ge, gf)

    x0 = rng.normal(size=(64, r))
    x0_g = np.array([gv[i] @ x0[i] for i in range(64)])
    theta = np.array([0.4, -0.2, 0.15, -0.05])
    lmax = certified_orthogonal_spectral_bound(0)

    y0 = chebyshev_filter_local(sheaf, 0, x0, theta, lambda_max=lmax)
    y0_g = chebyshev_filter_local(sheaf_g, 0, x0_g, theta, lambda_max=lmax)
    y0_expected = np.array([gv[i] @ y0[i] for i in range(64)])
    assert np.allclose(y0_g, y0_expected, atol=1e-11)

    # Linear MPNN layer is gauge-covariant
    out = sheaf_mpnn_layer(sheaf, 0, x0, theta, lambda_max=lmax, activation="linear")
    out_g = sheaf_mpnn_layer(sheaf_g, 0, x0_g, theta, lambda_max=lmax, activation="linear")
    out_expected = np.array([gv[i] @ out[i] for i in range(64)])
    assert np.allclose(out_g, out_expected, atol=1e-11)


def test_square_diffusion_2_skeleton_vs_3_skeleton():
    """On Q6^(2), harmonic 2-forms (b2=111) are invariant under heat diffusion;
    on Q6^(3) (b2=0), all 2-forms decay toward zero."""
    rng = np.random.default_rng(205)
    x2 = rng.normal(size=240)
    harm2 = hodge_decompose(2, x2, include_3_cells=False)["harmonic"]
    assert np.linalg.norm(harm2) > 1.0

    # 2-skeleton constant sheaf (rank 1)
    d0, d1, d2 = (m.astype(float) for m in __import__(
        "src.q6_cubical_complex", fromlist=["cubical_coboundaries_exact"]
    ).cubical_coboundaries_exact())
    L2_skel2 = d1 @ d1.T
    L2_skel3 = d1 @ d1.T + d2.T @ d2

    diff_skel2 = expm(-1.0 * L2_skel2) @ harm2
    diff_skel3 = expm(-1.0 * L2_skel3) @ harm2
    assert np.allclose(diff_skel2, harm2, atol=1e-11)
    assert np.linalg.norm(diff_skel3) < 0.2 * np.linalg.norm(harm2)


def test_b6_equivariance_of_mpnn_constant_sheaf():
    sheaf = Q6VectorSheaf.constant(rank=2)
    p0, _, _, _ = b6_cell_actions((2, 1, 0, 5, 4, 3), (1, 1, 0, 0, 1, 0))
    rng = np.random.default_rng(206)
    x = rng.normal(size=(64, 2))
    x_perm = p0 @ x
    theta = np.array([0.5, -0.2, 0.1])
    lmax = certified_orthogonal_spectral_bound(0)
    y = sheaf_mpnn_layer(sheaf, 0, x, theta, lambda_max=lmax, activation="relu")
    y_perm = sheaf_mpnn_layer(sheaf, 0, x_perm, theta, lambda_max=lmax, activation="relu")
    assert np.allclose(y_perm, p0 @ y, atol=1e-12)

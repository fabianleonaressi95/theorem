import numpy as np
import pytest

from src.q6_learned_binocular_sheaf import (
    fit_edge_restrictions, learned_sheaf_laplacian,
)
from src.q6_sheaf_weitzenbock import (
    bochner_forman_split, curvature_report, edge_transports,
    laplacian_spectral_summary, square_holonomy, transport_between,
)
from src.q6_sheaf_vision import q6_squares


def _params(seed=0, n=40):
    rng = np.random.default_rng(seed)
    x = rng.normal(size=(n, 128))
    return fit_edge_restrictions(x, np.arange(n - 10))


def test_identity_restrictions_give_trivial_holonomy():
    # all gains equal -> transports are identity -> holonomy = I
    from src.q6_learned_binocular_sheaf import LearnedEdgeRestrictions
    p = LearnedEdgeRestrictions(
        np.ones((192, 2)), np.ones((192, 2)), 0.4, 0.05)
    tr = edge_transports(p)
    for face in q6_squares()[:20]:
        H = square_holonomy(tr, face)
        assert np.allclose(H, np.eye(2), atol=1e-12)
    rep = curvature_report(p)
    assert rep.mean_holonomy_fro_dev < 1e-12


def test_holonomy_is_path_order_dependent_but_well_defined():
    p = _params()
    tr = edge_transports(p)
    face = q6_squares()[0]
    H = square_holonomy(tr, face)
    assert H.shape == (2, 2)
    assert np.all(np.isfinite(H))
    # det of a product of positive diagonal transports is positive
    assert np.linalg.det(H) > 0


def test_bochner_forman_split_reconstructs_exactly():
    p = _params()
    L = learned_sheaf_laplacian(p)
    split = bochner_forman_split(L)
    assert split["reconstruction_error_fro"] < 1e-8
    assert split["operator"]["lambda_min"] > -1e-9
    assert split["bochner"]["lambda_min"] > -1e-8


def test_spectral_summary_flags_indefinite():
    L = np.diag([1.0, -2.0, 3.0])
    s = laplacian_spectral_summary(L)
    assert s["n_negative"] == 1
    assert s["lambda_min"] == pytest.approx(-2.0)

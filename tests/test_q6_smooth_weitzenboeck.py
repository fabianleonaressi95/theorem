import numpy as np

from src.q6_smooth_weitzenboeck import (
    smooth_weitzenboeck_report,
    operator_triplet,
    hodge_laplacian_A_component,
    weitzenboeck_A_component,
)
from src.q6_smooth_cartan import smooth_fields, curvature


def test_twisted_hodge_weitzenboeck_identity_has_second_order_residual_decay():
    report = smooth_weitzenboeck_report(levels=(8, 16, 32, 64))
    rows = report["rows"]
    assert report["curvature_norm_max"] > 1e-3
    assert rows[-1]["hodge_laplacian_max_norm"] > 1.0
    assert rows[-1]["weitzenboeck_rhs_max_norm"] > 1.0
    assert rows[-1]["hodge_vs_weitzenboeck_max"] < rows[0]["hodge_vs_weitzenboeck_max"] / 40.0
    assert 1.8 < report["estimated_order_hodge_vs_weitzenboeck"] < 2.2


def test_d_delta_and_laplacian_are_non_degenerate_on_test_form():
    x = np.array([0.31, 0.37, 0.43])
    d_alpha, delta_alpha, laplacian = operator_triplet(x, 1.0 / 32)
    assert max(np.linalg.norm(v) for v in d_alpha.values()) > 1e-2
    assert np.linalg.norm(delta_alpha) > 1e-2
    assert np.linalg.norm(laplacian) > 1.0


def test_hodge_and_weitzenboeck_components_agree_as_mesh_is_refined():
    x = np.array([0.47, 0.29, 0.61])
    h = 1.0 / 64
    errors = [
        np.linalg.norm(
            hodge_laplacian_A_component(x, i, h)
            - weitzenboeck_A_component(x, i, h)
        )
        for i in range(3)
    ]
    assert max(errors) < 1e-3

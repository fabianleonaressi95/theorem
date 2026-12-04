"""Regression tests for the Case-3 line-intersection coordinates."""
import numpy as np
import pytest

from scripts.audit_vesica_jitterbug_case3_panel_lift import assemble
from scripts.audit_vesica_jitterbug_case3_line_coordinates import (
    audit, line_coordinate_map, quadratic_metric_matrices,
)


@pytest.mark.parametrize("theta_c,theta_d", [
    (0.7,  1.3),
    (0.91, 1.71),
    (1.8,  0.62),
])
def test_line_chart_spans_incidence_nullspace(theta_c, theta_d):
    report = audit(theta_c, theta_d, seed=123, samples=5)
    assert report["status"] == "PASS"
    assert report["incidence"]["line_map_rank"] == 20
    assert report["incidence"]["nullspace_projector_spectral_error"] < 1e-9


def test_metric_quadratics_match_direct_joint_distances():
    data = assemble(0.83, 1.47)
    B, _ = line_coordinate_map(data)
    H, _ = quadratic_metric_matrices(data, B)
    rng = np.random.default_rng(42)
    edges = list(data["physical_edges"])
    for _ in range(10):
        y = rng.normal(size=20)
        xyz = (B @ y)[:36].reshape(12, 3)
        direct = []
        for _panel, ea, eb in data["metric_pairs"]:
            d = xyz[edges.index(ea)] - xyz[edges.index(eb)]
            direct.append(float(d @ d))
        reduced = np.einsum("i,kij,j->k", y, H, y)
        assert np.allclose(direct, reduced, atol=1e-11, rtol=1e-11)


def test_parallel_panel_normals_are_rejected():
    # The standard Case-3 family has A and B at fixed nonzero separation;
    # use a synthetic incidence record to force one parallel pair.
    data = assemble(0.7, 1.3)
    edge = data["physical_edges"][0]
    p, q = edge
    data["panel_normals"][q] = data["panel_normals"][p].copy()
    with pytest.raises(ValueError, match="parallel"):
        line_coordinate_map(data)

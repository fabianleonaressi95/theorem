import numpy as np

from audits.q6_fisher_cartan_bridge import (
    DEFAULT_THETA,
    FISHER_BASELINE,
    _face_cartan_invariants,
    exponential_family,
    fisher_cartan_bridge_audit,
)
from scripts.audit_q6_lorentzian_sl2c_cartan import (
    ETA,
    build_lorentzian_links,
    lorentz_vector_representation,
    random_sl2c_gauges,
)


def test_uniform_exponential_family_recovers_exact_q6_fisher_baseline():
    geometry = build_lorentzian_links()
    probabilities, scores, fisher = exponential_family(
        geometry["coordinates"], np.zeros(4)
    )
    assert np.isclose(probabilities.sum(), 1.0, atol=1e-14)
    assert np.allclose(probabilities, np.full(64, 1.0 / 64.0), atol=1e-14)
    assert np.allclose(fisher, FISHER_BASELINE, atol=1e-12)
    assert np.allclose(scores.mean(axis=0), 0.0, atol=1e-14)


def test_nonzero_tilt_has_full_rank_positive_fisher_metric():
    geometry = build_lorentzian_links()
    probabilities, _, fisher = exponential_family(
        geometry["coordinates"], DEFAULT_THETA
    )
    assert np.isclose(probabilities.sum(), 1.0, atol=1e-14)
    assert np.min(probabilities) > 0.0
    assert np.allclose(fisher, fisher.T, atol=1e-13)
    assert np.linalg.eigvalsh(fisher).min() > 1e-12
    assert np.linalg.matrix_rank(fisher, tol=1e-11) == 4


def test_face_cartan_diagnostics_are_lorentz_gauge_invariant():
    data = build_lorentzian_links()
    baseline = _face_cartan_invariants(data)
    gauges = random_sl2c_gauges()
    gauge_vectors = [lorentz_vector_representation(g) for g in gauges]
    transformed = {
        **data,
        "links": {},
        "coframes": {},
    }
    for (g, h), link in data["links"].items():
        transformed["links"][(g, h)] = (
            gauge_vectors[h] @ link @ np.linalg.inv(gauge_vectors[g])
        )
        transformed["coframes"][(g, h)] = (
            gauge_vectors[g] @ data["coframes"][(g, h)]
        )
    gauged = _face_cartan_invariants(transformed)
    assert np.allclose(
        baseline["face_holonomy_trace_defect"],
        gauged["face_holonomy_trace_defect"],
        atol=2e-9,
    )
    assert np.allclose(
        baseline["face_torsion_minkowski_square"],
        gauged["face_torsion_minkowski_square"],
        atol=2e-8,
    )


def test_fisher_cartan_response_matches_finite_difference_and_keeps_limits():
    report = fisher_cartan_bridge_audit()
    assert report["all_checks_pass"]
    assert report["carrier"]["raw_4_complex_is_branched"]
    assert report["statistical_model"]["fisher_rank"] == 4
    assert report["fisher_cartan_coupling"][
        "maximum_analytic_vs_finite_difference_residual"
    ] < 2e-8
    assert any("no Kruskal extension" in item for item in report["limits"])

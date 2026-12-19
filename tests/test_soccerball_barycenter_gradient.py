import numpy as np

from src.soccerball_barycenter_gradient import (
    exponential_barycenter,
    soccerball_barycenter_gradient_report,
)


def test_exact_barycenter_gradient_identity_and_psd_covariance():
    v = np.asarray([[0., 0.], [1., 0.], [0., 2.], [2., 1.]])
    a = np.asarray([1., 2., 3., 4.])
    g = np.asarray([0.7, -0.3])
    tau = 0.41
    state = exponential_barycenter(v, a, g, tau)
    h = 1e-6
    plus = exponential_barycenter(v, a, g, tau + h)["barycenter"]
    minus = exponential_barycenter(v, a, g, tau - h)["barycenter"]
    finite_difference = (plus - minus) / (2 * h)
    assert np.allclose(finite_difference, state["response"], atol=1e-8)
    assert np.allclose(state["response"], state["covariance"] @ g)
    assert np.linalg.eigvalsh(state["covariance"]).min() >= -1e-12
    assert np.allclose(state["probabilities"].sum(), 1.0)


def test_soccerball_local_and_global_barycenter_gradient_coupling():
    report = soccerball_barycenter_gradient_report()
    assert report["global_landmark_count"] == 32
    assert report["primal_vertices"] == 60
    assert report["primal_edges"] == 90
    assert report["polygon_faces"] == 32
    assert len(report["local_vertex_barycenters"]) == 240
    assert report["max_finite_difference_error"] < 1e-7
    assert report["max_polygon_edge_circulation_norm"] < 1e-10
    assert report["teleparallel_interpretation"]["induced_edge_cochain_is_exact"]
    assert not report["teleparallel_interpretation"]["nonzero_burgers_torsion_recovered"]


def test_barycenter_gradient_translation_covariance():
    v = np.asarray([[0., 0., 0.], [1., 0., 0.], [0., 2., 0.]])
    a = np.asarray([1., 2., 3.])
    g = np.asarray([0.2, -0.4, 0.7])
    t = np.asarray([4., -3., 2.])
    x = exponential_barycenter(v, a, g, 0.5)
    y = exponential_barycenter(v + t, a, g, 0.5)
    assert np.allclose(y["barycenter"], x["barycenter"] + t)
    assert np.allclose(y["covariance"], x["covariance"])
    assert np.allclose(y["response"], x["response"])

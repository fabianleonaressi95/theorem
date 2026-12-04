import numpy as np
import pytest

from audits.aquarius_q6_em_bridge import V
from audits.q6_calibrated_embedding import (
    fit_q6_affine_embedding,
    q6_embedding_diagnostics,
    q6_cycles_to_physical_routes,
    solve_calibrated_q6_cycle_network,
)

P = np.array([
    [0.030, 0.011, 0.007, 0.004, 0.002, 0.001],
    [0.002, 0.040, 0.009, 0.003, 0.006, 0.0015],
    [0.004, 0.003, 0.050, 0.008, 0.0025, 0.006],
])
ORIGIN = np.array([0.12, -0.08, 0.03])
ANCHORS = np.vstack((np.zeros(6), np.eye(6)))
MEASURED = ANCHORS @ P.T + ORIGIN
CALIBRATION = fit_q6_affine_embedding(ANCHORS, MEASURED)


def square_cycle():
    lookup = {tuple(v): i for i, v in enumerate(V)}
    return [
        lookup[(0, 0, 0, 0, 0, 0)],
        lookup[(1, 0, 0, 0, 0, 0)],
        lookup[(1, 1, 0, 0, 0, 0)],
        lookup[(0, 1, 0, 0, 0, 0)],
    ]


def test_seven_affinely_independent_anchors_recover_all_six_axis_vectors():
    np.testing.assert_allclose(CALIBRATION["projection_m"], P, atol=1e-14)
    np.testing.assert_allclose(CALIBRATION["origin_m"], ORIGIN, atol=1e-14)
    assert CALIBRATION["design_rank"] == 7
    assert CALIBRATION["anchor_residual_max_m"] < 1e-13


def test_underdetermined_or_dependent_calibration_is_rejected():
    with pytest.raises(ValueError, match="rank"):
        fit_q6_affine_embedding(ANCHORS[:6], MEASURED[:6])
    dependent = np.vstack((np.zeros(6), np.eye(6)[:5], np.eye(6)[0] + np.eye(6)[1]))
    measured = dependent @ P.T + ORIGIN
    with pytest.raises(ValueError, match="rank"):
        fit_q6_affine_embedding(dependent, measured)


def test_embedding_reports_all_vertices_edges_faces_and_no_collapses():
    result = q6_embedding_diagnostics(P, ORIGIN)
    assert result["vertex_positions_m"].shape == (64, 3)
    assert result["edge_pairs"].shape == (192, 2)
    assert result["edge_lengths_m"].shape == (192,)
    assert result["face_area_vectors_m2"].shape == (240, 3)
    assert result["face_areas_m2"].shape == (240,)
    assert result["minimum_vertex_separation_m"] > 0
    assert result["minimum_edge_length_m"] > 0
    assert result["minimum_face_area_m2"] > 0


def test_collapsed_q6_face_is_rejected():
    bad = P.copy()
    bad[:, 1] = 2.0 * bad[:, 0]
    with pytest.raises(ValueError, match="collapses"):
        q6_embedding_diagnostics(bad, ORIGIN)


def test_q6_graph_cycle_maps_to_calibrated_closed_physical_polyline():
    path = square_cycle()
    embedding = q6_embedding_diagnostics(P, ORIGIN)
    routes = q6_cycles_to_physical_routes([path], embedding)
    expected = ORIGIN + np.asarray([np.zeros(3), P[:, 0], P[:, 0] + P[:, 1], P[:, 1]])
    np.testing.assert_allclose(routes[0], expected, atol=1e-14)


def test_calibrated_q6_cycle_drives_physical_route_ac_solver():
    result = solve_calibrated_q6_cycle_network(
        [square_cycle()],
        CALIBRATION,
        np.array([0.0j, 0.0j, 0.01 + 0.0j]),
        50.0,
        wire_radius=1e-5,
        resistivity=1.7e-8,
        quadrature_order=5,
    )
    assert result["route_count"] == 1
    assert result["coil_currents_a"].shape == (1,)
    assert result["geometry_provenance"].startswith("Q6 graph cycles")
    assert result["calibration"]["design_rank"] == 7
    assert result["power_balance_abs_error_w"] < 1e-10

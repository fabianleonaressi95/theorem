import numpy as np
from scripts.audits.q6_psu_antitwin_connection_audit import audit, build_antipodal_actions, build_complex


def test_signed_chain_and_cochain_intertwining():
    edges, edge_index, squares, square_index, d0, d1 = build_complex()
    p0, p1, p2 = build_antipodal_actions(edges, edge_index, squares, square_index)
    assert np.array_equal(p0 @ d0, d0 @ p1)
    assert np.array_equal(p1 @ d1.T, d1.T @ p2)
    assert np.array_equal(p0 @ p0, np.eye(64, dtype=np.int64))
    assert np.array_equal(p1 @ p1, np.eye(192, dtype=np.int64))
    assert np.array_equal(p2 @ p2, np.eye(240, dtype=np.int64))


def test_candidate_connection_and_curvature():
    result = audit()
    assert result["candidate_connection"]["nonzero_edge_count"] == 32
    assert result["connection"]["zero_gauge_residual_max_abs"] == 0
    assert result["curvature"]["nonzero_face_count"] == 32
    assert result["curvature"]["pullback_oddness_residual_max_abs"] == 0
    assert result["curvature"]["anti_twin_residual_max_abs"] == 0
    assert result["all_exact_checks_pass"]


def test_audit_summary_checks_use_correct_chain_matrix_shapes():
    result = audit()
    assert result["antipodal_actions"]["boundary0_intertwining_max_abs"] == 0
    assert result["antipodal_actions"]["boundary1_intertwining_max_abs"] == 0
    assert result["all_exact_checks_pass"] is True

# Trigger a fresh PR synchronization run after fixing aggregate residual shapes.

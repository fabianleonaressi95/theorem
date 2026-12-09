"""Tests for the reduced Case-3 panel phase-cycle system."""
import numpy as np

from scripts.audit_vesica_jitterbug_case3_phase_cycle_reduction import (
    DUPLICATE_NORMAL_PAIRS,
    PANEL_INDEX,
    PANEL_LIST,
    _graph_data,
    build_phase_cycle_matrix,
    fundamental_cycle_matrix,
    panel_tangent_frames,
    panel_triangle_offsets,
    rank_screen,
)


def test_cube_cycle_basis_has_five_independent_cycles():
    edges, _incident = _graph_data()
    cycles = fundamental_cycle_matrix()
    assert cycles.shape == (5, 12)
    assert np.linalg.matrix_rank(cycles) == 5


def test_local_panel_vertices_are_unit_equilateral_and_planar():
    s_c, s_d = 0.41, 0.83
    _nodes, normal_by_panel, frames = panel_tangent_frames(s_c, s_d)
    for panel in PANEL_LIST:
        u, v = frames[panel]
        n = normal_by_panel[panel]
        for phase in (-1.1, 0.2, 1.7):
            for chirality in (-1, 1):
                vertices = panel_triangle_offsets(u, v, n, phase, chirality)
                assert np.allclose(np.sum(vertices, axis=0), 0.0, atol=2e-14)
                assert np.max(np.abs(vertices @ n)) < 2e-14
                distances = [
                    np.linalg.norm(vertices[0] - vertices[1]),
                    np.linalg.norm(vertices[1] - vertices[2]),
                    np.linalg.norm(vertices[2] - vertices[0]),
                ]
                assert np.allclose(distances, 1.0, atol=2e-14)


def test_linear_phase_matrix_equals_direct_cycle_sums():
    s_c, s_d = 0.365, 0.761
    phases = np.linspace(-1.0, 1.3, 8)
    chirality = (-1, 1, -1, 1, 1, -1, 1, -1)
    matrix, cycles, incident = build_phase_cycle_matrix(s_c, s_d, chirality)
    _nodes, normal_by_panel, frames = panel_tangent_frames(s_c, s_d)

    phase_vector = np.column_stack((np.cos(phases), np.sin(phases))).reshape(16)
    direct_edge_differences = []
    edges, _ = _graph_data()
    for p, q in edges:
        u_p, v_p = frames[p]
        u_q, v_q = frames[q]
        vertices_p = panel_triangle_offsets(
            u_p, v_p, normal_by_panel[p], phases[PANEL_INDEX[p]],
            chirality[PANEL_INDEX[p]],
        )
        vertices_q = panel_triangle_offsets(
            u_q, v_q, normal_by_panel[q], phases[PANEL_INDEX[q]],
            chirality[PANEL_INDEX[q]],
        )
        kp = incident[p].index((p, q))
        kq = incident[q].index((p, q))
        direct_edge_differences.append(
            np.sqrt(3.0) * (vertices_p[kp] - vertices_q[kq])
        )

    direct_cycles = cycles @ np.asarray(direct_edge_differences)
    matrix_cycles = (matrix @ phase_vector).reshape(5, 3)
    assert np.allclose(matrix_cycles, direct_cycles, atol=3e-14, rtol=3e-14)


def test_all_generic_chirality_matrices_have_full_row_rank():
    report = rank_screen()
    assert report["status"] == "PASS"
    assert report["phase_cycle_system"]["chirality_patterns_screened"] == 256
    assert report["generic_rank_distributions"] == {
        "generic_0p7_1p3": {"15": 256},
        "generic_1p0_1p5": {"15": 256},
    }


def test_diagonal_rank_drop_is_confined_to_reported_chirality_patterns():
    report = rank_screen()
    first = report["diagonal_rank_distributions"]["1.2446686345053117"]
    assert first["rank_distribution"] == {"15": 240, "14": 16}
    assert first["rank_14_pattern_count"] == 16
    assert first["all_rank_14_patterns_flip_each_duplicate_normal_pair"] is True

    second = report["diagonal_rank_distributions"]["2.0943951023931953"]
    assert second["rank_distribution"] == {"15": 160, "14": 92, "13": 2, "12": 2}
    assert second["rank_14_pattern_count"] == 92
    assert second["all_rank_14_patterns_flip_each_duplicate_normal_pair"] is False

"""Tests for the source-grounded Figure 6-18 stage inventory."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from audit_stuart_figure_6_18 import audit, load_data


def test_four_source_stages_and_reported_sequence():
    result = audit()
    assert result["status"] == "PASS"
    assert result["stage_count"] == 4
    assert result["transition_count"] == 3
    assert [stage["id"] for stage in result["stages"]] == [
        "octahedron", "icosahedron", "cuboctahedron", "cube"
    ]


def test_exact_stage_f_vectors_and_face_incidences():
    result = audit()
    assert [stage["f_vector"] for stage in result["stages"]] == [
        [6, 12, 8],
        [12, 30, 20],
        [12, 24, 14],
        [8, 12, 6],
    ]
    assert all(stage["euler_characteristic"] == 2 for stage in result["stages"])
    assert all(
        stage["face_edge_incidences"] == stage["twice_edges"]
        for stage in result["stages"]
    )


def test_cuboctahedron_phase_has_eight_triangles_and_six_squares():
    data = load_data()
    stage = next(s for s in data["stages"] if s["id"] == "cuboctahedron")
    assert stage["face_size_counts"] == {"3": 8, "4": 6}


def test_no_transition_matrix_is_claimed():
    result = audit()
    assert result["transition_matrices_constructed"] is False
    data = load_data()
    assert "edge-to-face incidence matrix" in data["not_encoded"]
    assert "chain maps between stage complexes" in data["not_encoded"]


def test_panel_event_ledger_preserves_source_uncertainty():
    data = load_data()
    events = data["figure_phase_events"]
    assert [event["panel"] for event in events] == ["a", "d", "e", "g", "h", "l"]
    assert events[1]["source_status"] == "FIGURE_PANEL_NOT_SEPARATELY_CLASSIFIED"
    assert events[3]["face_event"] == {"remove_face_size": 3, "count": 8}
    assert events[4]["face_event"] == {"position_face_size": 4, "count": 6}
    assert data["transition_model"]["ordinary_chain_map_claimed"] is False
    assert "INCIDENCE_SURGERY_OPEN" in data["epistemic_status"] or (
        data["transition_model"]["type"] == "stratified_incidence_surgery"
    )


def test_triangle_removal_and_square_placement_are_not_face_bijections():
    data = load_data()
    g = next(event for event in data["figure_phase_events"] if event["panel"] == "g")
    h = next(event for event in data["figure_phase_events"] if event["panel"] == "h")
    assert g["kind"] == "incidence_change_event"
    assert h["kind"] == "incidence_reconfiguration_event"
    assert "no face-by-face correspondence" in h["note"]

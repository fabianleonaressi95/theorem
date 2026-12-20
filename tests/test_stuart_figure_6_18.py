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

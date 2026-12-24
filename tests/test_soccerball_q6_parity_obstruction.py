from src.soccerball_q6_parity_obstruction import (
    soccerball_q6_parity_obstruction_report,
)


def test_pentagons_obstruct_edge_preserving_map_to_q6():
    report = soccerball_q6_parity_obstruction_report()
    assert report["source_vertices"] == 60
    assert report["source_faces"] == 32
    assert report["source_face_length_histogram"] == {"5": 12, "6": 20}
    assert report["source_odd_face_lengths"] == [5]
    assert report["target_bipartition_class_sizes"] == [32, 32]
    assert report["target_bipartite_certificate_valid"] is True
    assert report["target_has_odd_closed_walks"] is False
    assert report["edge_preserving_graph_homomorphism_exists"] is False
    assert report["uniform_one_subdivision_face_lengths"] == {"5": 10, "6": 12}
    assert report["one_subdivision_removes_this_parity_obstruction"] is True
    assert report["one_subdivision_suffices_for_embedding"] is False

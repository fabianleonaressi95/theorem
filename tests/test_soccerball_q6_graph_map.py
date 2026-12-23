from src.soccerball_q6_graph_map import soccerball_to_q6_graph_map_report


def test_soccerball_to_q6_graph_map_is_well_formed_but_not_overclaimed():
    report = soccerball_to_q6_graph_map_report()
    assert report["source_vertex_count"] == 60
    assert report["target_vertex_count"] == 64
    assert report["mapped_vertex_count"] == 60
    assert report["unused_q6_states"] == [60, 61, 62, 63]
    assert report["source_edge_count"] == 90
    assert report["source_face_count"] == 32
    assert report["all_face_boundary_walks_closed"] is True
    assert report["is_cellular_embedding"] is False
    assert report["connection_pullback_defined"] is False
    assert report["edge_path_length_min_max"][0] >= 1
    assert report["edge_path_length_min_max"][1] <= 6
    assert report["distinct_q6_edges_used"] > 0

from audits.q6_600cell_to_q6_chain_map import audit


def test_explicit_non_equivariant_chain_map_600cell_to_q6():
    result = audit()
    assert result["source_cells"] == [120, 720, 1200, 600]
    assert result["target_cells"] == [64, 192, 240]
    assert result["verified_over"] == "Z"
    assert result["nonzero_source_edges_with_nonzero_image"] > 0
    assert result["nonzero_source_triangles_with_nonzero_image"] > 0
    assert result["equivariant"] is False
    assert result["canonical"] is False
    assert result["psu_anti_twin_identification"] is False

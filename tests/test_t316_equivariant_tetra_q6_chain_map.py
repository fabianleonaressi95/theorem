from scripts.audits.t316_equivariant_tetra_q6_chain_map import build_map


def test_tetrahedral_boundary_maps_equivariantly_and_nontrivially_to_q6():
    result = build_map()
    assert result["group_order"] == 24
    assert result["source_cells_by_degree"] == [4, 6, 4]
    assert result["target_cells_by_degree"] == [64, 192, 240]
    assert result["equivariance_checked_for_all_24_group_elements"]
    assert result["all_four_face_images_are_2_cycles"]
    assert result["fundamental_cycle_image_nonzero"]
    assert result["induced_H2_map_nonzero"]
    assert result["extends_over_filled_3_simplex"] is False

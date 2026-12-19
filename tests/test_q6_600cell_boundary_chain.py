from audits.q6_600cell_boundary_chain import audit


def test_600_cell_and_q6_boundary_chain_audit():
    result = audit()
    cell = result["600_cell"]
    assert cell["cells_by_dimension"] == [120, 720, 1200, 600]
    assert cell["modular_ranks"] == [119, 601, 599]
    assert cell["local_incidence"] == {
        "one_skeleton_connected": True,
        "vertex_degree": [12],
        "triangles_per_edge": [5],
        "tetrahedra_per_edge": [5],
        "tetrahedra_per_triangle": [2],
        "triangles_per_vertex": [30],
        "tetrahedra_per_vertex": [20],
        "triangular_faces_per_tetrahedron": [4],
    }
    assert cell["coherent_outward_orientation"] == {
        "every_triangle_has_two_incident_facets": True,
        "induced_facet_boundary_signs": "opposite",
    }
    assert result["Q6_2_skeleton"]["cells_by_dimension"] == [64, 192, 240]
    assert result["Q6_2_skeleton"]["one_skeleton_connected"] is True
    assert result["Q6_2_skeleton"]["modular_ranks"] == [63, 129]

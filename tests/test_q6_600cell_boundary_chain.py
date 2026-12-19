from audits.q6_600cell_boundary_chain import audit


def test_600_cell_and_q6_boundary_chain_audit():
    result = audit()
    assert result["600_cell"]["cells_by_dimension"] == [120, 720, 1200, 600]
    assert result["600_cell"]["modular_ranks"] == [119, 601, 599]
    assert result["Q6_2_skeleton"]["cells_by_dimension"] == [64, 192, 240]
    assert result["Q6_2_skeleton"]["modular_ranks"] == [63, 129]

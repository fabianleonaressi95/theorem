from audits.rgs_ideal_q6_cubical_chain import audit


def test_antipodal_map_is_cubical_chain_map():
    result = audit()
    assert result["status"] == "PASS"
    assert result["cell_counts_by_dimension"] == {
        "0": 64, "1": 192, "2": 240, "3": 160,
        "4": 60, "5": 12, "6": 1,
    }
    assert all(result["chain_map_commutation_J_boundary"].values())

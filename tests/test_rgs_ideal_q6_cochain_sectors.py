from audits.rgs_ideal_q6_cochain_sectors import audit


def test_antipodal_z2_cochain_sector_audit():
    result = audit()
    assert result["status"] == "PASS"
    assert result["cell_counts"] == [64, 192, 240, 160, 60, 12, 1]
    assert all(result["chain_map_checks"].values())
    assert all(result["cochain_map_checks"].values())
    assert result["sector_dimensions"] == {
        "0": {"even": 32, "odd": 32},
        "1": {"even": 96, "odd": 96},
        "2": {"even": 120, "odd": 120},
        "3": {"even": 80, "odd": 80},
        "4": {"even": 30, "odd": 30},
        "5": {"even": 6, "odd": 6},
        "6": {"even": 1, "odd": 0},
    }
    assert result["sector_euler_characteristics"] == {"even": 1, "odd": 0}

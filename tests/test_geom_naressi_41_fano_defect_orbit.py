from audits.geom_naressi_41_fano_defect_orbit import audit


def test_exact_fano_singer_orbit_and_difference_set():
    result = audit()
    assert result["status"] == "EXACT_CERTIFICATE"
    assert result["matrix_order_mod_2"] == 7
    assert result["orbit_size"] == 7
    assert result["fano_blocks"] == 7
    assert result["point_pairs"] == 21
    assert result["pair_multiplicity"] == 1
    assert result["all_checks"] == "PASS"

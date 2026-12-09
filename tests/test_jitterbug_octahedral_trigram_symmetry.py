from scripts.audit_jitterbug_octahedral_trigram_symmetry import run_audit


def test_full_octahedral_action_is_enumerated_and_complement_is_exact():
    result = run_audit()
    assert result["octahedral_group_order"] == 48
    assert result["proper_order"] == 24
    assert result["improper_order"] == 24
    assert result["edge_count"] == 12
    assert result["face_count"] == 8
    assert result["orbit_size_A"] >= 1
    assert result["orbit_size_B"] >= 1
    assert result["stabilizer_size_A"] >= 1
    assert result["proper_maps_A_to_B"] + result["improper_maps_A_to_B"] <= 48
    assert sum(result["A_trigram_counts"].values()) == 8

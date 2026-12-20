from scripts.audits.q6_mobius_equivariant_meridian_t253 import audit


def test_s6_and_dihedral_stabilizers_are_exact():
    result = audit()
    assert result["ambient_action"]["order"] == 720
    assert result["cycle"]["stabilizer_order_in_S6"] == 12
    assert result["cycle"]["stabilizer_identification"].startswith("D12")
    assert result["selected_meridian"]["S6_stabilizer_order"] == 24
    assert result["selected_meridian"]["S6_orbit_size"] == 30
    assert result["selected_meridian"]["cycle_stabilizer_edge_stabilizer_order"] == 1
    assert result["selected_meridian"]["D12_orbit_size_on_selected_cycle_edge"] == 12


def test_all_twelve_local_meridians_have_odd_boundary_pairing():
    result = audit()
    counts = result["chain_pairing"]["boundary_edge_incidence_counts"]
    assert len(counts) == 12
    assert all(row["coefficient_mod2"] == 1 for row in counts)
    assert result["chain_pairing"]["all_12_local_linking_parities_odd"] is True


def test_transport_does_not_claim_invariant_fixed_filling_or_defect():
    result = audit()
    assert result["filling_symmetry"]["chosen_C24_stabilizer_order_in_S6"] == 2
    assert result["filling_symmetry"]["D12_preserves_chosen_filling"] is False
    assert result["equivariance"]["fixed_defect_invariant_under_full_S6"] is False
    assert result["equivariance"]["equivariant_family_exists_at_finite_incidence_level"] is True

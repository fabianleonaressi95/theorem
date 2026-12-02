from audits.rgs_ideal_q6_psu_intertwiner import audit


def test_q6_psu_intertwiner_scope_and_obstruction():
    result = audit()
    assert result["status"] == "PASS"
    assert result["selected_six_orbit"]["antipode_equals_D6_half_turn"]
    assert result["selected_six_orbit"]["channel_sheet_exchange_matches"]
    assert result["full_Q6_cochain_dimension"] == 729
    assert result["PSU_scalar_two_sheet_dimension"] == 128
    assert result["PSU_rank2_fibre_two_sheet_dimension"] == 256
    assert result["checks"]["no_full_cochain_unitary_to_scalar_two_sheet"]
    assert result["checks"]["no_full_cochain_unitary_to_rank2_fibre_two_sheet"]

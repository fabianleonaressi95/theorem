from audits.rgs_ideal_q6_ideal_intertwiner import audit


def test_ideal_selected_q6_psu_intertwiner():
    result = audit()
    assert result["status"] == "PASS"
    assert result["ideal_quotient_sector_dimension"] == 64
    assert result["identities"]["tau U = U J"]
    assert result["identities"]["L_PSU U = U L_Q6"]
    assert result["identities"]["(s*g_all) U = U"]

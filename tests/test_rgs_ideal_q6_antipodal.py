from audits.rgs_ideal_q6_antipodal import audit


def test_antipodal_q6_ideal_audit():
    result = audit()
    assert result["status"] == "PASS"
    assert all(result["checks"].values())
    assert result["orbits"] == 32
    assert result["edge_count"] == 192

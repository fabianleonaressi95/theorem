from scripts.audit_vesica_p2_sheet_transport_obstruction import audit

def test_exact_d3_and_transport_audit():
    report = audit()
    assert report["status"] == "PASS"
    assert all(report["checks"].values())

def test_d3_does_not_select_one_equivalent_copy():
    report = audit()
    assert report["D3"]["character_identity_rotation_reflection"] == [2, -1, 0]
    assert "does not canonically select" in report["D3"]["conclusion"]

def test_candidate_does_not_remove_level_one():
    report = audit()
    assert "retains mu=1/2" in report["transport"]["conclusion"]

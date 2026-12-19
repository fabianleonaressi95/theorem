from scripts.audit_e8_h3_minkowski import run_audit


def test_e8_h3_induces_nontrivial_minkowski_action_inside_e10():
    result = run_audit()
    assert result["all_exact_checks_pass"], result["checks"]
    assert result["H3_order"] == 120
    assert result["A5_order"] == 60
    assert result["timelike_norm"] == -2

from scripts.audit_h3_d6_q6_lorentzian import run_audit


def test_exact_h3_d6_q6_and_lorentzian_bridge():
    result = run_audit()
    assert result["all_exact_checks_pass"], result["checks"]
    assert result["group_order_H3"] == 120
    assert result["Q6_corner_H3_orbit_sizes"] == [12, 12, 20, 20]

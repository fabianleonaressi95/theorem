from scripts.audit_e10_d6_parabolic_minkowski import run_audit


def test_exact_d6_parabolic_minkowski_decomposition():
    result = run_audit()
    assert result["all_exact_checks_pass"], result["checks"]

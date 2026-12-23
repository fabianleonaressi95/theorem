from scripts.audit_d6_e10_coxeter_obstruction import run_audit


def test_exact_d6_e10_coxeter_generator_obstruction():
    result = run_audit()
    assert result["all_exact_checks_pass"], result["checks"]

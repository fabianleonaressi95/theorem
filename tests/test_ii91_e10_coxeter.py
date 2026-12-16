from scripts.audit_ii91_e10_coxeter import exact_audit, spectral_diagnostic


def test_exact_ii91_e10_coxeter_certificates():
    result = exact_audit()
    assert result["all_exact_checks_pass"], result["checks"]


def test_four_candidate_3plus1_splittings_are_spectrally_visible():
    result = spectral_diagnostic()
    assert result["four_candidate_physical_3plus1_splittings"]
    assert result["unit_circle_eigenvalue_count"] == 8
    assert len(result["real_eigenvalues"]) == 2

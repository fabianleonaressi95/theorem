from audits.audit_m3_maxwell_harmonic_constitutive_reduction import run_audit


def test_maxwell_curvature_vanishes_on_harmonic_triplet():
    result = run_audit()
    assert result["cochain_operators"]["D1_H_exact_zero"]
    assert result["maxwell_action"]["magnetic_energy_on_H1"] == "identically zero"
    assert result["maxwell_action"]["magnetic_harmonic_matrix"] == [
        ["0", "0", "0"], ["0", "0", "0"], ["0", "0", "0"]
    ]


def test_hodge_constitutive_metric_is_positive_family():
    result = run_audit()
    assert result["constitutive_law"]["C1_positive_for"] == "alpha >= 0"
    assert result["maxwell_action"]["reduced_L"] == "1/2*qdot.T*M_alpha*qdot"


def test_no_false_propagating_modes_or_cartan_claim():
    result = run_audit()
    assert result["maxwell_action"]["restoring_frequencies"] == ["0", "0", "0"]
    assert result["cartan_extension"]["status"] == "OPEN"
    assert result["refinement"]["status"] == "NOT_TESTED"

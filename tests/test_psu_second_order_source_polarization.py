from audits.psu_second_order_source_polarization import polarization_residuals


def test_common_relative_source_polarization_identities():
    result = polarization_residuals()
    assert result["status"] == "PASS"
    assert result["common_identity_residual"] < 1e-11
    assert result["relative_identity_residual"] < 1e-11


def test_pure_relative_rotation_has_even_common_quadratic_source():
    result = polarization_residuals()
    assert result["pure_relative_common_norm"] > 0.0
    assert result["pure_relative_difference_norm"] < 1e-11
    assert result["pure_relative_evenness_residual"] < 1e-11


def test_audit_does_not_claim_a_physical_q6_coefficient():
    result = polarization_residuals()
    assert result["epistemic_status"] == "ALGEBRAIC_POLARIZATION_ONLY"
    assert "physical kappa_49" in " ".join(result["not_established"])

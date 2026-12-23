from scripts.audits.psu_antitwin_covariant_action_reconstruction import (
    audit,
    minkowski_null_contraction,
    proportional_interaction_null_contraction,
)


def test_radial_null_vector_is_null():
    assert minkowski_null_contraction((1.0, 1.0, 0.0, 0.0)) == 0.0


def test_metric_proportional_interaction_has_zero_null_contraction():
    for coefficient in (-1.0e6, -1.0, 0.0, 1.0, 1.0e6):
        assert proportional_interaction_null_contraction(
            coefficient, (1.0, 1.0, 0.0, 0.0)
        ) == 0.0


def test_audit_does_not_claim_a_psu_source():
    result = audit()
    assert result["max_abs_null_contraction"] == 0.0
    assert "a PSU covariant action" in result["not_established"]

"""Regression tests for the exact Q6 metric source-lift construction."""
from scripts.audit_q6_metric_source_lift import audit_level


def test_q6_mass_conservation_and_source_lift_exact():
    for n in (1, 2, 3):
        result = audit_level(n)
        assert result["mass_conservation_exact"] is True
        assert result["source_mean_zero_exact"] is True
        assert result["tree_flux_lift"]["exact_incidence_residual_zero"] is True
        assert result["identity_verified_exactly"] is True
        assert result["tree_flux_lift"]["tree_edges_used"] == result["counts_fine"][0] - 1

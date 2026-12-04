import numpy as np

from scripts.audit_q6_feec_pullback_hodge_energy import pullback_hodge_energy_audit


def test_q6_feec_hodge_energy_pullback_is_split_and_finite():
    result = pullback_hodge_energy_audit(n_values=(2,))
    row = result["rows"][0]
    for key in (
        "coexact_energy_pullback_relative_defect",
        "exact_energy_pullback_relative_defect",
        "full_hodge_energy_pullback_relative_defect",
        "codifferential_intertwining_relative_defect",
    ):
        assert np.isfinite(row[key])
    # The coexact summand is controlled directly by the commuting d1 map
    # and the 2-form mass isometry.
    assert row["coexact_energy_pullback_relative_defect"] < 1e-9
    assert row["coarse_exact_energy_frobenius"] > 0
    assert row["coarse_coexact_energy_frobenius"] > 0

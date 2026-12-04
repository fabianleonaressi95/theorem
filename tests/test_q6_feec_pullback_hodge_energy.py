import numpy as np

from scripts.audit_q6_feec_pullback_hodge_energy import pullback_hodge_energy_audit


def test_q6_feec_hodge_energy_pullback_is_split_and_finite():
    result = pullback_hodge_energy_audit(n_values=(2, 3, 4))
    assert len(result["rows"]) == 3
    for row in result["rows"]:
        for key in (
            "coexact_energy_pullback_relative_defect",
            "exact_energy_pullback_relative_defect",
            "full_hodge_energy_pullback_relative_defect",
            "codifferential_intertwining_relative_defect",
        ):
            assert np.isfinite(row[key])

        # The coexact summand follows from d1-commutation and M2-isometry.
        assert row["coexact_energy_pullback_relative_defect"] < 1e-9

        # The present inclusion does NOT intertwine the codifferential:
        # preserve this negative result so it cannot be mistaken for a
        # full Hodge-1 energy compatibility theorem.
        assert row["codifferential_intertwining_relative_defect"] > 1.0
        assert row["exact_energy_pullback_relative_defect"] > 0.3
        assert row["full_hodge_energy_pullback_relative_defect"] > 0.2

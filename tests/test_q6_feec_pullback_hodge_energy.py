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
            "strong_codifferential_intertwining_relative_defect",
            "projected_codifferential_intertwining_relative_defect",
            "exact_energy_excess_factorization_relative_defect",
        ):
            assert np.isfinite(row[key])

        # Coexact pullback is exact from d1-commutation and M2-isometry.
        assert row["coexact_energy_pullback_relative_defect"] < 1e-9

        # The strong codifferential identity is not expected: fine 0-forms
        # contain an orthogonal complement to the coarse 0-form image.
        assert row["strong_codifferential_intertwining_relative_defect"] > 1.0

        # Its M0-orthogonal projection DOES intertwine, by adjointness,
        # d0-commutation, and M1-isometry.
        assert row["projected_codifferential_intertwining_relative_defect"] < 1e-8

        # The missing fine-scale component is exactly the PSD energy excess.
        assert row["exact_energy_excess_factorization_relative_defect"] < 1e-8
        assert row["exact_energy_excess_frobenius"] > 0.0

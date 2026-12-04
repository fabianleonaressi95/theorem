import numpy as np

from scripts.audit_q6_feec_pullback_hodge_energy import pullback_hodge_energy_audit


def test_q6_feec_hodge_energy_pullback_is_split_and_finite():
    result = pullback_hodge_energy_audit(n_values=(2, 3, 4))
    rows = result["rows"]
    assert [row["n"] for row in rows] == [2, 3, 4]

    for row in rows:
        for key in (
            "coexact_energy_pullback_relative_defect",
            "exact_energy_pullback_relative_defect",
            "full_hodge_energy_pullback_relative_defect",
            "codifferential_intertwining_relative_defect",
        ):
            assert np.isfinite(row[key])

        # The coexact summand follows exactly from d1_f I1 = I2 d1_c
        # and the assembled degree-2 mass isometry.
        assert row["coexact_energy_pullback_relative_defect"] < 1e-12
        assert row["coarse_exact_energy_frobenius"] > 0
        assert row["coarse_coexact_energy_frobenius"] > 0

        # The exact/codifferential part is not assumed to intertwine:
        # preserve the observed nonzero defect as an explicit diagnostic.
        assert row["exact_energy_pullback_relative_defect"] > 0.3
        assert row["codifferential_intertwining_relative_defect"] > 1.0

    # Current finite-level data show worsening, not convergence, for the
    # exact-energy pullback. This is diagnostic, not a theorem about limits.
    exact_defects = [row["exact_energy_pullback_relative_defect"] for row in rows]
    assert exact_defects[0] < exact_defects[1] < exact_defects[2]

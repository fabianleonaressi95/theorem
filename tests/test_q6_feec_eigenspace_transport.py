"""Regression tests for M1-metric low-eigenspace transport."""
import numpy as np

from scripts.audit_q6_feec_eigenspace_transport import compare_low_eigenspaces


def test_low_eigenspace_transport_is_full_rank_and_resolved_at_n2_n3():
    result = compare_low_eigenspaces((2, 3), k=6)
    rows = result["rows"]
    assert [row["n"] for row in rows] == [2, 3]
    for row in rows:
        assert row["transported_rank"] == 6, row
        assert row["subspace_dimension"] == 6
        assert row["fine_max_relative_residual"] < 1e-7, row
        assert row["coarse_max_relative_residual"] < 1e-7, row
        assert np.all(np.isfinite(row["principal_angle_degrees"])), row
        assert len(row["principal_angle_degrees"]) == 6
        assert 0.0 <= row["maximum_principal_angle_degrees"] <= 90.0

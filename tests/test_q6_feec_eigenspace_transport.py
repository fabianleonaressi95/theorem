"""Regression tests for M1-metric low-eigenspace transport."""
import numpy as np

from scripts.audit_q6_feec_eigenspace_transport import compare_low_eigenspaces


def test_low_eigenspace_transport_is_full_rank_and_resolved_at_n2():
    result = compare_low_eigenspaces((2,), k=6)
    row = result["rows"][0]
    assert row["transported_rank"] == 6, row
    assert row["subspace_dimension"] == 6
    assert row["fine_max_relative_residual"] < 1e-7, row
    assert np.all(np.isfinite(row["principal_angle_degrees"])), row
    assert 0.0 <= row["maximum_principal_angle_degrees"] <= 90.0


def test_low_eigenspace_transport_reports_refinement_dependence():
    result = compare_low_eigenspaces((2, 3), k=6)
    rows = result["rows"]
    assert [row["n"] for row in rows] == [2, 3]
    assert all(row["transported_rank"] == 6 for row in rows)
    assert all(row["fine_max_relative_residual"] < 1e-7 for row in rows)
    assert all(len(row["principal_angle_degrees"]) == 6 for row in rows)

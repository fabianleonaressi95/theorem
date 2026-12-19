import numpy as np

from src.q6_flat_boundary_audit import flat_boundary_compatibility_report


def test_flat_boundary_audit_resolves_three_refinement_levels():
    report = flat_boundary_compatibility_report(levels=(1, 2, 3))
    assert report["status"] == "NUMERIC_FLAT_BOUNDARY_COMPATIBILITY_DIAGNOSTIC"
    assert [row["n"] for row in report["rows"]] == [1, 2, 3]

    for row in report["rows"]:
        assert row["flat_curvature_fro"] < 1e-10
        assert np.isfinite(row["relative_flat_residual"])
        assert row["flat_hodge_minus_rough_fro"] >= 0
        assert row["block_norm_square_closure_error"] < 1e-6
        fractions = (
            row["boundary_block_fraction_of_residual_sq"]
            + row["interior_block_fraction_of_residual_sq"]
            + row["mixed_block_fraction_of_residual_sq"]
        )
        assert abs(fractions - 1.0) < 1e-8

    assert report["rows"][0]["interior_edges"] == 0
    assert report["rows"][1]["interior_edges"] == 0
    assert report["rows"][2]["interior_edges"] == 192

    assert report["rows"][0]["interior_relative_residual"] is None
    for row in report["rows"][:2]:
        assert row["interior_dof_count"] == 0
        assert row["interior_relative_residual"] is None
    row = report["rows"][2]
    assert row["interior_dof_count"] == 3 * row["interior_edges"]
    assert row["interior_hodge_fro"] > 0
    assert row["interior_rough_fro"] >= 0
    assert np.isfinite(row["interior_relative_residual"])
    assert row["interior_relative_residual"] > 0
    assert report["rows"][1]["interior_edges"] == 12
    assert report["rows"][2]["interior_edges"] == 576

    assert report["rows"][0]["interior_relative_residual"] is None
    for row in report["rows"][1:]:
        assert row["interior_dof_count"] == 3 * row["interior_edges"]
        assert row["interior_hodge_fro"] > 0
        assert row["interior_rough_fro"] >= 0
        assert np.isfinite(row["interior_relative_residual"])
        assert row["interior_relative_residual"] > 0

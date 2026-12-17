import numpy as np

from src.q6_flat_boundary_audit import flat_boundary_compatibility_report


def test_flat_boundary_audit_resolves_three_refinement_levels():
    report = flat_boundary_compatibility_report(levels=(1, 2, 3))
    assert report["status"] == "NUMERIC_FLAT_BOUNDARY_COMPATIBILITY_DIAGNOSTIC"
    assert [row["n"] for row in report["rows"]] == [1, 2, 3]
def test_flat_boundary_audit_separates_boundary_and_interior_blocks():
    report = flat_boundary_compatibility_report(levels=(1, 2))
    assert report["status"] == "NUMERIC_FLAT_BOUNDARY_COMPATIBILITY_DIAGNOSTIC"
    assert len(report["rows"]) == 2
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
    assert report["rows"][1]["interior_edges"] == 12
    assert report["rows"][2]["interior_edges"] == 576
        assert row["block_norm_square_closure_error"] < 1e-7
    assert report["rows"][0]["interior_edges"] == 0
    assert report["rows"][1]["interior_edges"] > 0

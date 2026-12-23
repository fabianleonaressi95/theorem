import numpy as np

from src.q6_regge_weitzenboeck_sensitivity import (
    regge_weitzenboeck_sensitivity_report,
)


def test_controlled_curvature_sweep_separates_flat_and_curved_bulk():
    report = regge_weitzenboeck_sensitivity_report(
        levels=(1, 2, 3), targets=(10.0, 12.0, 15.0)
    )
    assert report["status"] == "NUMERIC_CONTROLLED_SO3_CURVATURE_SENSITIVITY"
    assert "NOT" in report["critical_nonidentification"]

    rows = report["rows"]
    assert len(rows) == 12
    for n in (1, 2, 3):
        at_level = [row for row in rows if row["n"] == n]
        assert len(at_level) == 4
        flat = next(row for row in at_level if row["target"] == "flat")
        assert flat["rms_plaquette_holonomy_degrees"] < 1e-8
        assert flat["global_curvature_fro"] < 1e-9
        assert flat["strict_interior_edges"] == (192 if n == 3 else 0)
        for row in at_level:
            assert np.isfinite(row["global_split_residual_fro"])
            assert np.isfinite(row["global_hodge_fro"])
            if n == 3:
                assert row["strict_interior_dofs"] == 576
                assert np.isfinite(row["interior_relative_residual"])
                assert np.isfinite(row["interior_curvature_to_hodge_ratio"])
            else:
                assert row["interior_relative_residual"] is None

    for target in (10.0, 12.0, 15.0):
        row = next(
            row for row in rows
            if row["n"] == 1 and row["target"] == f"{target:g}_deg_RMS_on_K1"
        )
        assert abs(row["rms_plaquette_holonomy_degrees"] - target) < 1e-5

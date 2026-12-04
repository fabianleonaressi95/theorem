import numpy as np

from scripts.audit_q6_feec_spectral_window_capture import spectral_window_capture


def test_spectral_window_capture_is_finite_and_nested():
    result = spectral_window_capture(n_values=(2,), windows=(6, 12, 24))
    row = result["rows"][0]
    assert row["transported_rank"] == 6
    assert row["nested_window_max_angle_monotone"]
    assert len(row["windows"]) == 3
    assert [item["k_fine"] for item in row["windows"]] == [6, 12, 24]
    angles = [item["maximum_principal_angle_degrees"] for item in row["windows"]]
    assert all(np.isfinite(angles))
    assert all(0.0 <= angle <= 90.0 + 1e-7 for angle in angles)
    assert np.isfinite(row["relative_invariance_residual"])
    assert len(row["rayleigh_ritz_eigenvalues"]) == 6

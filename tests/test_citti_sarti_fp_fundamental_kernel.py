import pytest

from scripts.audits.citti_sarti_fp_fundamental_kernel import solve_kernel, audit


def test_transition_density_is_nonnegative_and_mass_controlled():
    result = solve_kernel(nx=21, ny=21, ntheta=20, dt=0.001, steps=40)
    assert result["minimum_density"] >= -1e-12
    assert result["mass"] == pytest.approx(1.0, abs=0.08)


def test_transition_density_has_finite_time_and_correct_grid():
    result = solve_kernel(nx=19, ny=19, ntheta=16, dt=0.001, steps=20)
    assert result["time"] == pytest.approx(0.02)
    assert result["density"].shape == (19, 19, 16)


def test_two_resolution_audit_reports_moment_and_boundary_diagnostics():
    result = audit()
    assert result["operator"] == "FP = X1 + X2^2"
    assert result["moment_difference_l2"] >= 0
    assert result["mass_error_max"] < 0.08
    assert result["boundary_fraction_max"] < 0.2
    assert result["positivity"]

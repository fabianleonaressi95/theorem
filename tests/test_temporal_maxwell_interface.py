import numpy as np
import pytest

from src.temporal_maxwell_interface import (
    audit_temporal_interface,
    sample_post_quench,
    solve_temporal_interface,
)


def test_no_quench_gives_no_temporal_reflection():
    result = solve_temporal_interface(2.0, 4.0, 9.0, 4.0, 9.0)
    assert result.transmitted_amplitude == pytest.approx(1.0)
    assert result.reflected_amplitude == pytest.approx(0.0, abs=1e-14)
    assert result.omega2 == pytest.approx(result.omega1)
    assert all(audit_temporal_interface(result).values())


def test_temporal_matching_continuity_for_epsilon_quench():
    result = solve_temporal_interface(
        k=3.0, eps1=2.0, mu1=5.0, eps2=8.0, mu2=5.0,
        incident_amplitude=1.25 - 0.5j,
    )
    assert result.D_jump_residual < 1e-12
    assert result.B_jump_residual < 1e-12
    assert result.transmitted_amplitude + result.reflected_amplitude == pytest.approx(
        (2.0 / 8.0) * (1.25 - 0.5j)
    )


def test_temporal_matching_continuity_for_mu_quench():
    result = solve_temporal_interface(
        k=1.7, eps1=3.0, mu1=2.0, eps2=3.0, mu2=11.0
    )
    assert result.D_jump_residual < 1e-12
    assert result.B_jump_residual < 1e-12


def test_post_quench_fields_match_interface_data_at_zero():
    E0 = 0.7 + 0.2j
    result = solve_temporal_interface(1.2, 2.0, 3.0, 5.0, 7.0, E0)
    E, H = sample_post_quench(result, np.array([0.0]))
    assert E[0] == pytest.approx((2.0 / 5.0) * E0)
    # H is determined by B continuity; this is not generally E/Z1.
    expected_H = (3.0 / 7.0) * (E0 / result.impedance1)
    assert H[0] == pytest.approx(expected_H)


def test_negative_k_reverses_magnetic_orientation_not_matching():
    positive = solve_temporal_interface(2.0, 2.0, 4.0, 6.0, 5.0)
    negative = solve_temporal_interface(-2.0, 2.0, 4.0, 6.0, 5.0)
    assert negative.transmitted_amplitude == pytest.approx(
        positive.transmitted_amplitude
    )
    assert negative.reflected_amplitude == pytest.approx(
        positive.reflected_amplitude
    )
    _, hp = sample_post_quench(positive, np.array([0.0]))
    _, hn = sample_post_quench(negative, np.array([0.0]))
    assert hn[0] == pytest.approx(-hp[0])


@pytest.mark.parametrize("kwargs", [
    {"k": 0.0, "eps1": 1, "mu1": 1, "eps2": 1, "mu2": 1},
    {"k": 1, "eps1": 0, "mu1": 1, "eps2": 1, "mu2": 1},
    {"k": 1, "eps1": 1, "mu1": -1, "eps2": 1, "mu2": 1},
])
def test_invalid_parameters_are_rejected(kwargs):
    with pytest.raises(ValueError):
        solve_temporal_interface(**kwargs)

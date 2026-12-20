import math

import pytest

from src.q6_eye_observables import (
    binocular_excursion,
    eye_excursion,
    spherical_distance,
)


def test_zero_excursion_at_each_eye_calibration():
    ref_l = (1.0, 0.0, 0.0)
    ref_r = (0.0, 1.0, 0.0)
    result = binocular_excursion(ref_l, ref_r, ref_l, ref_r)
    assert result.g_left == pytest.approx(0.0)
    assert result.g_right == pytest.approx(0.0)
    assert result.delta == pytest.approx(0.0)
    assert result.selected_channel == "NONE"


def test_contrast_selects_larger_independent_eye_excursion():
    ref = (0.0, 0.0, 1.0)
    left = (math.sin(0.2), 0.0, math.cos(0.2))
    right = (0.0, math.sin(0.1), math.cos(0.1))
    result = binocular_excursion(left, right, ref, ref)
    assert result.g_left == pytest.approx(0.2**2)
    assert result.g_right == pytest.approx(0.1**2)
    assert result.delta > 0
    assert result.selected_channel == "Q_L"


def test_eye_exchange_reverses_delta_and_channel():
    ref = (0.0, 0.0, 1.0)
    left = (math.sin(0.2), 0.0, math.cos(0.2))
    right = (0.0, math.sin(0.1), math.cos(0.1))
    lr = binocular_excursion(left, right, ref, ref)
    rl = binocular_excursion(right, left, ref, ref)
    assert rl.g_left == pytest.approx(lr.g_right)
    assert rl.g_right == pytest.approx(lr.g_left)
    assert rl.delta == pytest.approx(-lr.delta)
    assert rl.selected_channel == "Q_R"


def test_spherical_distance_is_invariant_under_common_rotation():
    a = (0.2, 0.3, 0.9)
    b = (-0.1, 0.4, 0.8)
    rotate = lambda v: (-v[1], v[0], v[2])
    assert spherical_distance(a, b) == pytest.approx(
        spherical_distance(rotate(a), rotate(b))
    )


def test_squared_geodesic_excursion_has_small_angle_limit():
    eps = 1e-5
    ray = (math.sin(eps), 0.0, math.cos(eps))
    g = eye_excursion(ray, (0.0, 0.0, 1.0))
    assert g == pytest.approx(eps**2, rel=1e-8)


def test_tie_tolerance_prevents_arbitrary_channel_selection():
    ref = (0.0, 0.0, 1.0)
    ray = (math.sin(0.1), 0.0, math.cos(0.1))
    result = binocular_excursion(ray, ref, ref, ref, tie_tolerance=0.02)
    assert result.selected_channel == "NONE"


def test_invalid_rays_are_rejected():
    with pytest.raises(ValueError):
        spherical_distance((0.0, 0.0, 0.0), (0.0, 0.0, 1.0))

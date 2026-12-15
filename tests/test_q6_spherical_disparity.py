import math
import pytest

from src.q6_spherical_disparity import spherical_log_disparity
from src.q6_d6_binocular import ray_from_angles


def test_identical_rays_have_zero_exact_disparity():
    ray = ray_from_angles(0.21, -0.13)
    h, v, dh, dv = spherical_log_disparity(ray, ray)
    assert (h, v) == pytest.approx((0.21, -0.13))
    assert dh == pytest.approx(0.0, abs=1e-12)
    assert dv == pytest.approx(0.0, abs=1e-12)


def test_eye_exchange_reverses_disparity_and_preserves_midpoint():
    left = ray_from_angles(-0.18, 0.07)
    right = ray_from_angles(0.24, -0.11)
    a = spherical_log_disparity(left, right)
    b = spherical_log_disparity(right, left)
    assert a[:2] == pytest.approx(b[:2], abs=1e-12)
    assert a[2:] == pytest.approx(tuple(-x for x in b[2:]), abs=1e-12)


def test_small_angle_limit_matches_first_order_angular_disparity():
    hl, vl, hr, vr = 0.12, -0.08, 0.1201, -0.0798
    a = spherical_log_disparity(ray_from_angles(hl, vl),
                                ray_from_angles(hr, vr))
    assert a[2] == pytest.approx(math.cos(-0.0799)*(hr-hl), abs=2e-10)
    assert a[3] == pytest.approx(vr-vl, abs=2e-7)


def test_antipodal_rays_are_rejected():
    with pytest.raises(ValueError, match="antipodal"):
        spherical_log_disparity((0, 0, 1), (0, 0, -1))

import pytest
from scripts.audits.binocular_fixation_disparity_singularity import (
    audit, disparity, local_prediction, vieth_muller_upper_z,
)

def test_vertical_line_through_fixation_has_exact_zero_disparity():
    a, f = 0.06, 4.0
    for y in (-2.0, -0.3, 0.3, 2.0):
        assert disparity(0.0, y, f, a, f) == pytest.approx((0.0, 0.0), abs=1e-14)

def test_vieth_muller_circle_has_zero_disparity():
    a, f = 0.06, 4.0
    for x in (-0.5*a, -0.2*a, 0.2*a, 0.5*a):
        z = vieth_muller_upper_z(x, a, f)
        assert disparity(x, 0.0, z, a, f) == pytest.approx((0.0, 0.0), abs=2e-14)

def test_vertical_disparity_has_mixed_xy_quadratic_leading_term():
    a, f, eps = 0.06, 4.0, 1e-4
    exact = disparity(eps, eps, f, a, f)[1]
    predicted = local_prediction(eps, eps, 0.0, a, f)[1]
    assert exact / predicted == pytest.approx(1.0, rel=2e-5)

def test_horizontal_disparity_includes_z_squared_quadratic_term():
    a, f, eps = 0.06, 4.0, 1e-4
    exact = disparity(0.0, 0.0, f+eps, a, f)[0]
    predicted = local_prediction(0.0, 0.0, eps, a, f)[0]
    assert exact / predicted == pytest.approx(1.0, rel=1e-4)

def test_horizontal_disparity_linear_z_coefficient():
    a, f, eps = 0.06, 4.0, 1e-5
    numerical = (disparity(0, 0, f+eps, a, f)[0] -
                 disparity(0, 0, f-eps, a, f)[0])/(2*eps)
    assert numerical == pytest.approx(-2*a/(a*a+f*f), rel=1e-8)

def test_fixation_audit_records_rank_one_singularity():
    result = audit()
    assert result["fixation_jacobian_fd"]["rank"] == 1
    assert result["vertical_zero_line_max_abs_disparity"] < 1e-13
    assert result["vieth_muller_max_abs_disparity"] < 1e-12

def test_circle_rejects_points_outside_its_domain():
    with pytest.raises(ValueError):
        vieth_muller_upper_z(100.0, 0.06, 4.0)

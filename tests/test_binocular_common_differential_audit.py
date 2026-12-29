import pytest
from scripts.audits.binocular_common_differential_audit import (
    angular_coordinates, audit, binocular_split, analytic_fixation_jacobians,
)


def test_disparity_jacobian_has_rank_one_at_fixation():
    jd, _ = analytic_fixation_jacobians(0.06, 4.0)
    assert jd[0][2] == pytest.approx(-2*0.06/(0.06**2+4.0**2))
    assert jd[1] == (0.0, 0.0, 0.0)


def test_full_common_differential_jacobian_has_rank_three_structure():
    _, jf = analytic_fixation_jacobians(0.06, 4.0)
    assert jf[0][2] != 0.0
    assert jf[2][0] != 0.0
    assert jf[3][1] != 0.0
    assert all(row[1] == 0.0 for row in (jf[0], jf[2]))
    assert jf[3][0] == 0.0 and jf[3][2] == 0.0


def test_common_differential_split_reconstructs_four_angles():
    a, f = 0.06, 4.0
    for x, y, z in ((0.0, 0.0, f), (0.03, -0.02, 4.4), (-0.04, 0.1, 3.5)):
        dh, dv, gh, gv = binocular_split(x, y, z, a, f)
        theta = __import__("math").atan(a/f)
        assert gh + 0.5*(dh+2*theta) == pytest.approx(angular_coordinates(x,y,z,a)[0])
        assert gh - 0.5*(dh+2*theta) == pytest.approx(angular_coordinates(x,y,z,a)[2])
        assert gv + 0.5*dv == pytest.approx(angular_coordinates(x,y,z,a)[1])
        assert gv - 0.5*dv == pytest.approx(angular_coordinates(x,y,z,a)[3])


def test_audit_reports_full_rank_but_finite_conditioning():
    result = audit()
    assert result["ranks"] == {"disparity_only": 1, "full_split": 3}
    assert result["full_split_condition_number"] > 1.0
    assert result["angular_coordinate_reconstruction_max_error"] < 1e-14


def test_invalid_geometry_is_rejected():
    with pytest.raises(ValueError):
        angular_coordinates(0, 0, 0, 0.06)

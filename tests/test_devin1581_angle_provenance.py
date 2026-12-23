from scripts.audits.devin1581_angle_provenance import (
    audit,
    cubic_at_1_plus_sqrt2,
    snub_twist_angle,
)


def test_snub_twist_angle_formula_and_value():
    theta, theta_deg = snub_twist_angle()
    assert abs(theta - 0.2874131487577776) < 1e-12
    assert abs(theta_deg - 16.46756040038636) < 1e-10


def test_22_5_is_not_the_standard_snub_twist():
    result = audit()
    relation = result["relation_test"]
    assert abs(relation["difference_degrees"] - 6.03243959961364) < 1e-10
    assert relation["theta_snub_equals_pi8_iff"] == "t = 1+sqrt(2)"
    assert relation["cubic_at_1_plus_sqrt2_in_Q_sqrt2"]["is_zero"] is False
    assert "not pi/8" in relation["conclusion"]


def test_cubic_at_1_plus_sqrt2_is_nonzero_exactly():
    assert cubic_at_1_plus_sqrt2() == (2, 2)

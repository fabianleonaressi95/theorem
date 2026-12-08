from audits.psu_ellis_slow_rotation import audit, omega_ellis, omega_prime_ellis


def test_frame_dragging_flux_is_conserved():
    result = audit()
    assert result["status"] == "PASS"
    assert result["conserved_flux_relative_spread"] < 1e-12


def test_regular_throat_and_odd_relative_profile():
    assert omega_ellis(0.0) == 0.0
    for x in (0.2, 1.0, 3.0):
        assert abs(omega_ellis(-x) + omega_ellis(x)) < 1e-14


def test_asymptotic_frame_difference():
    result = audit()
    assert result["asymptotic_jump_relative_error"] < 1e-7
    assert result["asymptotic_jump"] > 0.0


def test_derivative_matches_first_integral():
    for x in (-2.0, 0.0, 1.7):
        assert abs((x*x + 1.3**2)**2 * omega_prime_ellis(x) - 0.8) < 1e-14


def test_second_order_and_q6_remain_open():
    missing = " ".join(audit()["not_established"])
    assert "second-order" in missing
    assert "Q6 mixed-sector" in missing

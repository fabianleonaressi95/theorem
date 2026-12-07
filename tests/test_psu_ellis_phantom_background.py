from audits.psu_ellis_phantom_background import audit, background_source


def test_ellis_phantom_throat_and_scalar_first_integral():
    result = audit()
    assert result["status"] == "PASS"
    assert result["scalar_first_integral_relative_spread"] < 1e-12
    assert abs(result["throat_radius"] - 1.3) < 1e-14


def test_background_has_expected_exotic_stress_signs():
    throat = background_source(0.0, r0=1.3, G=0.7)
    assert throat["rho"] < 0
    assert throat["p_l"] < 0
    assert throat["p_ang"] > 0


def test_first_order_mixed_stress_is_linear_in_shift():
    a = background_source(0.4, omega=0.2)["T_tphi_1"]
    b = background_source(0.4, omega=0.4)["T_tphi_1"]
    assert abs(b - 2.0 * a) < 1e-14


def test_audit_marks_rotating_solution_and_q6_as_open():
    result = audit()
    missing = " ".join(result["not_established"])
    assert "rotating solution" in missing
    assert "Q6 49-sector" in missing

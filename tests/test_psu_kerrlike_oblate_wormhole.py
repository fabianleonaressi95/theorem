from audits.psu_kerrlike_oblate_wormhole import (
    audit,
    integrand,
    omega,
    omega_prime_exact,
)


def test_two_ended_twist_is_twice_the_throat_value():
    result = audit()
    assert result["status"] == "PASS"
    assert result["two_sided_offset_relative_error"] < 2e-6


def test_signed_profile_has_finite_throat_derivative():
    result = audit()
    assert result["omega_prime_throat_fd_relative_error"] < 2e-5
    assert result["omega_prime_throat_exact"] < 0.0


def test_spherical_limit_matches_ellis_first_integral():
    result = audit()
    assert result["ellis_a_zero_derivative_max_abs_error"] < 1e-14


def test_asymptotic_normalization():
    result = audit()
    assert abs(result["asymptotic_plus_scaled"] - 1.0) < 2e-3


def test_oblateness_regular_range_is_enforced():
    try:
        omega(0.0, 1.0, 1.0, 0.1)
    except ValueError:
        pass
    else:
        raise AssertionError("a=r0 must be excluded from regular family")


def test_throat_derivative_formula():
    r0, a, J, ell = 1.7, 0.6, 0.23, 0.0
    expected = -6.0 * J * integrand(ell, r0, a)
    assert abs(omega_prime_exact(ell, r0, a, J) - expected) < 1e-15

import math

from scripts.audits.ellis_antitwin_icosahedral_throat import audit, geometry, standard_icosahedron, antipodal_permutation


def test_ellis_throat_and_two_asymptotic_sheets():
    b = 2.5
    throat = geometry(0.0, b)
    assert math.isclose(throat["r"], b)
    assert math.isclose(throat["r_prime"], 0.0)
    assert math.isclose(throat["r_second"], 1.0 / b)
    assert math.isclose(geometry(1000.0, b)["r"] / 1000.0, 1.0, rel_tol=1e-5)


def test_phantom_scalar_and_einstein_equation_residuals():
    result = audit()
    residuals = result["numerical_checks"]["max_abs_residuals"]
    assert max(residuals.values()) < 1e-12
    assert "NEC is violated" in result["stress_energy_orthonormal"]["energy_condition_warning"]


def test_icosahedral_antitwin_is_an_involution():
    points = standard_icosahedron()
    p = antipodal_permutation(points)
    assert len(points) == 12
    assert all(p[p[i]] == i for i in range(12))
    result = audit()
    assert result["angular_icosahedron"]["edges"] == 30
    assert result["anti_twin"]["metric_invariant"] is True
    assert result["anti_twin"]["phantom_scalar_odd"] is True

from scripts.audit_psu_tetrad_variational_junction import (
    audit, gauge_interface_residual, jump, surface_stress_from_variation,
    tetrad_interface_residual,
)


def test_tetrad_junction_is_distributional_first_variation_balance():
    assert audit()["tetrad_variational_junction_residual"] < 1e-14


def test_surface_stress_is_equivalent_to_interface_euler_derivative():
    assert audit()["equivalent_surface_stress_junction_residual"] < 1e-14


def test_absent_interface_action_requires_continuous_coframe_flux():
    plus, minus = (1.0, 2.0), (1.0, 2.0)
    assert tetrad_interface_residual(plus, minus, (0.0, 0.0)) == (0.0, 0.0)
    assert jump(plus, minus) == (0.0, 0.0)


def test_gauge_current_jump_is_not_the_tetrad_momentum_jump():
    assert gauge_interface_residual((2.0,), (1.0,), (1.0,)) == (0.0,)
    assert tetrad_interface_residual((2.0,), (1.0,), (0.0,)) == (1.0,)


def test_surface_density_must_be_positive():
    import pytest
    with pytest.raises(ValueError):
        surface_stress_from_variation((1.0,), 0.0)

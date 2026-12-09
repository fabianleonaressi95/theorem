import numpy as np
import pytest

from audits.aquarius_q6_physical_routes import (
    physical_route_flux_linkages,
    solve_q6_physical_route_network,
)

SQUARE = np.array([
    [0.0, 0.0, 0.0],
    [0.1, 0.0, 0.0],
    [0.1, 0.1, 0.0],
    [0.0, 0.1, 0.0],
])
FIELD = np.array([0.0j, 0.0j, 0.01 + 0.0j])


def test_closed_polygon_flux_uses_oriented_vector_area():
    flux = physical_route_flux_linkages([SQUARE], FIELD)
    np.testing.assert_allclose(flux, [1.0e-4], rtol=0, atol=1e-14)
    reverse = physical_route_flux_linkages([SQUARE[::-1]], FIELD)
    np.testing.assert_allclose(reverse, -flux, rtol=0, atol=1e-14)


def test_physical_return_segment_is_included_in_resistance_and_inductance():
    result = solve_q6_physical_route_network(
        [SQUARE], FIELD, 50.0, wire_radius=0.001,
        resistivity=1.7e-8, quadrature_order=5,
    )
    assert result["segment_geometry_m"].shape == (4, 2, 3)
    assert result["segments_per_route"].tolist() == [4]
    expected_r = 1.7e-8 * 0.4 / (np.pi * 0.001**2)
    np.testing.assert_allclose(result["coil_resistance_ohm"], [expected_r])
    assert result["coil_inductance_h"].shape == (1, 1)
    assert result["coil_currents_a"].shape == (1,)
    assert result["power_balance_abs_error_w"] < 1e-10


def test_two_separated_routes_produce_reciprocal_mutual_inductance():
    upper = SQUARE + np.array([0.0, 0.0, 0.02])
    result = solve_q6_physical_route_network(
        [SQUARE, upper], FIELD, 50.0, wire_radius=0.001,
        resistivity=1.7e-8, quadrature_order=5,
    )
    L = result["coil_inductance_h"]
    assert L.shape == (2, 2)
    np.testing.assert_allclose(L, L.T, rtol=0, atol=1e-14)
    assert np.linalg.eigvalsh(L).min() > -1e-12


def test_crossing_or_too_close_conductors_are_rejected():
    crossing = np.array([
        [0.05, -0.02, 0.0], [0.05, 0.12, 0.0],
        [0.05, 0.12, 0.04], [0.05, -0.02, 0.04],
    ])
    with pytest.raises(ValueError, match="clearance violation"):
        solve_q6_physical_route_network(
            [SQUARE, crossing], FIELD, 50.0, wire_radius=0.001,
            resistivity=1.7e-8, quadrature_order=4,
        )


def test_bad_route_geometry_is_rejected():
    with pytest.raises(ValueError, match="consecutive duplicate"):
        solve_q6_physical_route_network(
            [[SQUARE[0], SQUARE[1], SQUARE[1], SQUARE[3]]],
            FIELD, 50.0, wire_radius=0.001, resistivity=1.7e-8,
        )

import numpy as np
import pytest

from audits.aquarius_q6_em_bridge import D1, D0
from audits.aquarius_q6_projected_ac import (
    independent_q6_face_loop_indices,
    solve_projected_q6_ac,
    solve_rotating_field_q6_ac,
)


P = np.array([
    [1, 0, 1, 0, 1, 2],
    [0, 1, 1, 2, 1, 0],
    [1, 1, 0, 1, 2, 1],
], dtype=float)


def _edge_materials():
    n_edges = D0.shape[0]
    return np.ones(n_edges), np.diag(np.full(n_edges, 0.02))


def test_exact_face_loop_basis_spans_129_dimensional_cycle_space():
    indices = independent_q6_face_loop_indices()
    assert len(indices) == 129
    assert len(set(indices)) == 129
    assert np.linalg.matrix_rank(D1[np.asarray(indices), :]) == 129
    assert np.linalg.matrix_rank(D1) == 129


def test_projected_flux_descends_through_all_111_face_relations():
    resistance, inductance = _edge_materials()
    result = solve_projected_q6_ac(
        P, [0.3 + 0.1j, -0.2j, 0.4], 50.0,
        resistance, inductance, scale=0.25, turns=3,
    )
    assert result["q6_face_count"] == 240
    assert result["independent_loop_count"] == 129
    assert result["redundant_face_boundary_count"] == 111
    assert result["all_face_flux_linkages"].shape == (240,)
    assert result["face_flux_3cell_compatibility_rel_residual"] < 1e-12


def test_projected_fluxes_feed_existing_aquarius_ac_solver():
    resistance, inductance = _edge_materials()
    result = solve_projected_q6_ac(
        P, [0.3 + 0.1j, -0.2j, 0.4], 50.0,
        resistance, inductance, scale=0.25, turns=3,
    )
    assert result["loop_currents"].shape == (129,)
    assert result["edge_currents"].shape == (192,)
    assert result["kcl_max_residual"] < 1e-12
    assert result["kvl_max_residual"] < 1e-10
    assert result["reciprocity_max_residual"] < 1e-12
    assert result["joule_average_power"] > 0
    assert result["power_balance_abs_error"] < 1e-10


def test_rotating_three_phase_field_runs_end_to_end():
    resistance, inductance = _edge_materials()
    result = solve_rotating_field_q6_ac(
        P, 0.2, 50.0, resistance, inductance,
        scale=0.25, turns=2, phase=np.pi / 5,
    )
    expected = 1.5 * 0.2 * np.exp(1j * np.pi / 5) * np.array(
        [1.0, -1.0j, 0.0]
    )
    np.testing.assert_allclose(result["magnetic_field_phasor"], expected)
    assert result["independent_loop_count"] == 129
    assert result["kcl_max_residual"] < 1e-12
    assert result["kvl_max_residual"] < 1e-10


def test_explicit_independent_subset_is_supported():
    resistance, inductance = _edge_materials()
    result = solve_projected_q6_ac(
        P, [0.2, 0.1j, 0.0], 25.0,
        resistance, inductance, face_indices=[0, 1, 2],
    )
    assert result["independent_loop_count"] == 3
    assert result["loop_currents"].shape == (3,)


def test_dependent_distinct_face_loops_are_rejected():
    resistance, inductance = _edge_materials()
    basis = independent_q6_face_loop_indices()
    redundant = next(index for index in range(240) if index not in set(basis))
    with pytest.raises(ValueError, match="linearly dependent"):
        solve_projected_q6_ac(
            P, [1.0, 0.0, 0.0], 10.0,
            resistance, inductance,
            face_indices=(*basis, redundant),
        )


def test_per_face_turns_are_rejected_without_winding_current_map():
    resistance, inductance = _edge_materials()
    with pytest.raises(ValueError, match="winding-current map"):
        solve_projected_q6_ac(
            P, [1.0, 0.0, 0.0], 10.0,
            resistance, inductance, turns=np.ones(240, dtype=int),
        )

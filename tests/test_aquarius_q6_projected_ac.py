import numpy as np
import pytest

from audits.aquarius_q6_em_bridge import D1, D0
from audits.aquarius_q6_projected_ac import (
    independent_q6_face_loop_indices,
    solve_projected_q6_ac,
)


P = np.array([
    [1, 0, 1, 0, 1, 2],
    [0, 1, 1, 2, 1, 0],
    [1, 1, 0, 1, 2, 1],
], dtype=float)


def test_exact_face_loop_basis_spans_129_dimensional_cycle_space():
    indices = independent_q6_face_loop_indices()
    assert len(indices) == 129
    assert len(set(indices)) == 129
    assert np.linalg.matrix_rank(D1[np.asarray(indices), :]) == 129
    assert np.linalg.matrix_rank(D1) == 129


def test_projected_fluxes_feed_existing_aquarius_ac_solver():
    n_edges = D0.shape[0]
    resistance = np.full(n_edges, 1.0)
    inductance = np.diag(np.full(n_edges, 0.02))
    b_hat = np.array([0.3 + 0.1j, -0.2j, 0.4])
    result = solve_projected_q6_ac(
        P, b_hat, 50.0, resistance, inductance, scale=0.25, turns=3
    )
    assert result["q6_face_count"] == 240
    assert result["independent_loop_count"] == 129
    assert result["redundant_face_boundary_count"] == 111
    assert result["all_face_flux_linkages"].shape == (240,)
    assert result["loop_currents"].shape == (129,)
    assert result["edge_currents"].shape == (192,)
    assert result["kcl_max_residual"] < 1e-12
    assert result["kvl_max_residual"] < 1e-10
    assert result["reciprocity_max_residual"] < 1e-12
    assert result["joule_average_power"] > 0
    assert result["power_balance_abs_error"] < 1e-10


def test_explicit_independent_subset_is_supported():
    n_edges = D0.shape[0]
    result = solve_projected_q6_ac(
        P, [0.2, 0.1j, 0.0], 25.0,
        np.ones(n_edges), np.eye(n_edges) * 0.01,
        face_indices=[0, 1, 2],
    )
    assert result["independent_loop_count"] == 3
    assert result["loop_currents"].shape == (3,)


def test_dependent_face_loop_selection_is_rejected_by_ac_solver():
    n_edges = D0.shape[0]
    basis = independent_q6_face_loop_indices()
    # Find a face row not in a two-face independent subset: duplicate rows
    # are not present, so use an explicitly repeated index to check validation.
    with pytest.raises(ValueError, match="unique"):
        solve_projected_q6_ac(
            P, [1.0, 0.0, 0.0], 10.0,
            np.ones(n_edges), np.eye(n_edges) * 0.01,
            face_indices=[basis[0], basis[0]],
        )

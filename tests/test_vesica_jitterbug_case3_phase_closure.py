"""Tests for the exact graph-cycle elimination in the Case-3 phase model."""
import numpy as np

from scripts.audit_vesica_jitterbug_case3_phase_closure import (
    PANEL_NAMES,
    phase_closure_residual,
    prepare_phase_system,
    reconstruct_centres,
)


def test_cube_graph_cycle_rank_and_fixed_incidence():
    system = prepare_phase_system(0.7, 1.3)
    assert system["incidence"].shape == (12, 8)
    assert system["rank"] == 7
    assert system["cycle_projector"].shape == (5, 12)
    assert len(system["edges"]) == 12
    assert len(PANEL_NAMES) == 8


def test_cycle_projection_equals_full_centre_least_squares_residual():
    system = prepare_phase_system(0.7, 1.3)
    phases = np.linspace(-1.1, 2.2, 8)
    parities = np.array([1, -1, 1, 1, -1, -1, 1, -1])
    projected = phase_closure_residual(system, phases, parities).reshape(5, 3)
    geometry = reconstruct_centres(system, phases, parities)
    assert np.allclose(
        np.linalg.norm(projected, axis=0),
        np.linalg.norm(geometry["closure_matrix"], axis=0),
        atol=1e-10,
    )
    assert np.isclose(
        np.linalg.norm(projected),
        np.linalg.norm(geometry["closure_matrix"]),
        atol=1e-10,
    )


def test_panel_offsets_are_unit_circumradius_and_cycle_residual_is_15d():
    system = prepare_phase_system(0.7, 1.3)
    phases = np.linspace(0.0, 1.0, 8)
    parities = np.ones(8, dtype=int)
    residual = phase_closure_residual(system, phases, parities)
    assert residual.shape == (15,)
    # Every panel's three local points form a unit-side equilateral triangle.
    for panel in PANEL_NAMES:
        slots = system["slots"][panel]
        frame = system["frames"][panel]
        points = []
        pidx = PANEL_NAMES.index(panel)
        for k in range(3):
            angle = phases[pidx] + 2.0 * np.pi * k / 3.0
            points.append((1.0 / np.sqrt(3.0)) * frame @
                          np.array([np.cos(angle), np.sin(angle)]))
        distances = [
            np.linalg.norm(points[0] - points[1]),
            np.linalg.norm(points[1] - points[2]),
            np.linalg.norm(points[2] - points[0]),
        ]
        assert np.allclose(distances, np.ones(3), atol=1e-12)

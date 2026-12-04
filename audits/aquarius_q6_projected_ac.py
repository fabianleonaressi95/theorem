"""Couple a three-phase rotating field, projected Q6 faces and Aquarius AC.

The 240 square faces span a 129-dimensional graph cycle space. Exact
rational elimination chooses an independent loop basis. A cubical 3-cell
boundary operator supplies the 111 independent face relations; the projected
uniform-field flux must annihilate these relations (discrete div B = 0), so
the flux assignment descends consistently to graph cycles.

All geometric and material parameters remain explicit. This is not a
reconstruction of a physical coil layout.
"""
from __future__ import annotations

from fractions import Fraction

import numpy as np

from audits.aquarius_q6_em_bridge import D1, F, V
from audits.aquarius_q6_ac_impedance import solve_q6_phasor_loops
from audits.aquarius_rotating_field_flux import rotating_three_phase_field_phasor
from audits.q6_boundary_operators import q6_three_cell_boundary_operator
from audits.q6_projected_face_flux import (
    project_q6_square_faces,
    q6_face_flux_linkages,
    q6_face_vertices,
)


def _exact_independent_rows(matrix):
    """Return lexicographically greedy independent row indices over Q."""
    a = np.asarray(matrix)
    if a.ndim != 2 or not np.all(np.isfinite(a)):
        raise ValueError("matrix must be a finite two-dimensional array")
    echelon = {}
    selected = []
    for row_index, row in enumerate(a):
        work = [Fraction(int(value)) for value in row]
        for pivot in sorted(echelon):
            coefficient = work[pivot]
            if coefficient:
                basis_row = echelon[pivot]
                work = [
                    value - coefficient * basis_value
                    for value, basis_value in zip(work, basis_row)
                ]
        pivot = next((j for j, value in enumerate(work) if value), None)
        if pivot is None:
            continue
        pivot_value = work[pivot]
        work = [value / pivot_value for value in work]
        echelon[pivot] = work
        selected.append(row_index)
    return tuple(selected)


def independent_q6_face_loop_indices():
    """Select an exact basis of 129 square-face boundaries over Q."""
    indices = _exact_independent_rows(D1)
    if len(indices) != 129:
        raise RuntimeError(
            f"expected Q6 face-boundary rank 129, obtained {len(indices)}"
        )
    return indices


def _check_face_order_alignment(projected):
    """Guard shared face order/orientation before combining flux with D1."""
    if len(projected["faces"]) != len(F):
        raise ValueError("projected face count does not match Aquarius Q6 complex")
    vertex_index = {tuple(vertex): n for n, vertex in enumerate(V)}
    for face_index, face in enumerate(projected["faces"]):
        expected = tuple(
            vertex_index[tuple(v.astype(int))]
            for v in q6_face_vertices(face)
        )
        if expected != tuple(F[face_index]):
            raise ValueError(
                "projected face ordering/orientation differs from Aquarius D1"
            )


def _validate_uniform_turns(turns):
    value = np.asarray(turns)
    if value.ndim != 0:
        raise ValueError(
            "AC loop-basis coupling requires one uniform turns value; "
            "per-face turns require an explicit winding-current map"
        )
    if isinstance(turns, (bool, np.bool_)) or int(value) != value or int(value) < 1:
        raise ValueError("turns must be a positive integer")
    return int(value)


def solve_projected_q6_ac(
    projection,
    magnetic_field_phasor,
    omega,
    resistance_edges,
    inductance_edges,
    *,
    scale=1.0,
    origin=None,
    turns=1,
    face_indices=None,
):
    """Project all 240 faces and solve selected independent Aquarius AC loops.

    By default, use a deterministic exact 129-face loop basis. A smaller
    independent subset is also allowed. Face-wise winding counts are not
    accepted: the current Aquarius incidence basis represents unit-oriented
    graph cycles, not a physical winding-current map.
    """
    uniform_turns = _validate_uniform_turns(turns)
    projected = project_q6_square_faces(
        projection, scale=scale, origin=origin
    )
    _check_face_order_alignment(projected)
    all_flux = q6_face_flux_linkages(
        projected, magnetic_field_phasor, turns=uniform_turns
    )

    # The 160 oriented 3-cube boundaries span ker(∂2), of rank 111.
    # A divergence-free uniform field must give zero flux on each closed
    # cubical surface, making face flux a well-defined functional on cycles.
    d3 = q6_three_cell_boundary_operator()["D3"]
    compatibility = d3.T @ all_flux
    compatibility_abs = float(np.max(np.abs(compatibility)))
    flux_scale = max(float(np.max(np.abs(all_flux))), np.finfo(float).tiny)
    compatibility_rel = compatibility_abs / flux_scale
    if compatibility_rel > 1e-10:
        raise ValueError(
            "projected face flux is incompatible with cubical 3-cell "
            f"relations (relative residual {compatibility_rel:.3e})"
        )

    selected = (
        independent_q6_face_loop_indices()
        if face_indices is None
        else tuple(int(index) for index in face_indices)
    )
    if not selected:
        raise ValueError("at least one independent face loop is required")
    if len(set(selected)) != len(selected):
        raise ValueError("face_indices must be unique")
    if any(index < 0 or index >= len(all_flux) for index in selected):
        raise ValueError("face index outside Q6")

    result = solve_q6_phasor_loops(
        face_indices=selected,
        resistance_edges=resistance_edges,
        inductance_edges=inductance_edges,
        omega=omega,
        flux_faces=all_flux[np.asarray(selected, dtype=int)],
    )
    result.update({
        "all_face_flux_linkages": all_flux,
        "selected_face_indices": selected,
        "independent_loop_count": len(selected),
        "q6_face_count": len(all_flux),
        "redundant_face_boundary_count": len(all_flux) - 129,
        "face_flux_3cell_compatibility_abs_residual": compatibility_abs,
        "face_flux_3cell_compatibility_rel_residual": compatibility_rel,
        "projected_area_vectors": projected["area_vectors"],
        "scope": (
            "parameterized uniform-field projection and algebraic Q6 loop "
            "basis; no physical coil assignment or measured apparatus model"
        ),
    })
    return result


def solve_rotating_field_q6_ac(
    projection,
    phase_peak_tesla,
    omega,
    resistance_edges,
    inductance_edges,
    *,
    scale=1.0,
    origin=None,
    turns=1,
    phase=0.0,
    face_indices=None,
):
    """Synthesize the balanced three-phase rotating field and solve Q6 AC."""
    b_hat = rotating_three_phase_field_phasor(
        phase_peak_tesla, phase=phase
    )
    result = solve_projected_q6_ac(
        projection,
        b_hat,
        omega,
        resistance_edges,
        inductance_edges,
        scale=scale,
        origin=origin,
        turns=turns,
        face_indices=face_indices,
    )
    result["magnetic_field_phasor"] = b_hat
    result["phase_peak_tesla"] = float(phase_peak_tesla)
    result["field_phase"] = float(phase)
    return result

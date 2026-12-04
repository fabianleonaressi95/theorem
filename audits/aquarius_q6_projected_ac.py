"""Connect projected Q6 face fluxes to the existing Aquarius AC loop solver.

The cubical 2-skeleton has 240 square faces but only 129 independent
face-boundary cycles. This module selects an exact, deterministic basis of
129 rows from the existing Aquarius face-edge incidence matrix and supplies
the corresponding projected Faraday fluxes to the established RL phasor
solver. The selected faces are an algebraic loop basis, not an assertion
that 129 physical coils exist in a device.
"""
from __future__ import annotations

from fractions import Fraction

import numpy as np

from audits.aquarius_q6_em_bridge import D1, F, V
from audits.aquarius_q6_ac_impedance import solve_q6_phasor_loops
from audits.q6_projected_face_flux import (
    project_q6_square_faces,
    q6_face_flux_linkages,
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
    """Select an exact basis of the Q6 graph cycle space from square faces.

    Aquarius stores D1 as (240 faces, 192 edges); each row is an oriented
    square boundary. The returned indices are in the same canonical face
    order as q6_square_faces() and q6_complex().
    """
    indices = _exact_independent_rows(D1)
    if len(indices) != 129:
        raise RuntimeError(
            f"expected Q6 face-boundary rank 129, obtained {len(indices)}"
        )
    return indices


def _check_face_order_alignment(projected):
    """Guard the shared face index convention before combining flux and D1."""
    if len(projected["faces"]) != len(F):
        raise ValueError("projected face count does not match Aquarius Q6 complex")
    vertex_index = {tuple(vertex): n for n, vertex in enumerate(V)}
    for face_index, face in enumerate(projected["faces"]):
        expected = tuple(vertex_index[tuple(v.astype(int))]
                         for v in __import__(
                             "audits.q6_projected_face_flux",
                             fromlist=["q6_face_vertices"],
                         ).q6_face_vertices(face))
        if expected != tuple(F[face_index]):
            raise ValueError(
                "projected face ordering/orientation differs from Aquarius D1"
            )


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
    """Project all 240 faces, then solve the selected independent AC loops.

    By default, the deterministic exact 129-face basis is used. A caller may
    supply a smaller independent subset; the underlying Aquarius solver
    rejects linearly dependent selections. The supplied B phasor is spatially
    uniform and the physical projection, scale and turns remain explicit.
    """
    projected = project_q6_square_faces(
        projection, scale=scale, origin=origin
    )
    _check_face_order_alignment(projected)
    all_flux = q6_face_flux_linkages(
        projected, magnetic_field_phasor, turns=turns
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
        "projected_area_vectors": projected["area_vectors"],
        "scope": (
            "parameterized uniform-field projection and algebraic Q6 loop "
            "basis; no physical coil assignment or measured apparatus model"
        ),
    })
    return result

"""Exact SymPy certificate for a degenerate Case-3 phase closure at 2*pi/3.

This is an existence witness for a collapsed static closure, not a proof that
all closures at this parameter are collapsed.  All computations use exact
rational/radical arithmetic and exact multiples of pi.
"""
from __future__ import annotations

import json
from pathlib import Path
import sys
import sympy as sp

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audit_vesica_jitterbug_case3_panel_lift import (
    PANEL_LABELS, panel_incidence,
)

SQRT2, SQRT3, SQRT6 = sp.sqrt(2), sp.sqrt(3), sp.sqrt(6)
PANEL_NAMES = tuple(PANEL_LABELS.values())
NORMAL_LABEL = {
    "K123": "A", "K124": "C", "K135": "C", "K145": "A",
    "K236": "B", "K246": "D", "K356": "D", "K456": "B",
}

# Exact spherical normals at theta_C=theta_D=2*pi/3.  The closing
# azimuth on each four-bar branch is pi/3.
NORMALS = {
    "A": sp.Matrix([0, 0, 1]),
    "B": sp.Matrix([2 * SQRT2 / 3, 0, sp.Rational(1, 3)]),
    "C": sp.Matrix([-SQRT2 / 3, SQRT6 / 3, sp.Rational(1, 3)]),
    "D": sp.Matrix([SQRT2 / 3, SQRT6 / 3, -sp.Rational(1, 3)]),
}
FRAMES = {
    "A": (
        sp.Matrix([1, 0, 0]), sp.Matrix([0, 1, 0]),
    ),
    "B": (
        sp.Matrix([0, 1, 0]),
        sp.Matrix([-sp.Rational(1, 3), 0, 2 * SQRT2 / 3]),
    ),
    "C": (
        sp.Matrix([sp.Rational(1, 6), -SQRT3 / 6, 2 * SQRT2 / 3]),
        sp.Matrix([SQRT3 / 2, sp.Rational(1, 2), 0]),
    ),
    "D": (
        sp.Matrix([sp.Rational(1, 6), SQRT3 / 6, 2 * SQRT2 / 3]),
        sp.Matrix([SQRT3 / 2, -sp.Rational(1, 2), 0]),
    ),
}
PHASES = (
    -2 * sp.pi / 3, -sp.pi / 3, sp.Integer(0), -sp.pi / 3,
    -5 * sp.pi / 6, 2 * sp.pi / 3, sp.pi, -sp.pi / 2,
)
PARITIES = (-1,) * 8
RADIUS = 1 / SQRT3


def _is_zero_vector(vector) -> bool:
    return all(sp.simplify(value) == 0 for value in vector)


def exact_case3_phase_certificate() -> dict:
    """Construct exact centres/joints and prove closure, unit edges, collisions."""
    edges, incident = panel_incidence()
    edges = list(edges)
    panel_index = {panel: i for i, panel in enumerate(PANEL_LABELS)}
    edge_panels = [
        (PANEL_LABELS[left], PANEL_LABELS[right]) for left, right in edges
    ]
    slots = {
        PANEL_LABELS[panel]: {
            edge: slot for slot, edge in enumerate(sorted(incident[panel]))
        }
        for panel in PANEL_LABELS
    }

    incidence = sp.zeros(12, 8)
    offsets = {}
    for panel in PANEL_NAMES:
        u, v = FRAMES[NORMAL_LABEL[panel]]
        pidx = PANEL_NAMES.index(panel)
        for edge, slot in slots[panel].items():
            angle = PHASES[pidx] + PARITIES[pidx] * 2 * sp.pi * slot / 3
            offsets[(panel, edge)] = sp.simplify(
                RADIUS * (sp.cos(angle) * u + sp.sin(angle) * v)
            )

    rhs = sp.zeros(12, 3)
    for row, (left, right) in enumerate(edge_panels):
        incidence[row, PANEL_NAMES.index(left)] = 1
        incidence[row, PANEL_NAMES.index(right)] = -1
        edge = edges[row]
        rhs[row, :] = (
            offsets[(right, edge)] - offsets[(left, edge)]
        ).T

    # Solve B C = D exactly coordinate by coordinate.  The only free
    # parameter is common translation, removed by the zero-centroid gauge.
    centre_columns = []
    for axis in range(3):
        solution_set = sp.linsolve((incidence, rhs[:, axis]))
        if not solution_set:
            raise AssertionError("exact centre-closure equations are inconsistent")
        solution = next(iter(solution_set))
        free_symbols = set().union(*(entry.free_symbols for entry in solution))
        translation_zero = {symbol: 0 for symbol in free_symbols}
        centre_columns.append(sp.Matrix([
            sp.simplify(entry.subs(translation_zero)) for entry in solution
        ]))
    centres = sp.Matrix.hstack(*centre_columns)
    centres = sp.simplify(
        centres - sp.ones(8, 1) * (sp.ones(1, 8) * centres / 8)
    )
    closure_residual = sp.simplify(incidence * centres - rhs)
    if closure_residual != sp.zeros(12, 3):
        raise AssertionError("exact vector joint closure failed")

    joints = {}
    for row, (left, right) in enumerate(edge_panels):
        edge = edges[row]
        left_point = sp.simplify(
            centres[PANEL_NAMES.index(left), :].T + offsets[(left, edge)]
        )
        right_point = sp.simplify(
            centres[PANEL_NAMES.index(right), :].T + offsets[(right, edge)]
        )
        if not _is_zero_vector(left_point - right_point):
            raise AssertionError(f"joint endpoints do not coincide for {left}--{right}")
        joints[(left, right)] = left_point

    panel_edge_squared_lengths = {}
    for panel in PANEL_NAMES:
        pidx = PANEL_NAMES.index(panel)
        local_points = [
            sp.simplify(
                centres[pidx, :].T + offsets[(panel, edge)]
            )
            for edge in sorted(slots[panel])
        ]
        lengths = []
        for i in range(3):
            for j in range(i + 1, 3):
                delta = local_points[i] - local_points[j]
                lengths.append(sp.simplify(delta.dot(delta)))
        if lengths != [sp.Integer(1)] * 3:
            raise AssertionError(f"unit equilateral panel check failed for {panel}")
        panel_edge_squared_lengths[panel] = [str(value) for value in lengths]

    collision_pairs = []
    for i, edge_a in enumerate(edge_panels):
        for edge_b in edge_panels[i + 1:]:
            if _is_zero_vector(joints[edge_a] - joints[edge_b]):
                collision_pairs.append([
                    f"{edge_a[0]}--{edge_a[1]}",
                    f"{edge_b[0]}--{edge_b[1]}",
                ])

    if len(collision_pairs) != 3:
        raise AssertionError(
            f"expected three exact duplicate-joint pairs, got {len(collision_pairs)}"
        )

    return {
        "status": "EXACT_DEGENERATE_STATIC_CLOSURE_CERTIFIED",
        "parameters": {
            "theta_C": "2*pi/3",
            "theta_D": "2*pi/3",
            "closing_azimuth_C_branch": "pi/3",
            "closing_azimuth_D_branch": "pi/3",
        },
        "panel_order": list(PANEL_NAMES),
        "phases": [str(value) for value in PHASES],
        "cyclic_order_parities": list(PARITIES),
        "panel_normals": {
            panel: [str(value) for value in NORMALS[NORMAL_LABEL[panel]]]
            for panel in PANEL_NAMES
        },
        "incidence_rank": int(incidence.rank()),
        "cycle_rank": 5,
        "exact_vector_closure": True,
        "exact_panel_unit_edge_checks": panel_edge_squared_lengths,
        "zero_centroid_gauge": [
            str(sp.simplify(sum(centres[:, axis]))) for axis in range(3)
        ],
        "panel_centres": {
            panel: [str(sp.simplify(value)) for value in centres[i, :]]
            for i, panel in enumerate(PANEL_NAMES)
        },
        "physical_joint_coordinates": {
            f"{left}--{right}": [str(sp.simplify(value)) for value in point]
            for (left, right), point in joints.items()
        },
        "exact_coincident_physical_joint_pairs": collision_pairs,
        "distinct_physical_joint_locations": 9,
        "epistemic_status": (
            "EXACT EXISTENCE WITNESS FOR A DEGENERATE STATIC CLOSURE ONLY; "
            "DOES NOT PROVE THAT EVERY CLOSURE IS DEGENERATE OR THAT NO "
            "NONDEGENERATE LIFT EXISTS"
        ),
    }


def main():
    print(json.dumps(exact_case3_phase_certificate(), indent=2))


if __name__ == "__main__":
    main()

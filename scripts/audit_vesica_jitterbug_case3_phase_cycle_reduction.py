"""Reduce Case-3 panel lift to linear phase-cycle closure.

Each panel is an equilateral triangle in its prescribed plane. Its three
vertices are represented by a centroid plus a one-angle, one-chirality
triangle frame. Shared physical joints determine centroid differences on
the cube graph. Those differences integrate to eight centroids iff their
five independent cycle sums vanish.

With phase coordinates (cos(phi_p), sin(phi_p)) for the eight panels, the
15 scalar cycle equations are linear:
    M(s_C,s_D,chirality) @ phase_vector = 0,
where M is 15x16. The eight unit-circle constraints are
    cos(phi_p)^2 + sin(phi_p)^2 = 1.

This is an equivalent formulation of the static panel metric problem:
the local triangles already have unit side lengths, and cycle closure is
exactly the consistency condition for gluing their shared vertices.
"""
from __future__ import annotations

import argparse
import itertools
import json
from pathlib import Path
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audit_vesica_jitterbug_case3_panel_lift import (
    NORMAL_NODE,
    PANEL_LABELS,
    panel_incidence,
)
from scripts.audit_vesica_jitterbug_case3_rational_spherical import (
    rational_configuration,
)


PANEL_LIST = list(PANEL_LABELS)
PANEL_INDEX = {panel: i for i, panel in enumerate(PANEL_LIST)}
NODE_NAMES = ("A", "B", "C", "D", "E", "F")
REFERENCE_NODE = {"A": "B", "B": "A", "C": "A", "D": "B", "E": "A", "F": "B"}
DUPLICATE_NORMAL_PAIRS = ((0, 3), (4, 7), (1, 2), (5, 6))
SQRT2 = float(np.sqrt(2.0))
SQRT3 = float(np.sqrt(3.0))
SQRT_8_OVER_9 = 2.0 * SQRT2 / 3.0


def _graph_data():
    edges, incident = panel_incidence()
    return edges, incident


def fundamental_cycle_matrix():
    """Return a 5x12 signed cycle basis for the panel cube graph."""
    edges, _incident = _graph_data()
    adjacency = {panel: [] for panel in PANEL_LIST}
    for edge in edges:
        p, q = edge
        adjacency[p].append((q, edge))
        adjacency[q].append((p, edge))

    root = PANEL_LIST[0]
    parent = {root: None}
    parent_edge = {}
    queue = [root]
    for current in queue:
        for neighbour, edge in adjacency[current]:
            if neighbour not in parent:
                parent[neighbour] = current
                parent_edge[neighbour] = edge
                queue.append(neighbour)
    tree_edges = set(parent_edge.values())
    chords = [edge for edge in edges if edge not in tree_edges]
    if len(tree_edges) != 7 or len(chords) != 5:
        raise ValueError("panel graph is not the expected connected cube graph")

    def tree_path(start, goal):
        previous = {start: None}
        previous_edge = {}
        frontier = [start]
        for current in frontier:
            if current == goal:
                break
            for neighbour, edge in adjacency[current]:
                if edge in tree_edges and neighbour not in previous:
                    previous[neighbour] = current
                    previous_edge[neighbour] = edge
                    frontier.append(neighbour)
        if goal not in previous:
            raise ValueError("spanning-tree path not found")
        path = []
        current = goal
        while current != start:
            before = previous[current]
            edge = previous_edge[current]
            path.append((edge, before, current))
            current = before
        return list(reversed(path))

    edge_index = {edge: i for i, edge in enumerate(edges)}
    cycles = np.zeros((len(chords), len(edges)), dtype=int)
    for row, chord in enumerate(chords):
        p, q = chord
        cycles[row, edge_index[chord]] = 1  # traverse chord p -> q
        for edge, before, current in tree_path(q, p):
            cycles[row, edge_index[edge]] = 1 if edge == (before, current) else -1

    incidence = np.zeros((len(PANEL_LIST), len(edges)), dtype=int)
    for j, (p, q) in enumerate(edges):
        incidence[PANEL_INDEX[p], j] = -1
        incidence[PANEL_INDEX[q], j] = 1
    if np.linalg.matrix_rank(cycles) != 5 or np.any(incidence @ cycles.T):
        raise ValueError("cycle basis failed its exact graph checks")
    return cycles


def panel_tangent_frames(s_c: float, s_d: float):
    """Build rational/algebraic orthonormal tangent frames for all panels."""
    if not (np.isfinite(s_c) and np.isfinite(s_d) and s_c > 0 and s_d > 0):
        raise ValueError("s_C and s_D must be finite and positive")
    nodes = rational_configuration(s_c, s_d)
    node_index = {name: i for i, name in enumerate(NODE_NAMES)}
    edges, _incident = _graph_data()
    normal_by_panel = {
        panel: nodes[node_index[NORMAL_NODE[label]]]
        for panel, label in PANEL_LABELS.items()
    }
    frames = {}
    for panel, label in PANEL_LABELS.items():
        node = NORMAL_NODE[label]
        n = normal_by_panel[panel]
        reference = nodes[node_index[REFERENCE_NODE[node]]]
        dot = float(reference @ n)
        if abs(dot - 1.0 / 3.0) > 2e-12:
            raise ValueError(f"reference normal for {label} is not at DAP cosine 1/3")
        u = (reference - dot * n) / SQRT_8_OVER_9
        v = np.cross(n, u)
        frames[panel] = (u, v)
    return nodes, normal_by_panel, frames


def _local_vertex_map(u, v, chirality: int, local_index: int):
    """3x2 map from (cos(phi),sin(phi)) to sqrt(3)*centred vertex offset."""
    if chirality not in (-1, 1):
        raise ValueError("each panel chirality must be -1 or +1")
    if local_index == 0:
        coeff_cos, coeff_sin = u, v
    elif local_index == 1:
        coeff_cos = -0.5 * u + chirality * SQRT3 / 2.0 * v
        coeff_sin = -0.5 * v - chirality * SQRT3 / 2.0 * u
    elif local_index == 2:
        coeff_cos = -0.5 * u - chirality * SQRT3 / 2.0 * v
        coeff_sin = -0.5 * v + chirality * SQRT3 / 2.0 * u
    else:
        raise ValueError("local triangle vertex index must be 0, 1, or 2")
    return np.column_stack((coeff_cos, coeff_sin))


def panel_triangle_offsets(u, v, normal, phase: float, chirality: int):
    """Return the three actual (not sqrt(3)-scaled) centred vertices."""
    if chirality not in (-1, 1):
        raise ValueError("chirality must be -1 or +1")
    up = np.cos(phase) * u + np.sin(phase) * v
    vp = np.cross(normal, up)
    return np.asarray([
        up / SQRT3,
        -up / (2.0 * SQRT3) + chirality * vp / 2.0,
        -up / (2.0 * SQRT3) - chirality * vp / 2.0,
    ])


def build_phase_cycle_matrix(s_c: float, s_d: float, chirality):
    """Return M (15x16), cycle basis and panel-local edge ordering.

    chirality may be a sequence in PANEL_LIST order or a panel->sign mapping.
    The phase vector order is (cos(phi_p),sin(phi_p)) panel by panel.
    """
    if isinstance(chirality, dict):
        signs = tuple(int(chirality[p]) for p in PANEL_LIST)
    else:
        signs = tuple(int(value) for value in chirality)
    if len(signs) != 8 or any(value not in (-1, 1) for value in signs):
        raise ValueError("chirality must provide eight signs, each -1 or +1")

    _nodes, _normal_by_panel, frames = panel_tangent_frames(s_c, s_d)
    edges, incident = _graph_data()
    cycles = fundamental_cycle_matrix()
    matrix = np.zeros((15, 16), dtype=float)

    for edge_index, edge in enumerate(edges):
        p, q = edge
        k_p = incident[p].index(edge)
        k_q = incident[q].index(edge)
        edge_map = np.zeros((3, 16), dtype=float)
        for panel, local_index, orientation in ((p, k_p, 1.0), (q, k_q, -1.0)):
            u, v = frames[panel]
            local_map = _local_vertex_map(
                u, v, signs[PANEL_INDEX[panel]], local_index
            )
            column = 2 * PANEL_INDEX[panel]
            edge_map[:, column:column + 2] += orientation * local_map
        for cycle_index in range(5):
            matrix[3 * cycle_index:3 * cycle_index + 3, :] += (
                cycles[cycle_index, edge_index] * edge_map
            )

    return matrix, cycles, incident


def phase_cycle_residual(matrix, phases):
    """Evaluate the 15 cycle residuals from eight panel phases."""
    phases = np.asarray(phases, dtype=float)
    if phases.shape != (8,):
        raise ValueError("phases must contain eight angles")
    phase_vector = np.column_stack((np.cos(phases), np.sin(phases))).reshape(16)
    return matrix @ phase_vector


def _rank(matrix, tolerance=1e-10):
    return int(np.linalg.matrix_rank(matrix, tol=tolerance))


def rank_screen():
    """Screen all 256 chirality patterns at generic and diagonal parameters."""
    patterns = list(itertools.product((-1, 1), repeat=8))
    generic_pairs = ((float(np.tan(0.7 / 2)), float(np.tan(1.3 / 2)),
                      "generic_0p7_1p3"),
                     (float(np.tan(1.0 / 2)), float(np.tan(1.5 / 2)),
                      "generic_1p0_1p5"))
    diagonal_angles = (1.2446686345053117, 2.0943951023931953)
    generic_counts = {}
    for s_c, s_d, label in generic_pairs:
        counts = {}
        for pattern in patterns:
            matrix, _cycles, _incident = build_phase_cycle_matrix(s_c, s_d, pattern)
            rank = _rank(matrix)
            counts[str(rank)] = counts.get(str(rank), 0) + 1
        generic_counts[label] = counts

    diagonal_counts = {}
    for theta in diagonal_angles:
        s = float(np.tan(theta / 2))
        counts = {}
        rank14_patterns = []
        for pattern in patterns:
            matrix, _cycles, _incident = build_phase_cycle_matrix(s, s, pattern)
            rank = _rank(matrix)
            counts[str(rank)] = counts.get(str(rank), 0) + 1
            if rank == 14:
                rank14_patterns.append(pattern)
        opposite_duplicate_signs = all(
            all(pattern[i] == -pattern[j] for i, j in DUPLICATE_NORMAL_PAIRS)
            for pattern in rank14_patterns
        )
        diagonal_counts[str(theta)] = {
            "rank_distribution": counts,
            "rank_14_pattern_count": len(rank14_patterns),
            "all_rank_14_patterns_flip_each_duplicate_normal_pair": opposite_duplicate_signs,
        }

    generic_all_rank_15 = all(
        counts == {"15": 256} for counts in generic_counts.values()
    )
    return {
        "status": "PASS" if generic_all_rank_15 else "FAIL",
        "panel_graph": {
            "vertices": 8, "physical_joints": 12, "cycle_rank": 5,
            "cycle_matrix_shape": [5, 12],
        },
        "phase_cycle_system": {
            "linear_matrix_shape": [15, 16],
            "phase_variables": 16,
            "unit_circle_constraints": 8,
            "chirality_patterns_screened": 256,
            "equation": "M(s_C,s_D,chirality) @ (cos(phi_p),sin(phi_p))_p = 0",
        },
        "generic_rank_distributions": generic_counts,
        "diagonal_rank_distributions": diagonal_counts,
        "interpretation": (
            "For every screened generic parameter pair, all 256 chirality "
            "matrices have rank 15 and therefore a one-dimensional phase "
            "kernel. At the two diagonal parameter samples the rank drops for "
            "selected chirality patterns. This identifies a smaller route to "
            "the exact feasibility problem, but a sampled rank screen is not "
            "a proof that off-diagonal solutions do not exist."
        ),
        "epistemic_status": "NUMERICALLY_VERIFIED_PHASE_CYCLE_REDUCTION; REAL_FEASIBILITY_OPEN",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    report = rank_screen()
    rendered = json.dumps(report, indent=2)
    print(rendered)
    if args.output:
        args.output.write_text(rendered + "\n", encoding="utf-8")
    if report["status"] != "PASS":
        raise SystemExit("generic Case-3 phase-cycle rank screen failed")


if __name__ == "__main__":
    main()

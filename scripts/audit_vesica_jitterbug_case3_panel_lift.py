"""Assemble the exact static constraints for lifting Stachel Case 3 to panels.

The six-node spherical quotient is expanded back to the original eight labelled
panels and twelve physical DAP joints. Identified spherical knots retain distinct
rigid panels; duplicate quotient bars are NOT discarded. This assembles ideal
static incidence, planarity, unit-panel-edge, and DAP-axis-angle constraints.
It does not solve the nonlinear metric feasibility problem.
"""
from __future__ import annotations
import itertools
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audit_vesica_jitterbug_stachel_case3_graph import configuration, COS_BAR

PANEL_LABELS = {
    (1, 2, 3): "K123", (1, 2, 4): "K124",
    (1, 5, 3): "K135", (1, 5, 4): "K145",
    (6, 2, 3): "K236", (6, 2, 4): "K246",
    (6, 5, 3): "K356", (6, 5, 4): "K456",
}
NORMAL_NODE = {
    "K123": "A", "K145": "A", "K236": "B", "K456": "B",
    "K124": "C", "K246": "D", "K135": "E", "K356": "F",
}

def physical_cube_edges():
    """Return all 12 physical DAP joints, preserving quotient multiplicity."""
    edges = set()
    opposite = ((1, 6), (2, 5), (3, 4))
    for vertex in PANEL_LABELS:
        for axis, pair in enumerate(opposite):
            neighbour = list(vertex)
            neighbour[axis] = pair[1] if vertex[axis] == pair[0] else pair[0]
            other = tuple(neighbour)
            if vertex < other:
                edges.add((vertex, other))
    return sorted(edges)

def panel_incidence():
    edges = physical_cube_edges()
    incident = {panel: [edge for edge in edges if panel in edge] for panel in PANEL_LABELS}
    return edges, incident

def assemble_from_normals(normals):
    """Assemble the physical panel system from six A,B,C,D,E,F unit normals."""
    names = ("A", "B", "C", "D", "E", "F")
    normals = np.asarray(normals, dtype=float)
    if normals.shape != (6, 3):
        raise ValueError(f"expected six 3D normals, got shape {normals.shape}")
    normal_by_panel = {panel: normals[names.index(NORMAL_NODE[label])]
                       for panel, label in PANEL_LABELS.items()}
    edges, incident = panel_incidence()
    edge_index = {edge: i for i, edge in enumerate(edges)}
    edge_unknowns = 3 * len(edges)
    plane_offset_index = {panel: edge_unknowns + i
                          for i, panel in enumerate(PANEL_LABELS)}
    plane_matrix = np.zeros((24, edge_unknowns + len(PANEL_LABELS)))
    row = 0
    for panel in PANEL_LABELS:
        n = normal_by_panel[panel]
        for edge in incident[panel]:
            j = edge_index[edge]
            plane_matrix[row, 3*j:3*j+3] = n
            plane_matrix[row, plane_offset_index[panel]] = -1.0
            row += 1
    metric_pairs = []
    for panel in PANEL_LABELS:
        for ea, eb in itertools.combinations(incident[panel], 2):
            metric_pairs.append((panel, ea, eb))
    dap_cosines = [float(normal_by_panel[a] @ normal_by_panel[b]) for a, b in edges]
    singular_values = np.linalg.svd(plane_matrix, compute_uv=False)
    plane_rank = int(np.linalg.matrix_rank(plane_matrix, tol=1e-10))
    return {
        "panel_normals": normal_by_panel, "physical_edges": edges,
        "incident_edges": incident, "plane_matrix": plane_matrix,
        "metric_pairs": metric_pairs, "dap_cosines": dap_cosines,
        "plane_rank": plane_rank, "plane_singular_values": singular_values,
    }


def assemble(theta_c=0.7, theta_d=1.3):
    """Assemble using the original trigonometric spherical parametrization."""
    return assemble_from_normals(configuration(theta_c, theta_d))

def audit(theta_c=0.7, theta_d=1.3):
    data = assemble(theta_c, theta_d)
    edges, incident, matrix = data["physical_edges"], data["incident_edges"], data["plane_matrix"]
    cosines = data["dap_cosines"]
    counts_ok = (len(PANEL_LABELS) == 8 and len(edges) == 12
        and all(len(incident[p]) == 3 for p in PANEL_LABELS)
        and len(data["metric_pairs"]) == 24
        and all(sum(edge in incident[p] for p in PANEL_LABELS) == 2 for edge in edges))
    angles_ok = max(abs(value - COS_BAR) for value in cosines) < 1e-10
    rank_ok = data["plane_rank"] == 24
    return {
        "status": "ASSEMBLED_NOT_SOLVED" if counts_ok and angles_ok and rank_ok else "FAIL",
        "parameters": {"theta_C": float(theta_c), "theta_D": float(theta_d)},
        "physical_model": {
            "labelled_rigid_panels": 8, "physical_DAP_joints": len(edges),
            "plane_incidence_equations": int(matrix.shape[0]),
            "linear_unknowns": int(matrix.shape[1]),
            "plane_incidence_matrix_rank": data["plane_rank"],
            "plane_incidence_nullity_before_metric_constraints": int(matrix.shape[1] - data["plane_rank"]),
            "rigid_unit_panel_edge_constraints": len(data["metric_pairs"]),
            "dap_axis_angle_constraints": len(edges),
        },
        "case3_normal_identifications": [["K123", "K145"], ["K236", "K456"]],
        "physical_joint_multiplicity_preserved": True,
        "physical_edges": [[PANEL_LABELS[a], PANEL_LABELS[b]] for a, b in edges],
        "panel_incidence_counts": {PANEL_LABELS[p]: len(incident[p]) for p in PANEL_LABELS},
        "max_dap_cosine_residual": max(abs(x - COS_BAR) for x in cosines),
        "plane_incidence_singular_values": data["plane_singular_values"].tolist(),
        "metric_constraints": [
            {"panel": PANEL_LABELS[panel], "edge_points": [
                [PANEL_LABELS[a], PANEL_LABELS[b]] for a, b in (ea, eb)],
             "equation": "||x_ea - x_eb||^2 = 1"}
            for panel, ea, eb in data["metric_pairs"]
        ],
        "feasibility_status": "OPEN_NONLINEAR_METRIC_SYSTEM_NOT_SOLVED",
        "interpretation": (
            "The six-node, seven-bar quotient expands to eight labelled panels and twelve physical DAP joints. "
            "The 24 linear plane-incidence equations are assembled and have full row rank. "
            "The remaining 24 unit-edge equations are quadratic in the twelve shared joint positions. "
            "This is a constraint assembly, not evidence that a rigid-panel lift exists or does not exist."),
        "epistemic_status": "CASE3_GRAPH_TO_PANEL_CONSTRAINTS_ASSEMBLED; NONLINEAR_FEASIBILITY_AND_MECHANICAL_JACOBIAN_OPEN",
    }

def main():
    report = audit()
    print(json.dumps(report, indent=2))
    if report["status"] == "FAIL":
        raise SystemExit("Case-3 panel-lift constraint assembly failed")

if __name__ == "__main__":
    main()

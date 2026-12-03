"""Numerical spherical-framework audit of Stachel's HEUREKA Case 3.

The eight knots and twelve equal-length bars of the regular M_O spherical
framework form the cube graph (Fig. 5). A cube-symmetry representative is
labelled using the knots named in Fig. 9 and the Case 3 identifications on
p. 458. The Case 3 quotient has six vertices and seven distinct bars.

This computes the spherical graph only. It does not lift the framework to
the 20-body / 24-revolute HEUREKA mechanism.
"""
from __future__ import annotations

import argparse
import json
from collections import defaultdict

import numpy as np


COS_BAR = 1.0 / 3.0
SIN_BAR = float(np.sqrt(1.0 - COS_BAR**2))
BAR_ANGLE_RAD = float(np.arccos(COS_BAR))

# Cube corners, with only the labels actually named by Stachel assigned.
CORNER_LABELS = {
    (1, -1, -1): "K123",
    (-1, 1, -1): "K145",
    (1, 1, -1): "K124",
    (-1, -1, -1): "K246",
    (1, -1, 1): "K236",
    (-1, 1, 1): "K456",
    (1, 1, 1): "U_plus_plus",   # unnamed in the Case 3 paragraph
    (-1, -1, 1): "U_minus_minus",  # unnamed in the Case 3 paragraph
}

# Cyclic cube-face boundaries in one symmetry-fixed representative.
FACE_CYCLES = {
    "Q1": ("K123", "K124", "K145", "K246"),
    "Q6": ("K236", "U_plus_plus", "K456", "U_minus_minus"),
    "Q2": ("K123", "K124", "U_plus_plus", "K236"),
    "Q4": ("K145", "K124", "U_plus_plus", "K456"),
    "Q3": ("K145", "K246", "U_minus_minus", "K456"),
    "Q5": ("K123", "K246", "U_minus_minus", "K236"),
}


class UnionFind:
    def __init__(self, items):
        self.parent = {item: item for item in items}

    def find(self, item):
        parent = self.parent[item]
        if parent != item:
            self.parent[item] = self.find(parent)
        return self.parent[item]

    def union(self, a, b):
        a, b = self.find(a), self.find(b)
        if a != b:
            self.parent[b] = a


def _canonical_cycle(cycle):
    """Canonicalize a cyclic sequence up to rotation and reversal."""
    values = tuple(cycle)
    candidates = []
    for seq in (values, tuple(reversed(values))):
        for i in range(len(seq)):
            candidates.append(seq[i:] + seq[:i])
    return min(candidates)


def quotient_graph():
    """Build the Case 3 quotient of the 8-vertex/12-edge cube graph."""
    uf = UnionFind(CORNER_LABELS.values())
    # Stachel p. 458: Q1 collapses because K145=K123; completion gives
    # Q2=Q4 and K236=K456, after which Q6 collapses.
    uf.union("K123", "K145")
    uf.union("K236", "K456")

    quotient_edges = set()
    for corner, label in CORNER_LABELS.items():
        for axis in range(3):
            neighbour = list(corner)
            neighbour[axis] *= -1
            neighbour = tuple(neighbour)
            if corner[axis] < 0:  # count each cube edge once
                other_label = CORNER_LABELS[neighbour]
                a, b = uf.find(label), uf.find(other_label)
                if a != b:
                    quotient_edges.add(tuple(sorted((a, b))))

    mapped_faces = {
        face: tuple(uf.find(label) for label in cycle)
        for face, cycle in FACE_CYCLES.items()
    }
    face_edge_sets = {}
    for face, cycle in mapped_faces.items():
        pairs = []
        for i, a in enumerate(cycle):
            b = cycle[(i + 1) % len(cycle)]
            if a != b:
                pairs.append(tuple(sorted((a, b))))
        face_edge_sets[face] = tuple(sorted(set(pairs)))

    nodes = sorted({uf.find(label) for label in CORNER_LABELS.values()})
    return {
        "nodes": nodes,
        "edges": sorted(quotient_edges),
        "mapped_faces": mapped_faces,
        "face_edge_sets": face_edge_sets,
        "equivalence_classes": {
            node: sorted(label for label in CORNER_LABELS.values()
                         if uf.find(label) == node)
            for node in nodes
        },
    }


def _on_circle_about_a(theta):
    return np.array([
        SIN_BAR * np.cos(theta),
        SIN_BAR * np.sin(theta),
        COS_BAR,
    ])


_A = np.array([0.0, 0.0, 1.0])
_B = np.array([SIN_BAR, 0.0, COS_BAR])
_E1 = np.array([COS_BAR, 0.0, -SIN_BAR])
_E2 = np.array([0.0, 1.0, 0.0])


def _on_circle_about_b(phi):
    return COS_BAR * _B + SIN_BAR * (
        np.cos(phi) * _E1 + np.sin(phi) * _E2
    )


def _closing_azimuth(theta):
    """Choose one continuous branch so A-C-E-B-A has all sides alpha."""
    point = _on_circle_about_a(theta)
    p = SIN_BAR * float(_E1 @ point)
    q = SIN_BAR * float(_E2 @ point)
    target = COS_BAR - COS_BAR * float(_B @ point)
    radius = float(np.hypot(p, q))
    if radius < 1e-14 or abs(target / radius) > 1.0 + 1e-12:
        raise ValueError("the selected spherical quadrilateral branch is not real")
    delta = float(np.arctan2(q, p))
    return delta - float(np.arccos(np.clip(target / radius, -1.0, 1.0)))


def configuration(theta_c=0.7, theta_d=1.3):
    """A two-parameter Case 3 realization, ordered A,B,C,E,D,F.

    A and B are fixed at spherical distance alpha. The two remaining
    spherical quadrilaterals flex independently through theta_c and theta_d.
    """
    c = _on_circle_about_a(theta_c)
    e = _on_circle_about_b(_closing_azimuth(theta_c))
    d = _on_circle_about_a(theta_d)
    f = _on_circle_about_b(_closing_azimuth(theta_d))
    return np.array([_A, _B, c, e, d, f])


# Quotient graph edges:
# Q2=Q4: A-C-E-B-A; Q3=Q5: A-D-F-B-A.
# Q1 and Q6 are the dyads A-C-A-D and B-E-B-F.
NODE_NAMES = ("A", "B", "C", "E", "D", "F")
GRAPH_EDGES = (
    (0, 1),  # A-B, the common edge of the two quadrangles
    (0, 2),  # A-C
    (2, 3),  # C-E
    (3, 1),  # E-B
    (0, 4),  # A-D
    (4, 5),  # D-F
    (5, 1),  # F-B
)


def _tangent_basis(point):
    reference = (np.array([1.0, 0.0, 0.0])
                 if abs(float(point[0])) < 0.8
                 else np.array([0.0, 1.0, 0.0]))
    first = reference - point * float(reference @ point)
    first /= np.linalg.norm(first)
    second = np.cross(point, first)
    return np.column_stack((first, second))


def spherical_jacobian(points):
    bases = [_tangent_basis(point) for point in points]
    jacobian = np.zeros((len(GRAPH_EDGES), 2 * len(points)))
    for row, (i, j) in enumerate(GRAPH_EDGES):
        jacobian[row, 2*i:2*i+2] = points[j] @ bases[i]
        jacobian[row, 2*j:2*j+2] = points[i] @ bases[j]
    return jacobian, bases


def _parameter_tangents(theta_c, theta_d, bases, step=1e-6):
    columns = []
    for dc, dd in ((step, 0.0), (0.0, step)):
        plus = configuration(theta_c + dc, theta_d + dd)
        minus = configuration(theta_c - dc, theta_d - dd)
        derivative = (plus - minus) / (2.0 * step)
        columns.append(np.concatenate([
            bases[i].T @ derivative[i] for i in range(len(derivative))
        ]))
    return np.column_stack(columns)


def audit():
    graph = quotient_graph()
    points = configuration()
    jacobian, bases = spherical_jacobian(points)
    singular_values = np.linalg.svd(jacobian, compute_uv=False)
    rank = int(np.linalg.matrix_rank(jacobian, tol=1e-10))
    tangent_nullity = jacobian.shape[1] - rank

    # Three infinitesimal global rotations must lie in the Jacobian kernel.
    rigid_modes = np.zeros((12, 3))
    for axis, omega in enumerate(np.eye(3)):
        for i, point in enumerate(points):
            rigid_modes[2*i:2*i+2, axis] = (
                bases[i].T @ np.cross(omega, point)
            )
    rigid_rank = int(np.linalg.matrix_rank(rigid_modes, tol=1e-10))
    rigid_mode_residual = float(np.linalg.norm(jacobian @ rigid_modes))

    parameter_modes = _parameter_tangents(0.7, 1.3, bases)
    parameter_rank = int(np.linalg.matrix_rank(parameter_modes, tol=1e-9))
    parameter_residual = float(np.linalg.norm(jacobian @ parameter_modes))

    edge_residuals = [
        abs(float(points[i] @ points[j]) - COS_BAR)
        for i, j in GRAPH_EDGES
    ]
    unit_residuals = [
        abs(float(point @ point) - 1.0) for point in points
    ]

    face_checks = {
        "Q1_is_dyad": len(graph["face_edge_sets"]["Q1"]) == 2,
        "Q6_is_dyad": len(graph["face_edge_sets"]["Q6"]) == 2,
        "Q2_equals_Q4": graph["face_edge_sets"]["Q2"] == graph["face_edge_sets"]["Q4"],
        "Q3_equals_Q5": graph["face_edge_sets"]["Q3"] == graph["face_edge_sets"]["Q5"],
    }

    passed = (
        len(graph["nodes"]) == 6
        and len(graph["edges"]) == 7
        and all(face_checks.values())
        and rank == 7
        and tangent_nullity == 5
        and rigid_rank == 3
        and parameter_rank == 2
        and max(edge_residuals) < 1e-10
        and max(unit_residuals) < 1e-10
        and rigid_mode_residual < 1e-10
        and parameter_residual < 1e-8
    )
    return {
        "status": "PASS" if passed else "FAIL",
        "source": (
            "H. Stachel, The HEUREKA-Polyhedron, pp. 452-453 (cube spherical "
            "framework, Fig. 5) and p. 458 (Case 3 identifications); Fig. 9 "
            "on p. 458 is Case 2 and is used only for the knot labels."
        ),
        "construction": {
            "regular_framework": "cube graph Q3 with 8 knots and 12 equal bars",
            "case3_identifications": ["K145=K123", "K236=K456"],
            "quotient_graph": "6 vertices, 7 distinct bars",
            "quotient_nodes": graph["nodes"],
            "equivalence_classes": graph["equivalence_classes"],
            "quotient_edges": graph["edges"],
            "face_checks": face_checks,
            "face_edge_sets": graph["face_edge_sets"],
            "bar_angle_rad": BAR_ANGLE_RAD,
            "bar_angle_deg": float(np.degrees(BAR_ANGLE_RAD)),
            "bar_dot_product": COS_BAR,
        },
        "numerical_framework": {
            "configuration_node_order": list(NODE_NAMES),
            "configuration": points.tolist(),
            "edge_constraint": "n_i dot n_j = 1/3 for every quotient bar",
            "max_unit_sphere_residual": max(unit_residuals),
            "max_bar_constraint_residual": max(edge_residuals),
            "jacobian_shape": list(jacobian.shape),
            "jacobian_singular_values": singular_values.tolist(),
            "jacobian_rank": rank,
            "tangent_space_dimension_before_quotient_by_SO3": tangent_nullity,
            "global_rotation_mode_rank": rigid_rank,
            "global_rotation_kernel_residual": rigid_mode_residual,
            "internal_dimension_after_SO3_quotient": tangent_nullity - rigid_rank,
            "explicit_two_parameter_family": {
                "parameters": ["theta_C", "theta_D"],
                "parameter_tangent_rank": parameter_rank,
                "parameter_tangent_kernel_residual": parameter_residual,
            },
        },
        "interpretation": (
            "At this non-symmetric realization the 7x12 spherical Jacobian has "
            "full row rank 7. Its 5-dimensional tangent kernel contains 3 global "
            "rotations and 2 independent internal directions. The two independent "
            "four-bar spherical quadrilaterals give an explicit local two-parameter "
            "family. This verifies Stachel's two-parameter claim at graph level."
        ),
        "mechanical_lift": {
            "status": "NOT_ESTABLISHED",
            "full_20_body_24_revolute_jacobian": "NOT_COMPUTED",
            "reason": (
                "The graph realization does not determine the eight labelled "
                "rigid-panel poses, local DAP attachment frames, or a compatible "
                "20-body configuration."
            ),
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--all-scenarios", action="store_true",
                        help="reserved for future additional Q2/Q3 collapse branches")
    args = parser.parse_args()
    report = audit()
    print(json.dumps(report, indent=2))
    if report["status"] != "PASS":
        raise SystemExit("Stachel Case 3 spherical graph audit failed")


if __name__ == "__main__":
    main()

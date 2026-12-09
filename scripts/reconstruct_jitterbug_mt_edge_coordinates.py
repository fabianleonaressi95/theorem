"""Exact coordinate reconstruction of Stachel's tetrahedral M_T branch.

The regular tetrahedron is represented by four rational vertices.  For each
face (i,j,k), two complementary equilateral panels are formed from the
directed edge points at fractions t and 1-t.  At t=1/3 these are the
12 vertices of the truncated tetrahedron described by Stachel.

This is a geometric coordinate audit, not a rigid-body trajectory or a
revolute-joint screw-Jacobian reconstruction.
"""
from __future__ import annotations

from collections import Counter
from fractions import Fraction
from itertools import combinations
from typing import TypeAlias

Point: TypeAlias = tuple[Fraction, Fraction, Fraction]

TETRAHEDRON: tuple[tuple[int, int, int], ...] = (
    (1, 1, 1),
    (1, -1, -1),
    (-1, 1, -1),
    (-1, -1, 1),
)
FACES = tuple(combinations(range(4), 3))
EDGES = tuple(combinations(range(4), 2))


def interpolate(a: tuple[int, int, int],
                b: tuple[int, int, int],
                t: Fraction) -> Point:
    return tuple((1 - t) * a[k] + t * b[k] for k in range(3))  # type: ignore[return-value]


def squared_distance(a: Point, b: Point) -> Fraction:
    return sum((a[k] - b[k]) ** 2 for k in range(3))


def panel_points(face: tuple[int, int, int], t: Fraction) -> tuple[Point, Point, Point]:
    i, j, k = face
    return (
        interpolate(TETRAHEDRON[i], TETRAHEDRON[j], t),
        interpolate(TETRAHEDRON[j], TETRAHEDRON[k], t),
        interpolate(TETRAHEDRON[k], TETRAHEDRON[i], t),
    )


def reconstruct(t: Fraction = Fraction(1, 3)) -> dict[str, object]:
    if not (0 < t < Fraction(1, 2)):
        raise ValueError("Use an interior parameter 0 < t < 1/2.")

    panels: list[tuple[tuple[int, int, int], Fraction, tuple[Point, Point, Point]]] = []
    incidences: Counter[Point] = Counter()
    for face in FACES:
        for fraction in (t, 1 - t):
            points = panel_points(face, fraction)
            panels.append((face, fraction, points))
            incidences.update(points)

    all_points = set(incidences)
    edge_points: dict[tuple[int, int], set[Point]] = {edge: set() for edge in EDGES}
    for a, b in EDGES:
        edge_points[(a, b)].add(interpolate(TETRAHEDRON[a], TETRAHEDRON[b], t))
        edge_points[(a, b)].add(interpolate(TETRAHEDRON[a], TETRAHEDRON[b], 1 - t))

    panel_side_squared = {
        squared_distance(points[i], points[(i + 1) % 3])
        for _, _, points in panels
        for i in range(3)
    }

    return {
        "source": "H. Stachel, The HEUREKA-Polyhedron (1991), pp. 456-457, Fig. 7-8",
        "branch": "M_T",
        "parameter": (t.numerator, t.denominator),
        "tetrahedron_vertices": TETRAHEDRON,
        "tetrahedron_edge_squared": Fraction(8),
        "panel_count": len(panels),
        "panels_per_tetrahedron_face": tuple(
            sum(1 for f, _, _ in panels if f == face) for face in FACES
        ),
        "unique_panel_vertex_count": len(all_points),
        "panel_vertex_incidence_counts": tuple(sorted(Counter(incidences.values()).items())),
        "tetrahedron_edge_count": len(EDGES),
        "edge_point_counts": tuple(sorted(len(points) for points in edge_points.values())),
        "panel_side_squared_values": tuple(sorted(panel_side_squared)),
        "all_panels_equilateral": len(panel_side_squared) == 1,
        "all_12_vertices_are_two_panel_joints": (
            len(all_points) == 12 and set(incidences.values()) == {2}
        ),
        "truncated_tetrahedron_vertex_geometry": (
            t == Fraction(1, 3)
            and len(all_points) == 12
            and all(len(points) == 2 for points in edge_points.values())
        ),
        "panel_coordinates": tuple(
            (face, (fraction.numerator, fraction.denominator), points)
            for face, fraction, points in panels
        ),
        "rigid_body_pose_curve": "NOT_RECONSTRUCTED",
        "full_20_body_24_revolute_screw_jacobian": "OPEN",
        "kinematic_status": "EXACT_PANEL_COORDINATES_AT_FIXED_T; FULL_MOTION_OPEN",
    }


if __name__ == "__main__":
    report = reconstruct()
    for key, value in report.items():
        print(f"{key}: {value}")
    if report["panel_count"] != 8:
        raise SystemExit("Expected eight triangular panels")
    if report["unique_panel_vertex_count"] != 12:
        raise SystemExit("Expected twelve distinct panel vertices")
    if not report["all_panels_equilateral"]:
        raise SystemExit("Panel edge lengths are not all equal")
    if not report["all_12_vertices_are_two_panel_joints"]:
        raise SystemExit("Each reconstructed joint must join exactly two panels")
    if not report["truncated_tetrahedron_vertex_geometry"]:
        raise SystemExit("The t=1/3 geometry is not the expected truncated tetrahedron")

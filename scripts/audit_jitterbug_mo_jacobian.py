"""Numerical screw-theory audit of Stachel's octahedral Jitterbug branch.

Eight rigid equilateral panels are inscribed in the eight faces of a unit-edge
regular octahedron and globally dilated so each panel has unit side length.
The 12 special joints are modelled as two-DOF joints: the shared point has
equal velocity on both panels, and relative angular velocity lies in the span
of the two panel normals.

This is a numerical finite-difference audit, not an exact symbolic proof.
"""
from __future__ import annotations

from itertools import combinations, product
import math

import numpy as np


FACES = tuple(product((-1, 1), repeat=3))
OCTAHEDRON_RADIUS = 1.0 / math.sqrt(2.0)  # octahedron edge length = 1


def panel_vertices(face: tuple[int, int, int], t: float) -> np.ndarray:
    """Return the three unit-side vertices of the panel over one octahedron face."""
    a = OCTAHEDRON_RADIUS
    base = (
        np.array((face[0] * a, 0.0, 0.0)),
        np.array((0.0, face[1] * a, 0.0)),
        np.array((0.0, 0.0, face[2] * a)),
    )
    parity = face[0] * face[1] * face[2]
    order = (0, 1, 2) if parity > 0 else (0, 2, 1)
    ordered = tuple(base[i] for i in order)
    u = t if parity > 0 else 1.0 - t
    raw = np.array([
        (1.0 - u) * ordered[i] + u * ordered[(i + 1) % 3]
        for i in range(3)
    ])
    side = float(np.linalg.norm(raw[1] - raw[0]))
    return raw / side


def panel_frames(t: float) -> dict[tuple[int, int, int], tuple[np.ndarray, np.ndarray]]:
    """World rigid frames (origin, rotation) for the eight triangular panels."""
    frames = {}
    for face in FACES:
        p0, p1, p2 = panel_vertices(face, t)
        ex = (p1 - p0) / np.linalg.norm(p1 - p0)
        temp = p2 - p0
        ey = temp - float(np.dot(temp, ex)) * ex
        ey = ey / np.linalg.norm(ey)
        ez = np.cross(ex, ey)
        frames[face] = (p0, np.column_stack((ex, ey, ez)))
    return frames


def special_joint_pairs() -> tuple[tuple[tuple[int, int, int], tuple[int, int, int]], ...]:
    """The 12 pairs of octahedron faces sharing an edge."""
    return tuple(
        (f, g)
        for f, g in combinations(FACES, 2)
        if sum(a != b for a, b in zip(f, g)) == 1
    )


def joint_point(
    f: tuple[int, int, int], g: tuple[int, int, int], t: float
) -> tuple[np.ndarray, float]:
    """Locate the common panel vertex and return its mismatch as a QC value."""
    p = panel_vertices(f, t)
    q = panel_vertices(g, t)
    distances = np.linalg.norm(p[:, None, :] - q[None, :, :], axis=2)
    i, j = np.unravel_index(int(np.argmin(distances)), distances.shape)
    return 0.5 * (p[i] + q[j]), float(distances[i, j])


def _skew(x: np.ndarray) -> np.ndarray:
    return np.array([
        [0.0, -x[2], x[1]],
        [x[2], 0.0, -x[0]],
        [-x[1], x[0], 0.0],
    ])


def panel_spatial_twists(t: float, step: float = 1e-6):
    """Central-difference spatial twists (v, omega) of all panel frames."""
    current = panel_frames(t)
    minus = panel_frames(t - step)
    plus = panel_frames(t + step)
    twists = {}
    for face in FACES:
        p, rotation = current[face]
        p_minus, r_minus = minus[face]
        p_plus, r_plus = plus[face]
        p_dot = (p_plus - p_minus) / (2.0 * step)
        r_dot = (r_plus - r_minus) / (2.0 * step)
        angular_matrix = r_dot @ rotation.T
        omega = np.array((
            angular_matrix[2, 1],
            angular_matrix[0, 2],
            angular_matrix[1, 0],
        ))
        # Spatial twist convention: velocity(x) = v + omega x x.
        v = p_dot - np.cross(omega, p)
        twists[face] = (v, omega)
    return twists


def constraint_jacobian(t: float) -> tuple[np.ndarray, float]:
    """Build the 48x42 joint-constraint Jacobian with one panel grounded.

    Per special joint:
      (i) three rows equate the two panel velocities at the shared point;
      (ii) one row removes the angular component perpendicular to both panel
           normals, so relative angular velocity lies in span(n_f, n_g).
    """
    frames = panel_frames(t)
    ground = FACES[0]
    moving = tuple(face for face in FACES if face != ground)
    columns = {face: slice(6 * i, 6 * i + 6) for i, face in enumerate(moving)}
    rows = []
    max_joint_mismatch = 0.0

    for f, g in special_joint_pairs():
        point, mismatch = joint_point(f, g, t)
        max_joint_mismatch = max(max_joint_mismatch, mismatch)
        row = np.zeros((4, 6 * len(moving)))
        nf = frames[f][1][:, 2]
        ng = frames[g][1][:, 2]
        normal_cross = np.cross(nf, ng)

        for sign, face in ((1.0, f), (-1.0, g)):
            if face == ground:
                continue
            sl = columns[face]
            row[:3, sl.start:sl.start + 3] = sign * np.eye(3)
            row[:3, sl.start + 3:sl.stop] = sign * (-_skew(point))
            row[3, sl.start + 3:sl.stop] = sign * normal_cross
        rows.append(row)

    return np.vstack(rows), max_joint_mismatch


def tangent_vector(t: float, step: float = 1e-6) -> np.ndarray:
    """Relative panel twists along the explicit one-parameter M_O curve."""
    twists = panel_spatial_twists(t, step)
    ground_v, ground_w = twists[FACES[0]]
    return np.concatenate([
        np.concatenate((twists[face][0] - ground_v, twists[face][1] - ground_w))
        for face in FACES if face != FACES[0]
    ])


def audit_point(t: float, rank_rtol: float = 1e-8) -> dict[str, float | int | list[int]]:
    jacobian, mismatch = constraint_jacobian(t)
    singular_values = np.linalg.svd(jacobian, compute_uv=False)
    rank = int(np.sum(singular_values > rank_rtol * singular_values[0]))
    q_dot = tangent_vector(t)
    residual = float(np.linalg.norm(jacobian @ q_dot) / np.linalg.norm(q_dot))
    return {
        "t": float(t),
        "rows": int(jacobian.shape[0]),
        "columns": int(jacobian.shape[1]),
        "rank": rank,
        "nullity": int(jacobian.shape[1] - rank),
        "max_joint_mismatch": mismatch,
        "relative_tangent_residual": residual,
        "smallest_singular_values": singular_values[-3:].tolist(),
    }


def audit() -> dict[str, object]:
    golden = (math.sqrt(5.0) - 1.0) / 2.0
    samples = (0.05, 0.1, 0.25, (3.0 - math.sqrt(5.0)) / 2.0,
               0.5, golden, 0.75, 0.9, 0.95)
    results = [audit_point(t) for t in samples]
    return {
        "panels": len(FACES),
        "special_joints": len(special_joint_pairs()),
        "samples": results,
        "all_rank_41": all(item["rank"] == 41 for item in results),
        "all_nullity_1": all(item["nullity"] == 1 for item in results),
        "max_joint_mismatch": max(item["max_joint_mismatch"] for item in results),
        "max_relative_tangent_residual": max(
            item["relative_tangent_residual"] for item in results
        ),
    }


if __name__ == "__main__":
    report = audit()
    for item in report["samples"]:
        print(item)
    print({key: value for key, value in report.items() if key != "samples"})
    if not (report["all_rank_41"] and report["all_nullity_1"]):
        raise SystemExit("Expected one-dimensional instantaneous mobility was not found")
    if report["max_joint_mismatch"] > 1e-9:
        raise SystemExit("Panel joint positions do not close")
    if report["max_relative_tangent_residual"] > 1e-6:
        raise SystemExit("The explicit M_O tangent violates the joint constraints")

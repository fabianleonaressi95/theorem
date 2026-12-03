"""Full 20-body / 24-revolute reconstruction of Stachel's M_T branch.

Eight rigid equilateral panels are placed on the four oriented faces of a
regular tetrahedron.  Each face carries complementary panels at edge fractions
t and 1-t.  Twelve rigid sectors connect the two panel normals at each shared
vertex.  The sector's two revolute axes have the source-prescribed angle
arccos(1/3) = 70.528... degrees.

The script builds the 120x120 instantaneous revolute-joint constraint
Jacobian.  It does not infer a Maxwell field or any electromagnetic coupling.
"""
from __future__ import annotations

from collections import defaultdict
from itertools import combinations
import math

import numpy as np


TETRAHEDRON = np.array(
    ((1.0, 1.0, 1.0), (1.0, -1.0, -1.0),
     (-1.0, 1.0, -1.0), (-1.0, -1.0, 1.0)),
    dtype=float,
)


def unit(vector: np.ndarray) -> np.ndarray:
    norm = np.linalg.norm(vector)
    if norm == 0:
        raise ValueError("Cannot normalize a zero vector")
    return vector / norm


def skew(vector: np.ndarray) -> np.ndarray:
    x, y, z = vector
    return np.array(((0.0, -z, y), (z, 0.0, -x), (-y, x, 0.0)))


def oriented_tetrahedron_faces() -> tuple[tuple[int, int, int], ...]:
    faces = []
    for face in combinations(range(4), 3):
        a, b, c = TETRAHEDRON[list(face)]
        normal = unit(np.cross(b - a, c - a))
        if np.dot(normal, (a + b + c) / 3.0) > 0:
            faces.append(face)
        else:
            faces.append((face[0], face[2], face[1]))
    return tuple(faces)


def build_configuration(t: float) -> tuple[list[tuple[np.ndarray, np.ndarray]],
                                             list[tuple[int, int, np.ndarray, np.ndarray]],
                                             dict[str, object]]:
    """Return 20 body poses, 24 revolute joints, and geometric diagnostics."""
    if not 0.0 < t < 0.5:
        raise ValueError("The regular M_T branch requires 0 < t < 1/2.")

    faces = oriented_tetrahedron_faces()
    # Tetrahedron edge length is sqrt(8).  This common dilation makes every
    # inscribed triangular panel have side length exactly one.
    scale = 1.0 / math.sqrt(8.0 * (1.0 - 3.0 * t + 3.0 * t * t))

    panel_records = []
    for face in faces:
        a, b, c = face
        for fraction in (t, 1.0 - t):
            raw = (
                (1.0 - fraction) * TETRAHEDRON[a] + fraction * TETRAHEDRON[b],
                (1.0 - fraction) * TETRAHEDRON[b] + fraction * TETRAHEDRON[c],
                (1.0 - fraction) * TETRAHEDRON[c] + fraction * TETRAHEDRON[a],
            )
            points = np.asarray(raw) * scale
            x_axis = unit(points[1] - points[0])
            z_axis = unit(np.cross(points[1] - points[0], points[2] - points[0]))
            y_axis = np.cross(z_axis, x_axis)
            rotation = np.column_stack((x_axis, y_axis, z_axis))
            panel_records.append((face, fraction, points, rotation, points[0], z_axis))

    # Each physical vertex is generated independently by the two incident
    # tetrahedron faces.  Rounding is used only as a stable coincidence key;
    # the sector origin is the mean of the two unrounded constructions.
    incidence: dict[tuple[float, float, float], list[tuple[int, np.ndarray]]] = defaultdict(list)
    for panel_index, (_, _, points, _, _, _) in enumerate(panel_records):
        for point in points:
            incidence[tuple(np.round(point, 12))].append((panel_index, point))

    panel_poses = [(record[3], record[4]) for record in panel_records]
    sector_poses = []
    joints = []
    sector_axis_dots = []
    for entries in incidence.values():
        if len(entries) != 2:
            raise RuntimeError(f"Expected a two-panel joint, got {len(entries)} incidences")
        (first, point_a), (second, point_b) = entries
        point = 0.5 * (point_a + point_b)

        _, fraction_a, _, _, _, normal_a = panel_records[first]
        _, fraction_b, _, _, _, normal_b = panel_records[second]
        # Stachel's alternating outward/inward normal convention:
        # the two oriented sector axes have dot product +1/3.
        axis_a = normal_a * (1.0 if abs(fraction_a - t) < 1e-10 else -1.0)
        axis_b = normal_b * (1.0 if abs(fraction_b - t) < 1e-10 else -1.0)
        axis_dot = float(np.dot(axis_a, axis_b))
        sector_axis_dots.append(axis_dot)

        # A sector frame maps its local z-axis to axis_a and its second
        # local hinge axis (sin(theta), 0, cos(theta)) to axis_b.
        cos_theta = float(np.clip(axis_dot, -1.0, 1.0))
        x_axis = unit(axis_b - cos_theta * axis_a)
        y_axis = np.cross(axis_a, x_axis)
        sector_rotation = np.column_stack((x_axis, y_axis, axis_a))

        sector_index = 8 + len(sector_poses)
        sector_poses.append((sector_rotation, point))
        joints.append((first, sector_index, point, axis_a))
        joints.append((second, sector_index, point, axis_b))

    poses = panel_poses + sector_poses
    if len(poses) != 20 or len(joints) != 24:
        raise RuntimeError("The construction must contain 20 bodies and 24 revolute joints")

    diagnostics = {
        "panel_count": len(panel_poses),
        "sector_count": len(sector_poses),
        "body_count": len(poses),
        "revolute_joint_count": len(joints),
        "joint_axis_dot_min": min(sector_axis_dots),
        "joint_axis_dot_max": max(sector_axis_dots),
        "expected_axis_dot": 1.0 / 3.0,
        "max_joint_point_mismatch": max(
            float(np.linalg.norm(a - b))
            for entries in incidence.values()
            for (_, a), (_, b) in [entries]
        ),
        "panel_side_length_max_error": max(
            abs(float(np.linalg.norm(record[2][(i + 1) % 3] - record[2][i])) - 1.0)
            for record in panel_records for i in range(3)
        ),
    }
    return poses, joints, diagnostics


def revolute_constraint_jacobian(
    body_count: int,
    joints: list[tuple[int, int, np.ndarray, np.ndarray]],
) -> np.ndarray:
    """Five instantaneous constraints per revolute joint; twist order (omega,v)."""
    matrix = np.zeros((5 * len(joints), 6 * body_count), dtype=float)
    for joint_index, (body_a, body_b, point, axis) in enumerate(joints):
        axis = unit(axis)
        seed = np.array((1.0, 0.0, 0.0)) if abs(axis[0]) < 0.8 else np.array((0.0, 1.0, 0.0))
        e1 = unit(np.cross(axis, seed))
        e2 = np.cross(axis, e1)
        row = 5 * joint_index

        # Relative angular velocity is allowed only along the hinge axis.
        for offset, direction in enumerate((e1, e2)):
            matrix[row + offset, 6 * body_a:6 * body_a + 3] = direction
            matrix[row + offset, 6 * body_b:6 * body_b + 3] = -direction

        # The two bodies have the same velocity at the joint point.
        matrix[row + 2:row + 5, 6 * body_a:6 * body_a + 3] = -skew(point)
        matrix[row + 2:row + 5, 6 * body_a + 3:6 * body_a + 6] = np.eye(3)
        matrix[row + 2:row + 5, 6 * body_b:6 * body_b + 3] = skew(point)
        matrix[row + 2:row + 5, 6 * body_b + 3:6 * body_b + 6] = -np.eye(3)
    return matrix


def pose_tangent(poses_minus, poses_plus, step: float) -> np.ndarray:
    """Central-difference spatial twists in (omega,v) convention."""
    twists = []
    for (rotation_minus, position_minus), (rotation_plus, position_plus) in zip(
        poses_minus, poses_plus
    ):
        rotation_dot = (rotation_plus - rotation_minus) / (2.0 * step)
        rotation_mid = 0.5 * (rotation_plus + rotation_minus)
        omega_matrix = rotation_dot @ rotation_mid.T
        omega_matrix = 0.5 * (omega_matrix - omega_matrix.T)
        omega = np.array((omega_matrix[2, 1], omega_matrix[0, 2], omega_matrix[1, 0]))
        position_mid = 0.5 * (position_plus + position_minus)
        position_dot = (position_plus - position_minus) / (2.0 * step)
        linear = position_dot - np.cross(omega, position_mid)
        twists.extend((*omega, *linear))
    return np.asarray(twists)


def audit(t: float = 1.0 / 3.0, finite_difference_step: float = 1e-5) -> dict[str, object]:
    poses, joints, diagnostics = build_configuration(t)
    matrix = revolute_constraint_jacobian(len(poses), joints)
    singular_values = np.linalg.svd(matrix, compute_uv=False)
    rank = int(np.linalg.matrix_rank(matrix, tol=1e-8))

    minus_poses, _, _ = build_configuration(t - finite_difference_step)
    plus_poses, _, _ = build_configuration(t + finite_difference_step)
    tangent = pose_tangent(minus_poses, plus_poses, finite_difference_step)
    tangent_residual = float(np.linalg.norm(matrix @ tangent) / np.linalg.norm(tangent))

    global_modes = np.zeros((6 * len(poses), 6), dtype=float)
    for body_index in range(len(poses)):
        for axis in range(3):
            global_modes[6 * body_index + axis, axis] = 1.0
            global_modes[6 * body_index + 3 + axis, 3 + axis] = 1.0
    global_residual = float(np.linalg.norm(matrix @ global_modes))

    # Remove the six global SE(3) modes from the branch tangent.  A nonzero
    # remainder verifies that the seventh null direction is internal.
    internal_tangent = tangent - global_modes @ np.linalg.lstsq(global_modes, tangent, rcond=None)[0]
    internal_tangent_norm = float(np.linalg.norm(internal_tangent))

    return {
        "source": "H. Stachel, The HEUREKA-Polyhedron (1991), pp. 456-457, Figs. 7-8",
        "branch": "M_T",
        "parameter_t": t,
        "constraint_jacobian_shape": tuple(matrix.shape),
        "rank_tolerance": 1e-8,
        "rank": rank,
        "nullity": int(matrix.shape[1] - rank),
        "smallest_singular_values": tuple(float(x) for x in singular_values[-8:]),
        "tangent_relative_constraint_residual": tangent_residual,
        "global_SE3_constraint_residual": global_residual,
        "internal_tangent_norm_after_SE3_quotient": internal_tangent_norm,
        **diagnostics,
        "status": "NUMERICALLY_RECONSTRUCTED_M_T_FULL_REVOLUTE_MODEL",
        "maxwell_or_alpha_coupling": "OPEN; NOT DERIVED BY THIS MECHANICAL MODEL",
    }


if __name__ == "__main__":
    report = audit()
    for key, value in report.items():
        print(f"{key}: {value}")
    if report["constraint_jacobian_shape"] != (120, 120):
        raise SystemExit("Expected a 120x120 full HEUREKA constraint Jacobian")
    if report["rank"] != 113 or report["nullity"] != 7:
        raise SystemExit("Unexpected M_T revolute-joint Jacobian rank/nullity")
    if report["tangent_relative_constraint_residual"] > 1e-7:
        raise SystemExit("The reconstructed M_T tangent does not satisfy the constraints")
    if report["joint_axis_dot_min"] < 1.0 / 3.0 - 1e-9 or report["joint_axis_dot_max"] > 1.0 / 3.0 + 1e-9:
        raise SystemExit("The special-joint sector angle is inconsistent with Stachel's geometry")

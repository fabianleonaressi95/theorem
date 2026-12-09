"""Independent 12-parameter rigidity audit for the Stachel M_O ansatz.

Each of the 12 octahedron edges receives its own split parameter. The eight
triangular panels are required to remain mutually congruent equilateral
triangles: all 24 squared side lengths must agree, up to the common scale
removed by the original Stachel normalization. The Jacobian of these 23
independent equality constraints is evaluated at the symmetric branch.

This is an ansatz-level necessary-constraint audit, not a replacement for the
full 20-body joint-closure Jacobian and not a global mobility proof.
"""
from __future__ import annotations

import argparse
import itertools
import json
from pathlib import Path

import numpy as np

EDGE_KEYS = [
    (i, j, si, sj)
    for i, j in itertools.combinations(range(3), 2)
    for si, sj in itertools.product((1, -1), repeat=2)
]
FACE_SIGNS = list(itertools.product((1, -1), repeat=3))


def edge_points(parameters: np.ndarray) -> dict[tuple[int, int, int, int], np.ndarray]:
    """Points on all 12 octahedron edges, in the source's cyclic orientation."""
    x = np.asarray(parameters, dtype=float)
    if x.shape != (12,):
        raise ValueError("expected 12 independent edge parameters")
    if np.any(x <= 0.0) or np.any(x >= 1.0):
        raise ValueError("all edge parameters must lie strictly in (0, 1)")
    result = {}
    for value, (i, j, si, sj) in zip(x, EDGE_KEYS):
        # The source cycles 0->1, 1->2, 2->0. For sorted edge (0,2),
        # convert to the reversed 0->2 coordinate convention.
        fraction = 1.0 - value if (i, j) == (0, 2) else value
        point = np.zeros(3, dtype=float)
        point[i] = (1.0 - fraction) * si / np.sqrt(2.0)
        point[j] = fraction * sj / np.sqrt(2.0)
        result[(i, j, si, sj)] = point
    return result


def all_panel_squared_sides(parameters: np.ndarray) -> np.ndarray:
    points = edge_points(parameters)
    lengths = []
    for sx, sy, sz in FACE_SIGNS:
        a = points[(0, 1, sx, sy)]
        b = points[(1, 2, sy, sz)]
        c = points[(0, 2, sx, sz)]
        lengths.extend((
            float(np.dot(a - b, a - b)),
            float(np.dot(b - c, b - c)),
            float(np.dot(c - a, c - a)),
        ))
    return np.asarray(lengths, dtype=float)


def rigidity_residual(parameters: np.ndarray) -> np.ndarray:
    """23 equations: every squared panel side equals the first side."""
    sides = all_panel_squared_sides(parameters)
    return sides[1:] - sides[0]


def central_jacobian(function, x: np.ndarray, step: float = 1e-6) -> np.ndarray:
    columns = []
    for k in range(len(x)):
        delta = np.zeros_like(x)
        delta[k] = step
        columns.append((function(x + delta) - function(x - delta)) / (2.0 * step))
    return np.column_stack(columns)


def sample_audit(t: float) -> dict:
    parameters = np.full(12, float(t))
    sides = all_panel_squared_sides(parameters)
    J = central_jacobian(rigidity_residual, parameters)
    _, singular_values, vh = np.linalg.svd(J, full_matrices=False)
    tolerance = max(J.shape) * np.finfo(float).eps * singular_values[0] * 1000.0
    rank = int(np.sum(singular_values > tolerance))
    nullity = int(J.shape[1] - rank)
    null_vector = vh[-1].copy()
    if float(np.sum(null_vector)) < 0.0:
        null_vector *= -1.0
    null_vector /= np.linalg.norm(null_vector)
    uniform = np.ones(12, dtype=float) / np.sqrt(12.0)
    return {
        "t": float(t),
        "constraint_jacobian_shape": list(J.shape),
        "rank_tolerance": float(tolerance),
        "rank": rank,
        "nullity": nullity,
        "singular_values": singular_values.tolist(),
        "smallest_nonzero_singular_value": float(singular_values[rank - 1]),
        "largest_null_singular_value": float(singular_values[rank]) if rank < 12 else 0.0,
        "max_panel_side_equality_residual": float(np.max(np.abs(sides - sides[0]))),
        "common_unscaled_panel_side": float(np.sqrt(sides[0])),
        "null_vector": null_vector.tolist(),
        "null_vector_distance_from_uniform": float(np.linalg.norm(null_vector - uniform)),
        "uniform_branch_tangent_constraint_residual": float(
            np.linalg.norm(J @ uniform) / max(np.linalg.norm(J), 1e-30)
        ),
        "one_uniform_tangent_only": bool(
            rank == 11 and nullity == 1
            and np.linalg.norm(null_vector - uniform) < 2e-6
        ),
    }


def audit() -> dict:
    samples = [sample_audit(t) for t in (0.25, (3.0 - np.sqrt(5.0)) / 2.0,
                                         0.5, (np.sqrt(5.0) - 1.0) / 2.0, 0.75)]
    passed = all(x["one_uniform_tangent_only"] for x in samples)
    return {
        "status": "PASS" if passed else "FAIL",
        "model": "Stachel octahedral M_O edge-split ansatz",
        "independent_edge_parameters": 12,
        "rigid_panel_constraints": (
            "Equality of all 24 squared sides of the eight triangular panels; "
            "23 independent scalar equalities after eliminating the common "
            "side-length scale, which is normalized in the source construction."
        ),
        "sample_parameters": [x["t"] for x in samples],
        "samples": samples,
        "interpretation": (
            "At each sampled symmetric configuration, the 23x12 constraint "
            "Jacobian has rank 11 and a one-dimensional kernel. The kernel is "
            "the uniform variation of all 12 edge split parameters, matching "
            "the single Stachel branch parameter. No independent asymmetric "
            "edge-split tangent survives the rigid-equilateral-panel constraints "
            "within this 12-parameter ansatz."
        ),
        "epistemic_status": (
            "NUMERICALLY_VERIFIED_LOCAL_RIGID_PANEL_CONSTRAINT_RANK_ON_SAMPLED "
            "SYMMETRIC_CONFIGURATIONS; ONE_UNIFORM_TANGENT_IN_EDGE_SPLIT_ANSATZ; "
            "NOT_A_GLOBAL_MOBILITY_PROOF_OR_FULL_JOINT_CLOSURE_THEOREM"
        ),
        "limitations": (
            "The ansatz allows only the 12 octahedral-edge split parameters and "
            "uses the Stachel incidence pattern. It does not span arbitrary body "
            "poses, flexes outside this ansatz, alternate assemblies, or external "
            "actuator controls. The finite-difference Jacobian is numerical. "
            "The full 20-body/24-hinge Jacobian remains a separate audit."
        ),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--t", type=float, default=None)
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()
    report = audit() if args.t is None else sample_audit(args.t)
    rendered = json.dumps(report, indent=2)
    if args.output:
        args.output.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)
    if report["status"] == "FAIL":
        raise SystemExit("independent edge-parameter rigidity audit failed")


if __name__ == "__main__":
    main()

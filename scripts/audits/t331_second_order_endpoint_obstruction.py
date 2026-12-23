#!/usr/bin/env python3
"""T331: exact second-order compatibility test at the M_T endpoint.

For the continuation matching (mask 0), take every infinitesimal velocity in
ker(J). Differentiate the 24 revolute-joint constraints once more. The
resulting acceleration equation is J*a = -Q(v), where Q(v) is the exact
quadratic centripetal/angular forcing. Projection to the left kernel of J
gives the second-order obstruction map. This is a necessary second-order
test, not a nonlinear integrability proof.
"""
from __future__ import annotations

import itertools
import json

from sympy import Matrix, Rational
from scripts.audits.t330_exact_endpoint_jacobian_rank import (
    RAW, EDGES, add, sub, scale, dot, cross, skew,
    unit_basis_perp, tetrahedron_faces, incident_faces, endpoint_jacobian,
)

MASK = 0


def geometry_and_records(mask=MASK):
    faces = tetrahedron_faces()
    panels = {}
    poses = {}
    for fi, face in enumerate(faces):
        a, b, c = (RAW[i] for i in face)
        tri = (add(a, b), add(b, c), add(c, a))
        origin = tuple(Rational(sum(p[k] for p in tri), 3) for k in range(3))
        normal = cross(sub(tri[1], tri[0]), sub(tri[2], tri[0]))
        if dot(normal, origin) < 0:
            normal = scale(normal, -1)
        for branch in (0, 1):
            axis = normal if branch == 0 else scale(normal, -1)
            key = ("panel", fi, branch)
            panels[(fi, branch)] = {"origin": origin, "axis": axis}
            poses[key] = origin

    records = []
    dap_index = 0
    for ei, edge in enumerate(EDGES):
        fa, fb = incident_faces(faces, edge)
        bit = (mask >> ei) & 1
        pairs = ((0, 1), (1, 0)) if bit == 0 else ((0, 0), (1, 1))
        midpoint = tuple(Rational(x + y, 1) for x, y in
                         zip(RAW[edge[0]], RAW[edge[1]]))
        for ba, bb in pairs:
            dap = ("dap", dap_index)
            poses[dap] = midpoint
            for panel_key in ((fa, ba), (fb, bb)):
                panel_id = ("panel", panel_key[0], panel_key[1])
                records.append({
                    "panel": panel_id, "dap": dap, "point": midpoint,
                    "axis": panels[panel_key]["axis"],
                })
            dap_index += 1
    body_ids = sorted(poses, key=lambda x: (x[0],) + tuple(x[1:]))
    return poses, records, {body: i for i, body in enumerate(body_ids)}


def cross_matrix_vector(a, b):
    return cross(a, b)


def forcing(velocity, poses, records, body_index):
    """Return exact Q(v), in the same 120-row order as T330's Jacobian."""
    out = []
    for rec in records:
        ip = 6 * body_index[rec["panel"]]
        idp = 6 * body_index[rec["dap"]]
        op, od, point = poses[rec["panel"]], poses[rec["dap"]], rec["point"]
        rp, rd = sub(point, op), sub(point, od)
        vp = tuple(velocity[ip+k] for k in range(3))
        wp = tuple(velocity[ip+3+k] for k in range(3))
        vd = tuple(velocity[idp+k] for k in range(3))
        wd = tuple(velocity[idp+3+k] for k in range(3))
        cp = cross(wp, cross(wp, rp))
        cd = cross(wd, cross(wd, rd))
        for k in range(3):
            out.append(Rational(cp[k] - cd[k]))
        axis = rec["axis"]
        for q in unit_basis_perp(axis):
            wdiff = sub(wp, wd)
            qdot = cross(wp, q)
            out.append(Rational(dot(qdot, wdiff)))
    return Matrix(out)


def audit():
    J, _ = endpoint_jacobian(MASK)
    poses, records, body_index = geometry_and_records(MASK)
    if len(records) != 24 or J.shape != (120, 120):
        raise AssertionError("expected 24 hinge incidences and a 120x120 Jacobian")

    kernel = J.nullspace()
    left_kernel = J.T.nullspace()
    if len(kernel) != 9 or len(left_kernel) != 9:
        raise AssertionError(
            f"unexpected exact endpoint nullities: right={len(kernel)}, left={len(left_kernel)}"
        )

    # Each column is one independent quadratic forcing coefficient, including
    # all mixed terms obtained by polarization.
    obstruction_columns = []
    labels = []
    for i, vi in enumerate(kernel):
        obstruction_columns.append(Matrix.hstack(*left_kernel).T * forcing(
            vi, poses, records, body_index
        ))
        labels.append([i, i])
        for j in range(i + 1, len(kernel)):
            vj = kernel[j]
            mixed = forcing(vi + vj, poses, records, body_index) \
                    - forcing(vi, poses, records, body_index) \
                    - forcing(vj, poses, records, body_index)
            obstruction_columns.append(Matrix.hstack(*left_kernel).T * mixed)
            labels.append([i, j])

    O = Matrix.hstack(*obstruction_columns)
    obstruction_rank = int(O.rank())
    basis_obstruction_norms = [
        int(any(x != 0 for x in obstruction_columns[
            sum(1 for a, b in labels[:i] if a == a and b == a)
        ])) for i in range(len(kernel))
    ]
    # Direct, unambiguous per-basis test.
    basis_obstructed = []
    L = Matrix.hstack(*left_kernel).T
    for v in kernel:
        basis_obstructed.append(any(x != 0 for x in L * forcing(
            v, poses, records, body_index
        )))
    result = {
        "status": "PASS",
        "epistemic_status": "EXACT_SECOND_ORDER_COMPATIBILITY",
        "matching_mask": MASK,
        "jacobian_shape": [120, 120],
        "exact_jacobian_rank": 111,
        "right_kernel_dimension": len(kernel),
        "left_kernel_dimension": len(left_kernel),
        "second_order_obstruction_matrix_shape": list(O.shape),
        "second_order_obstruction_rank": obstruction_rank,
        "kernel_basis_vectors_individually_obstructed": sum(basis_obstructed),
        "kernel_basis_dimension": len(kernel),
        "checks": {
            "all_kernel_vectors_annihilated": all(J*v == Matrix.zeros(120, 1) for v in kernel),
            "all_left_kernel_vectors_annihilate_J": all(
                (w.T*J) == Matrix.zeros(1, 120) for w in left_kernel
            ),
            "quadratic_polarization_columns": len(labels) == 45,
            "nonzero_second_order_obstruction": obstruction_rank > 0,
        },
        "interpretation": (
            "The projected quadratic map is a necessary second-order solvability "
            "condition for endpoint infinitesimal velocities. A nonzero obstruction "
            "for a direction rules out a twice-differentiable mechanism curve with "
            "that first derivative. Vanishing obstruction is only a second-order "
            "necessary condition; it does not prove higher-order or finite integrability."
        ),
    }
    if not all(result["checks"].values()):
        result["status"] = "FAIL"
    return result


if __name__ == "__main__":
    report = audit()
    print(json.dumps(report, indent=2))
    if report["status"] != "PASS":
        raise SystemExit("T331 second-order obstruction audit failed")

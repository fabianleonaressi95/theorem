#!/usr/bin/env python3
"""T330: exact rational ranks of the 64 singular M_T endpoint Jacobians.

The endpoint coordinates and hinge constraints are rescaled so every entry
of the 120x120 Jacobian is rational. Exact ranks are computed over QQ for one
representative of each S4 orbit, then transported to all 64 assignments by
the tetrahedral relabelling symmetry.

This is an exact algebraic rank certificate for the ideal endpoint model
defined in T329. It is not a nonlinear integrability or finite-motion proof.
"""
from __future__ import annotations

import collections
import itertools
import json

from sympy import Matrix, Rational
from sympy.polys.domains import QQ
from sympy.polys.matrices import DomainMatrix

VERTICES = tuple(range(4))
EDGES = tuple(itertools.combinations(VERTICES, 2))
PERMUTATIONS = tuple(itertools.permutations(VERTICES))
EDGE_INDEX = {edge: i for i, edge in enumerate(EDGES)}
RAW = (
    (1, 1, 1),
    (1, -1, -1),
    (-1, 1, -1),
    (-1, -1, 1),
)


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def scale(a, k):
    return tuple(k * x for x in a)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def cross(a, b):
    x1, y1, z1 = a
    x2, y2, z2 = b
    return (y1*z2-z1*y2, z1*x2-x1*z2, x1*y2-y1*x2)


def skew(v):
    x, y, z = v
    return (
        (0, -z, y),
        (z, 0, -x),
        (-y, x, 0),
    )


def unit_basis_perp(axis):
    """Two independent exact integer vectors spanning axis-perp."""
    reference = (1, 0, 0) if abs(axis[0]) < max(abs(x) for x in axis) else (0, 1, 0)
    q1 = cross(axis, reference)
    q2 = cross(axis, q1)
    if dot(q1, q1) == 0 or dot(q2, q2) == 0:
        raise AssertionError("failed to construct perpendicular basis")
    return q1, q2


def tetrahedron_faces():
    faces = []
    for face0 in itertools.combinations(VERTICES, 3):
        face = tuple(face0)
        # sqrt(2)-scaled endpoint panel vertices are pairwise sums of RAW
        # tetrahedron vertices; the common positive scale does not affect
        # orientation or the normal line.
        a, b, c = (RAW[i] for i in face)
        tri = (add(a, b), add(b, c), add(c, a))
        normal = cross(sub(tri[1], tri[0]), sub(tri[2], tri[0]))
        centroid = tuple(Rational(sum(p[k] for p in tri), 3) for k in range(3))
        if dot(normal, centroid) < 0:
            normal = scale(normal, -1)
        faces.append(face)
    return tuple(faces)


def incident_faces(faces, edge):
    found = [i for i, face in enumerate(faces) if set(edge) <= set(face)]
    if len(found) != 2:
        raise AssertionError("each tetrahedron edge must have two incident faces")
    return found


def act(mask, permutation):
    image = 0
    for i, (a, b) in enumerate(EDGES):
        if (mask >> i) & 1:
            edge_image = tuple(sorted((permutation[a], permutation[b])))
            image |= 1 << EDGE_INDEX[edge_image]
    return image


def s4_orbits():
    unseen = set(range(64))
    records = []
    while unseen:
        representative = min(unseen)
        members = frozenset(act(representative, p) for p in PERMUTATIONS)
        if not members <= unseen:
            raise AssertionError("S4 orbit partition overlap")
        unseen.difference_update(members)
        records.append({
            "representative": representative,
            "members": sorted(members),
            "size": len(members),
        })
    return records


def endpoint_jacobian(mask):
    """Return exact QQ Jacobian and exact six-dimensional SE(3) mode matrix.

    Coordinates are multiplied by sqrt(2), and angular twist coordinates are
    divided by sqrt(2). This invertible column rescaling removes all radicals.
    Each panel axis is represented by an unnormalised integer normal. The two
    angular rows use any exact basis of its perpendicular plane.
    """
    faces = tetrahedron_faces()
    panels = {}
    for fi, face in enumerate(faces):
        a, b, c = (RAW[i] for i in face)
        tri = (add(a, b), add(b, c), add(c, a))
        origin = tuple(Rational(sum(p[k] for p in tri), 3) for k in range(3))
        normal = cross(sub(tri[1], tri[0]), sub(tri[2], tri[0]))
        if dot(normal, origin) < 0:
            normal = scale(normal, -1)
        for branch in (0, 1):
            axis = normal if branch == 0 else scale(normal, -1)
            panels[(fi, branch)] = {"origin": origin, "axis": axis}

    poses = {}
    for (fi, branch), panel in panels.items():
        poses[("panel", fi, branch)] = panel["origin"]

    records = []
    dap_index = 0
    for edge_index, edge in enumerate(EDGES):
        face_a, face_b = incident_faces(faces, edge)
        bit = (mask >> edge_index) & 1
        branch_pairs = ((0, 1), (1, 0)) if bit == 0 else ((0, 0), (1, 1))
        midpoint = tuple(Rational(x + y, 1) for x, y in
                         zip(RAW[edge[0]], RAW[edge[1]]))
        for branch_a, branch_b in branch_pairs:
            dap_id = ("dap", dap_index)
            poses[dap_id] = midpoint
            for panel_key in ((face_a, branch_a), (face_b, branch_b)):
                panel_id = ("panel", panel_key[0], panel_key[1])
                records.append({
                    "panel_id": panel_id,
                    "dap_id": dap_id,
                    "point": midpoint,
                    "axis": panels[panel_key]["axis"],
                })
            dap_index += 1

    body_ids = sorted(poses, key=lambda x: (x[0],) + tuple(x[1:]))
    body_index = {body: i for i, body in enumerate(body_ids)}
    rows = []

    for rec in records:
        panel_id, dap_id = rec["panel_id"], rec["dap_id"]
        op, od, point = poses[panel_id], poses[dap_id], rec["point"]
        rp, rd = sub(point, op), sub(point, od)
        axis = rec["axis"]
        q1, q2 = unit_basis_perp(axis)
        ip, idap = 6 * body_index[panel_id], 6 * body_index[dap_id]

        # Three point-coincidence equations. In scaled twist coordinates:
        # v_p - [r_p] w_p - v_d + [r_d] w_d = 0.
        for coordinate in range(3):
            row = [Rational(0) for _ in range(120)]
            row[ip + coordinate] = Rational(1)
            row[idap + coordinate] = Rational(-1)
            for j in range(3):
                row[ip + 3 + j] = Rational(-skew(rp)[coordinate][j])
                row[idap + 3 + j] = Rational(skew(rd)[coordinate][j])
            rows.append(row)

        # Two relative-angular-velocity equations perpendicular to the hinge
        # axis. Their nonzero scalar row factors are irrelevant to rank.
        for q in (q1, q2):
            row = [Rational(0) for _ in range(120)]
            for j in range(3):
                row[ip + 3 + j] = Rational(q[j])
                row[idap + 3 + j] = Rational(-q[j])
            rows.append(row)

    if len(poses) != 20 or len(records) != 24 or len(rows) != 120:
        raise AssertionError("20-body / 24-joint / 120-row endpoint count failed")

    J = Matrix(rows)
    G = Matrix.zeros(120, 6)
    for i, body_id in enumerate(body_ids):
        origin = poses[body_id]
        for k in range(3):
            G[6*i+k, k] = 1
            G[6*i+3+k, 3+k] = 1
        so = skew(origin)
        for r in range(3):
            for c in range(3):
                G[6*i+r, 3+c] = -so[r][c]

    return J, G


def exact_rank(matrix):
    dm = DomainMatrix.from_Matrix(matrix).convert_to(QQ)
    return int(dm.rank())


def audit():
    orbit_records = s4_orbits()
    if len(orbit_records) != 11 or sum(x["size"] for x in orbit_records) != 64:
        raise AssertionError("unexpected S4 orbit classification")

    rank_by_mask = {}
    representative_reports = []
    for orbit in orbit_records:
        representative = orbit["representative"]
        J, G = endpoint_jacobian(representative)
        rank = exact_rank(J)
        global_rank = exact_rank(G)
        if global_rank != 6:
            raise AssertionError("global SE(3) mode matrix must have rank six")
        if J * G != Matrix.zeros(120, 6):
            raise AssertionError("exact Jacobian does not annihilate global SE(3)")
        quotient_nullity = 114 - rank
        report = {
            "representative_mask": representative,
            "orbit_size": orbit["size"],
            "orbit_masks": orbit["members"],
            "exact_rank_over_QQ": rank,
            "exact_full_nullity": 120 - rank,
            "exact_quotient_nullity": quotient_nullity,
            "global_se3_rank": global_rank,
        }
        representative_reports.append(report)
        for member in orbit["members"]:
            rank_by_mask[member] = rank

    if set(rank_by_mask) != set(range(64)):
        raise AssertionError("exact ranks do not cover all 64 assignments")

    rank_hist = dict(sorted(collections.Counter(rank_by_mask.values()).items()))
    quotient_hist = dict(sorted(
        collections.Counter(114 - rank for rank in rank_by_mask.values()).items()
    ))
    result = {
        "status": "PASS",
        "epistemic_status": "EXACT_CERTIFICATE",
        "field": "QQ",
        "model": "T329 ideal endpoint 20-body / 24-revolute incidence model",
        "matrix_shape": [120, 120],
        "assignments": 64,
        "symmetry_reduction": {
            "group": "S4",
            "group_order": 24,
            "orbit_count": len(orbit_records),
            "orbit_sizes": [x["size"] for x in orbit_records],
            "rank_computed_on_representatives_only": True,
        },
        "exact_rank_histogram": rank_hist,
        "exact_quotient_nullity_histogram": quotient_hist,
        "representatives": representative_reports,
        "checks": {
            "all_64_assignments_covered": len(rank_by_mask) == 64,
            "all_representative_global_se3_spaces_have_rank_6": all(
                x["global_se3_rank"] == 6 for x in representative_reports
            ),
            "all_representative_jacobians_annihilate_global_se3": True,
            "all_ranks_match_T329_numerical_histogram": rank_hist == {
                108: 8, 111: 8, 112: 48
            },
        },
        "interpretation": (
            "The exact rational ranks certify the infinitesimal nullities of the "
            "specified ideal endpoint constraint matrices. The S4 orbit reduction "
            "transports representative ranks to all 64 edge-pairing assignments. "
            "This does not prove nonlinear integrability of the extra kernel modes, "
            "realizability of every pairing as a finite mechanism, or a finite "
            "M_T-to-M_O path."
        ),
    }
    if not all(result["checks"].values()):
        result["status"] = "FAIL"
    return result


if __name__ == "__main__":
    report = audit()
    print(json.dumps(report, indent=2))
    if report["status"] != "PASS":
        raise SystemExit("T330 exact endpoint rank certificate failed")

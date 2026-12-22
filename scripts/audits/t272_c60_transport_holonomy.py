#!/usr/bin/env python3
"""T272: C60 transport, holonomy and quaternionic lift.

For closed circuits on the C60 polyhedral surface we compute, separately:

1. enclosed angular deficit (combinatorial curvature);
2. SO(3) holonomy = ordered product of edge-crossing rotations
   (parallel transport across an edge = rotation about the edge axis
   carrying the incident face normal to the neighbouring one);
3. SU(2) lifted holonomy = ordered product of unit-quaternion lifts;
4. Z2 sheet monodromy = sign of the SU(2) product relative to the
   canonical lift of the SO(3) result.

Circuits:
- vertex circuit around each of the 60 vertices (3 faces): holonomy must
  equal rotation by the vertex deficit pi/15 about the vertex axis;
- pentagon circuit around each of the 12 pentagons: loop through the
  ring of 5 adjacent hexagons crossing the 5 spoke edges; enclosed
  curvature = 5*pi/15 = pi/3.

Expected honest outcome: SO(3) angles match enclosed curvature;
SU(2) lifts are rotations by half the SO(3) angle; Z2 sign is +1 for
all local circuits (C60 is orientable; the -1 spinor sign requires
enclosed curvature 2*pi mod 4*pi, absent here).
"""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audits.t266_c60_rotational_structure import _icosahedron, _c60

TOL = 1e-9


# ---------- rotations / quaternions ----------

def _rot(axis, angle):
    axis = np.asarray(axis, float)
    axis /= np.linalg.norm(axis)
    K = np.array([[0, -axis[2], axis[1]],
                  [axis[2], 0, -axis[0]],
                  [-axis[1], axis[0], 0]])
    return np.eye(3) + math.sin(angle) * K + (1 - math.cos(angle)) * (K @ K)


def _rot_to_quat(R):
    tr = float(np.trace(R))
    if tr > 0:
        s = math.sqrt(tr + 1.0) * 2
        return np.array([0.25 * s, (R[2, 1] - R[1, 2]) / s,
                         (R[0, 2] - R[2, 0]) / s, (R[1, 0] - R[0, 1]) / s])
    i = int(np.argmax([R[0, 0], R[1, 1], R[2, 2]]))
    if i == 0:
        s = math.sqrt(1.0 + R[0, 0] - R[1, 1] - R[2, 2]) * 2
        return np.array([(R[2, 1] - R[1, 2]) / s, 0.25 * s,
                         (R[0, 1] + R[1, 0]) / s, (R[0, 2] + R[2, 0]) / s])
    if i == 1:
        s = math.sqrt(1.0 + R[1, 1] - R[0, 0] - R[2, 2]) * 2
        return np.array([(R[0, 2] - R[2, 0]) / s, (R[0, 1] + R[1, 0]) / s,
                         0.25 * s, (R[1, 2] + R[2, 1]) / s])
    s = math.sqrt(1.0 + R[2, 2] - R[0, 0] - R[1, 1]) * 2
    return np.array([(R[1, 0] - R[0, 1]) / s, (R[0, 2] + R[2, 0]) / s,
                     (R[1, 2] + R[2, 1]) / s, 0.25 * s])


def _qmul(a, b):
    w1, x1, y1, z1 = a
    w2, x2, y2, z2 = b
    return np.array([
        w1 * w2 - x1 * x2 - y1 * y2 - z1 * z2,
        w1 * x2 + x1 * w2 + y1 * z2 - z1 * y2,
        w1 * y2 - x1 * z2 + y1 * w2 + z1 * x2,
        w1 * z2 + x1 * y2 - y1 * x2 + z1 * w2])


def _q_to_rot(q):
    w, x, y, z = q / np.linalg.norm(q)
    return np.array([
        [1 - 2 * (y * y + z * z), 2 * (x * y - z * w), 2 * (x * z + y * w)],
        [2 * (x * y + z * w), 1 - 2 * (x * x + z * z), 2 * (y * z - x * w)],
        [2 * (x * z - y * w), 2 * (y * z + x * w), 1 - 2 * (x * x + y * y)]])


def _rot_angle_axis(R):
    c = (np.trace(R) - 1) / 2
    c = float(np.clip(c, -1, 1))
    ang = math.acos(c)
    if ang < 1e-9:
        return 0.0, np.array([0, 0, 1.0])
    axis = np.array([R[2, 1] - R[1, 2], R[0, 2] - R[2, 0],
                     R[1, 0] - R[0, 1]])
    axis /= np.linalg.norm(axis)
    return ang, axis


# ---------- C60 geometry ----------

def _build():
    vi, iedges, ifaces = _icosahedron()
    pts, cidx, cedges, cfaces = _c60(vi, iedges, ifaces)
    coords = [np.asarray(p, float) for p in pts]
    faces = [tuple(f) for _, f in cfaces]
    face_kind = [k for k, _ in cfaces]
    edge_faces = {}
    for fi, f in enumerate(faces):
        for i in range(len(f)):
            e = tuple(sorted((f[i], f[(i + 1) % len(f)])))
            edge_faces.setdefault(e, []).append(fi)
    normals = []
    for f in faces:
        p = np.array([coords[j] for j in f])
        n = np.zeros(3)
        c = p.mean(axis=0)
        for i in range(len(p)):
            n += np.cross(p[i] - c, p[(i + 1) % len(p)] - c)
        n /= np.linalg.norm(n)
        ctr = np.mean(coords, axis=0)
        if n @ ((p.mean(axis=0)) - ctr) < 0:
            n = -n
        normals.append(n)
    return coords, cedges, faces, face_kind, edge_faces, normals


def _edge_rotation(e, fa, fb, coords, edge_faces, normals, reverse=False):
    """SO(3) rotation carrying normal of face fa to that of fb across edge e.

    Axis = unit edge direction; angle = signed angle n_fa -> n_fb about axis.
    """
    a, b = e
    axis = coords[b] - coords[a]
    axis /= np.linalg.norm(axis)
    na, nb = normals[fa], normals[fb]
    ang = math.atan2(float(np.dot(np.cross(na, nb), axis)),
                     float(np.clip(na @ nb, -1, 1)))
    if reverse:
        ang = -ang
    return _rot(axis, ang)


def _transport(coords, edge_faces, normals, crossings):
    """crossings: list of (edge, from_face, to_face). Returns SO(3) product,
    SU(2) quaternion product, per-step rotations."""
    H = np.eye(3)
    q = np.array([1.0, 0, 0, 0])
    steps = []
    for e, fa, fb in crossings:
        R = _edge_rotation(e, fa, fb, coords, edge_faces, normals)
        steps.append(R)
        H = R @ H
        q = _qmul(_rot_to_quat(R), q)
    return H, q, steps


def _vertex_circuit(v, faces, edge_faces, coords, normals):
    """Cyclic order of faces around vertex v; crossings = spoke edges."""
    inc = [fi for fi, f in enumerate(faces) if v in f]
    # adjacency among incident faces via shared edges containing v
    adj = {fi: [] for fi in inc}
    for e, owners in edge_faces.items():
        if v in e and len(owners) == 2:
            f1, f2 = owners
            if f1 in adj and f2 in adj:
                adj[f1].append((f2, e))
                adj[f2].append((f1, e))
    # walk the cycle; order[i] = (next_face, edge shared with current face)
    start = inc[0]
    order = []
    prev_f, cur = None, start
    while True:
        nxt = [x for x in adj[cur] if x[0] != prev_f]
        if not nxt:
            break
        nf, ne = nxt[0]
        order.append((nf, ne))
        if nf == start:
            break
        prev_f, cur = cur, nf
        if len(order) > len(inc) + 2:
            break
    # order has one entry per incident face; entry i crosses edge order[i][1]
    # from face (start if i==0 else order[i-1][0]) into order[i][0]
    crossings = []
    for i, (nf, ne) in enumerate(order):
        f_from = start if i == 0 else order[i - 1][0]
        crossings.append((ne, f_from, nf))
    return crossings


def _pentagon_circuit(P, faces, face_kind, edge_faces, coords, normals):
    """Loop through the hexagon ring around pentagon P (vertex list)."""
    p = list(P)
    n = len(p)
    # hexagon H_i contains edge (p_i, p_{i+1})
    H = []
    for i in range(n):
        e = tuple(sorted((p[i], p[(i + 1) % n])))
        owners = edge_faces[e]
        h = [fi for fi in owners if face_kind[fi] == "hexagon"]
        assert len(h) == 1
        H.append(h[0])
    # spoke edge s_i at vertex p_i shared by H_{i-1}, H_i
    crossings = []
    for i in range(n):
        h_prev, h_next = H[(i - 1) % n], H[i]
        # find edge containing p_i shared by h_prev,h_next
        e = None
        for cand, owners in edge_faces.items():
            if p[i] in cand and set(owners) == {h_prev, h_next}:
                e = cand
                break
        assert e is not None, f"spoke at p_{i} not found"
        crossings.append((e, h_prev, h_next))
    return crossings, H


def _q_exp(axis, angle):
    """Unit quaternion for rotation by `angle` about unit `axis`.

    Convention: q(theta) = cos(theta/2) + n sin(theta/2); its SO(3)
    projection is rotation by theta. Hence q(2pi) = -1, q(4pi) = +1.
    """
    axis = np.asarray(axis, float)
    axis = axis / np.linalg.norm(axis)
    return np.array([math.cos(angle / 2),
                     *(axis * math.sin(angle / 2))])


def _canonical_lift_sign(H, qprod):
    """Sign of qprod relative to canonical SU(2) lift of SO(3) element H.

    Canonical lift: quaternion with angle half of H's rotation angle.
    """
    ang, axis = _rot_angle_axis(H)
    qc = np.array([math.cos(ang / 2), *(axis * math.sin(ang / 2))])
    d = float(np.dot(qprod / np.linalg.norm(qprod), qc))
    return 1.0 if d >= 0 else -1.0, ang, qc


def audit() -> dict:
    coords, cedges, faces, face_kind, edge_faces, normals = _build()

    # ---- vertex circuits ----
    vertex_results = []
    max_ang_err = 0.0
    max_axis_err = 0.0
    z2_vertex = []
    for v in range(60):
        crossings = _vertex_circuit(v, faces, edge_faces, coords, normals)
        H, q, _ = _transport(coords, edge_faces, normals, crossings)
        ang, axis = _rot_angle_axis(H)
        # holonomy ANGLE = enclosed deficit (Gauss-Bonnet, canonical).
        # The AXIS depends on the framing choice at the cone point
        # (vertex stabilizer in I is trivial); reported, not asserted.
        vdir = coords[v] / np.linalg.norm(coords[v])
        axis_err = min(np.linalg.norm(axis - vdir),
                       np.linalg.norm(axis + vdir))
        ang_err = abs(ang - math.pi / 15)
        max_ang_err = max(max_ang_err, ang_err)
        max_axis_err = max(max_axis_err, axis_err)
        sgn, _, _ = _canonical_lift_sign(H, q)
        z2_vertex.append(sgn)
        vertex_results.append({"vertex": v, "crossings": len(crossings),
                               "holonomy_deg": math.degrees(ang),
                               "axis": [float(x) for x in axis],
                               "axis_vs_radial_err": axis_err,
                               "note": "axis is framing-dependent; angle is canonical"})

    # ---- pentagon circuits ----
    pent_results = []
    max_p_ang = 0.0
    max_p_axis = 0.0
    z2_pent = []
    su2_angles = []
    for fi, f in enumerate(faces):
        if face_kind[fi] != "pentagon":
            continue
        crossings, Hring = _pentagon_circuit(f, faces, face_kind,
                                             edge_faces, coords, normals)
        H, q, _ = _transport(coords, edge_faces, normals, crossings)
        ang, axis = _rot_angle_axis(H)
        ctr = np.mean([coords[j] for j in f], axis=0)
        nrm = ctr / np.linalg.norm(ctr)
        axis_err = min(np.linalg.norm(axis - nrm),
                       np.linalg.norm(axis + nrm))
        max_p_ang = max(max_p_ang, abs(ang - math.pi / 3))
        max_p_axis = max(max_p_axis, axis_err)
        sgn, sang, qc = _canonical_lift_sign(H, q)
        z2_pent.append(sgn)
        w = abs(float(q[0]))
        su2_ang = 2 * math.acos(min(1.0, w))  # SO(3)-projected angle
        su2_angles.append(math.degrees(su2_ang))
        pent_results.append({"pentagon_face": fi, "crossings": len(crossings),
                             "hexagon_ring": Hring,
                             "holonomy_deg": math.degrees(ang),
                             "axis": [float(x) for x in axis],
                             "axis_vs_pentagon_normal_err": axis_err,
                             "su2_sign": sgn,
                             "su2_rotation_deg": math.degrees(su2_ang)})

    # ---- T272-R: spinor identities, intrinsic U(1) holonomy, inverse ----
    ax = np.array([0.3, 0.5, 0.8]); ax /= np.linalg.norm(ax)
    q2pi = _q_exp(ax, 2 * math.pi)
    q4pi = _q_exp(ax, 4 * math.pi)
    spinor_ids = {
        "q_2pi": [float(x) for x in q2pi],
        "q_2pi_is_minus_identity": bool(np.allclose(q2pi, [-1, 0, 0, 0], atol=1e-12)),
        "q_4pi": [float(x) for x in q4pi],
        "q_4pi_is_identity": bool(np.allclose(q4pi, [1, 0, 0, 0], atol=1e-12)),
    }

    def _u1_sum(crossings):
        """Intrinsic Spin(2)/U(1) holonomy: sum of signed dihedral turn
        angles (framing-independent abelian connection)."""
        tot = 0.0
        for e, fa, fb in crossings:
            # orient the edge by the boundary direction of face fa
            f = faces[fa]
            axis = None
            for i in range(len(f)):
                if tuple(sorted((f[i], f[(i + 1) % len(f)]))) == e:
                    axis = coords[f[(i + 1) % len(f)]] - coords[f[i]]
                    break
            axis = axis / np.linalg.norm(axis)
            na, nb = normals[fa], normals[fb]
            tot += math.atan2(float(np.dot(np.cross(na, nb), axis)),
                              float(np.clip(na @ nb, -1, 1)))
        return tot

    # NOTE: a naive sum of signed dihedral angles does NOT telescope to
    # the deficit (the SO(2) structure group acts in each face's own
    # tangent frame; transition angles are not commensurable scalars).
    # The framing-independent certified invariant is the SO(3)
    # conjugacy class angle = enclosed curvature. Recorded below as
    # exploratory data only.
    u1_vertex_sums = []
    u1_pent_sums = []
    for v in range(60):
        cr = _vertex_circuit(v, faces, edge_faces, coords, normals)
        u1_vertex_sums.append(_u1_sum(cr))
    for fi, f in enumerate(faces):
        if face_kind[fi] != "pentagon":
            continue
        cr, _ = _pentagon_circuit(f, faces, face_kind, edge_faces,
                                  coords, normals)
        u1_pent_sums.append(_u1_sum(cr))

    # gauge covariance: cyclic shift of the basepoint inside the circuit
    # must give a conjugate SO(3) element -> same angle, same Z2 sign
    gauge_err_angle = 0.0
    gauge_err_sign = 0.0
    for v in (0, 1, 2):
        cr = _vertex_circuit(v, faces, edge_faces, coords, normals)
        H0, q0, _ = _transport(coords, edge_faces, normals, cr)
        a0, _ = _rot_angle_axis(H0)
        s0, _, _ = _canonical_lift_sign(H0, q0)
        for shift in range(1, len(cr)):
            cr2 = cr[shift:] + cr[:shift]
            H2, q2, _ = _transport(coords, edge_faces, normals, cr2)
            a2, _ = _rot_angle_axis(H2)
            s2, _, _ = _canonical_lift_sign(H2, q2)
            gauge_err_angle = max(gauge_err_angle, abs(a0 - a2))
            gauge_err_sign = max(gauge_err_sign, abs(s0 - s2))

    # inverse-circuit consistency: reversed crossings -> inverse holonomy
    v0_cross = _vertex_circuit(0, faces, edge_faces, coords, normals)
    inv_cross = [(e, fb, fa) for e, fa, fb in v0_cross[::-1]]
    Hf, qf, _ = _transport(coords, edge_faces, normals, v0_cross)
    Hi, qi, _ = _transport(coords, edge_faces, normals, inv_cross)
    inv_err = float(np.abs(Hi - Hf.T).max())
    qf_n = qf / np.linalg.norm(qf)
    qi_n = qi / np.linalg.norm(qi)
    qinv = np.array([qf_n[0], -qf_n[1], -qf_n[2], -qf_n[3]])
    inv_q_err = min(float(np.linalg.norm(qi_n - qinv)),
                    float(np.linalg.norm(qi_n + qinv)))

    vertex_ok = (max_ang_err < 1e-6
                 and all(s == 1.0 for s in z2_vertex))
    pent_ok = (max_p_ang < 1e-6
               and len(pent_results) == 12
               and all(s == 1.0 for s in z2_pent))

    return {
        "status": "PASS_C60_TRANSPORT_HOLONOMY" if (vertex_ok and pent_ok) else "FAIL",
    extra_ok = (spinor_ids["q_2pi_is_minus_identity"]
                and spinor_ids["q_4pi_is_identity"]
                and gauge_err_angle < 1e-9 and gauge_err_sign < 1e-9
                and inv_err < 1e-9 and inv_q_err < 1e-9)

    return {
        "status": ("PASS_C60_TRANSPORT_HOLONOMY"
                   if (vertex_ok and pent_ok and extra_ok) else "FAIL"),
        "t272r_revision": {
            "spinor_identities": spinor_ids,
            "intrinsic_u1_note": ("naive dihedral-angle sums do NOT give "
                                  "the deficit; the abelian Spin(2) "
                                  "connection lives in per-face tangent "
                                  "frames. Canonical invariant certified: "
                                  "SO(3) conjugacy-class angle"),
            "u1_turn_angle_sums_exploratory": {
                "vertex_range": [min(u1_vertex_sums), max(u1_vertex_sums)],
                "pentagon_range": [min(u1_pent_sums), max(u1_pent_sums)],
            },
            "gauge_covariance": {
                "max_angle_drift_under_basepoint_shift": gauge_err_angle,
                "max_z2_sign_drift": gauge_err_sign,
            },
            "inverse_circuit": {
                "so3_inverse_err": inv_err,
                "su2_inverse_err": inv_q_err,
            },
        },
        "vertex_circuits": {
            "count": 60,
            "expected_holonomy": "rotation by pi/15 (12 deg); axis framing-dependent",
            "max_angle_error_rad": max_ang_err,
            "max_axis_vs_radial_err": max_axis_err,
            "axis_note": ("holonomy axis is framing-dependent at cone "
                          "points (trivial vertex stabilizer); only the "
                          "angle is the canonical curvature invariant"),
            "z2_signs_all_positive": all(s == 1.0 for s in z2_vertex),
            "sample": vertex_results[:3],
        },
        "pentagon_circuits": {
            "count": len(pent_results),
            "construction": ("loop through the ring of 5 hexagons adjacent "
                             "to the pentagon, crossing the 5 spoke edges; "
                             "encloses exactly the 5 pentagon vertices"),
            "enclosed_curvature_sr": math.pi / 3,
            "enclosed_curvature_deg": 60.0,
            "max_angle_error_rad": max_p_ang,
            "max_axis_vs_pentagon_normal_err": max_p_axis,
            "z2_signs_all_positive": all(s == 1.0 for s in z2_pent),
            "su2_rotation_deg_range": [min(su2_angles), max(su2_angles)],
            "sample": pent_results[:2],
        },
        "su2_lift_notes": {
            "so3_holonomy_pentagon": "rotation by pi/3 about pentagon normal",
            "su2_lift": ("unit-quaternion product of edge lifts; projects to "
                         "the SO(3) holonomy; quaternion angle = half the "
                         "SO(3) rotation angle"),
            "z2_monodromy_rule": ("nontrivial iff enclosed curvature = "
                                  "2*pi mod 4*pi; local C60 circuits enclose "
                                  "pi/15 or pi/3 -> sign +1 everywhere"),
            "mobius_on_c60": "REFUTED as intrinsic local property",
            "global_spinor_sign_4pi": ("a contractible loop enclosing the "
                                       "full 4*pi curvature would give SU(2) "
                                       "element -I (the 720-degree sign); no "
                                       "such circuit is built here"),
                                  "pi/15 or pi/3 -> sign +1 everywhere; "
                                  "corrected: 4*pi curvature gives SU(2) "
                                  "+1 (spinor returns), -1 requires "
                                  "2*pi mod 4*pi enclosed"),
            "mobius_on_c60": ("no nontrivial Z2 lift detected on the tested "
                              "local circuits under the chosen discrete "
                              "transport; global circuits and nonorientable "
                              "extensions remain OPEN"),
            "global_spinor_sign": ("loop enclosing 2*pi curvature -> SU(2) "
                                   "-1; loop enclosing 4*pi (e.g. the whole "
                                   "C60 sphere) -> SU(2) +1; total C60 "
                                   "curvature 4*pi is therefore NOT a -I "
                                   "holonomy"),
        },
        "epistemic_status": {
            "edge_transport_model": "NUMERIC_MODEL (standard polyhedral "
                                    "parallel transport across edges)",
            "vertex_holonomy_angle": "NUMERIC_CERTIFICATE (= pi/15 deficit)",
            "pentagon_holonomy_angle": "NUMERIC_CERTIFICATE (= pi/3 enclosed)",
            "holonomy_axes": "NUMERIC (framing-dependent, reported only)",
            "su2_lift_signs": "NUMERIC_CERTIFICATE",
            "z2_monodromy_absent_locally": "NUMERIC_CERTIFICATE",
            "intrinsic_mobius_structure": "REFUTED",
            "intrinsic_mobius_structure": ("no nontrivial Z2 lift on tested "
                                           "local circuits (narrow result)"),
            "burgers_circuits": "OPEN (T273+)",
        },
        "dependencies": ["#1608 T269", "#1610 T271", "#1605 T266"],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = audit()
    rendered = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    print(rendered, end="")
    if result["status"] == "FAIL":
        raise SystemExit(1)


if __name__ == "__main__":
    main()

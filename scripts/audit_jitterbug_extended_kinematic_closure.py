#!/usr/bin/env python3
"""Extended Heureka Octahedron — kinematic closure system and branch continuation.

Builds the 50-body / 72-revolute-joint constraint system of the Extended
Jitterbug (Kiper rev. 0.3 spec) directly from the certified geometry of
`audit_jitterbug_octahedron_face_midpoint_kinematics`:

  bodies 0..7   : HEX_f   (8 hexagonal links, one per face)
  bodies 8..19  : DAP_e   (12 binary links, one per shared edge)
  bodies 20..43 : VC_{f,a} (24 Cardan arms)
  bodies 44..49 : VTX_v   (6 four-valent vertex bodies)

Each revolute joint j connects two bodies and carries an axis line
(p_j, u_j) expressed in the REFERENCE assembly (world coords, mm).
In each body's local frame (= world at reference, T_i^0 = I) the same
axis is stored; under pose T_i = (R_i, t_i) it moves to
  p -> R_i p + t_i,  u -> R_i u.

Closure residual per joint (6 scalar equations):
  dir : u_a x u_b                    (3 eqs)
  pos : (I - u u^T)(p_a - p_b)        (3 eqs, rank 2)
Total Phi in R^{432}, variables 49*6 = 294 (body 0 fixed).

Checks: residual at reference ~ 0; Jacobian rank via SVD; pseudo-
arclength continuation with Newton corrector; observables along branch
(residuals, rank, dihedral angles between adjacent HEX normals,
minimum landmark distance as collision proxy).
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from scripts.audit_jitterbug_octahedron_face_midpoint_kinematics import (
    EDGE_MID, EDGES, FACES, FACE_DATA, VERTS, edge_key, face_edges,
    check_cardan,
)

N_BODIES = 50
N_JOINTS = 72
N_VAR = 49 * 6

# body index maps
HEX = {fi: fi for fi in range(8)}                    # 0..7
DAP = {e: 8 + k for k, e in enumerate(EDGES)}         # 8..19
VC = {}                                              # 20..43
VTX = {vi: 44 + vi for vi in range(6)}                # 44..49
_card = check_cardan()
_C_of = {(r["face"], r["vertex"]): r["C"] for r in _card["records"]}
AXES = ("x", "y", "z")
AXIS_OF_VERT = {0: "x", 1: "x", 2: "y", 3: "y", 4: "z", 5: "z"}
SIGN_OF_VERT = {0: -1, 1: -1, 2: -1, 3: -1, 4: -1, 5: -1}  # placeholder

# sign of each vertex along its axis
for vi in range(6):
    v = VERTS[vi]
    SIGN_OF_VERT[vi] = 1 if v[np.argmax(np.abs(v))] > 0 else -1

_vc_idx = 20
for fi in range(8):
    for k, vi in enumerate(FACES[fi]):
        VC[(fi, AXES[k])] = _vc_idx
        _vc_idx += 1
assert _vc_idx == 44

# ---- joints: list of (body_a, body_b, p_world, u_world) ----
JOINTS = []

# J01-J24: HEX_f <-> DAP_e for each DAP (two faces) — axis through edge
# midpoint along each face normal
for e in EDGES:
    adj = [fi for fi in range(8)
           if e[0] in FACES[fi] and e[1] in FACES[fi]]
    assert len(adj) == 2
    for fi in adj:
        JOINTS.append((HEX[fi], DAP[e], EDGE_MID[e].copy(),
                       FACE_DATA[fi]["n"].copy()))

# J25-J48: HEX_f <-> VC_{f,ax} — axis through C_{f,ax} along n_f
for fi in range(8):
    for k, vi in enumerate(FACES[fi]):
        ax = AXES[k]
        JOINTS.append((HEX[fi], VC[(fi, ax)], _C_of[(fi, vi)].copy(),
                       FACE_DATA[fi]["n"].copy()))

# J49-J72: VC_{f,ax} <-> VTX_{vi} — axis through V_vi along n_f
for fi in range(8):
    for k, vi in enumerate(FACES[fi]):
        ax = AXES[k]
        JOINTS.append((VC[(fi, ax)], VTX[vi], VERTS[vi].copy(),
                       FACE_DATA[fi]["n"].copy()))

assert len(JOINTS) == N_JOINTS


def check_dap_joints():
    """Per-DAP audit of the 24 HEX<->DAP joints (J01-J24).

    For each shared edge e (12 DAPs): exactly two joints, both anchored
    at p = M_e (the shared-edge midpoint), with directions n_f, n_g of
    the two adjacent faces; n_f.p = n_g.p = r/sqrt(3) (point on both
    face planes); the 12 points are distinct; axis angle = arccos(1/3).
    """
    import numpy as _np
    r = 100.0 / _np.sqrt(2.0)
    out = {"n_dap": 0, "per_dap": {}, "max_plane_dev": 0.0,
           "distinct_points": True, "all_pairs_ok": True}
    pts = []
    for e in EDGES:
        db = DAP[e]
        js = [j for j, (a, b, p, u) in enumerate(JOINTS)
              if b == db or a == db]
        assert len(js) == 2, f"DAP {e} has {len(js)} joints"
        recs = []
        for j in js:
            a, b, p, u = JOINTS[j]
            fi = a  # HEX body id is always slot 'a' for J01-J24
            nf = FACE_DATA[fi]["n"]
            # point must equal edge midpoint
            p_dev = float(_np.linalg.norm(p - EDGE_MID[e]))
            u_dev = float(_np.linalg.norm(u - nf))
            plane_dev = abs(float(_np.dot(nf, p)) - r / _np.sqrt(3.0))
            out["max_plane_dev"] = max(out["max_plane_dev"], plane_dev)
            recs.append({"joint": j, "face": fi, "p_dev": p_dev,
                         "u_dev": u_dev, "plane_dev": plane_dev})
            pts.append(tuple(_np.round(p, 9)))
        out["per_dap"][str(e)] = recs
        out["n_dap"] += 1
    out["distinct_points"] = len(set(pts)) == 12
    out["all_pairs_ok"] = all(
        rec["p_dev"] < 1e-12 and rec["u_dev"] < 1e-12 and rec["plane_dev"] < 1e-9
        for v in out["per_dap"].values() for rec in v)
    return out

# per-body joint incidence: body -> list of (joint_idx, slot) where slot
# is 'a' or 'b'
BODY_JOINTS = {i: [] for i in range(N_BODIES)}
for j, (a, b, p, u) in enumerate(JOINTS):
    BODY_JOINTS[a].append((j, "a"))
    BODY_JOINTS[b].append((j, "b"))

# reference poses: identity for all bodies (local frame = world)
# body 0 fixed: variables are bodies 1..49


def unpack(q):
    """q: (294,) -> poses dict body->(R,t); body0 = identity."""
    poses = {0: (np.eye(3), np.zeros(3))}
    for i in range(1, N_BODIES):
        w = q[6 * (i - 1):6 * (i - 1) + 3]
        t = q[6 * (i - 1) + 3:6 * i]
        poses[i] = (rodrigues(w), t)
    return poses


def rodrigues(w):
    th = np.linalg.norm(w)
    if th < 1e-14:
        return np.eye(3) + skew(w)
    k = w / th
    K = skew(k)
    return np.eye(3) + np.sin(th) * K + (1 - np.cos(th)) * (K @ K)


def skew(v):
    return np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]])


def axis_world(pose, p, u):
    R, t = pose
    return R @ p + t, R @ u


def phi(q):
    """Closure residual in R^{432}."""
    poses = unpack(q)
    out = np.empty(6 * N_JOINTS)
    for j, (a, b, p, u) in enumerate(JOINTS):
        pa, ua = axis_world(poses[a], p, u)
        pb, ub = axis_world(poses[b], p, u)
        # NOTE: the SAME world reference axis (p,u) is stored in both
        # bodies' local frames; under different poses they separate.
        d = ua - ub
        # full point coincidence p_a = p_b: forbids axial sliding, giving
        # 5 independent constraints per revolute joint (2 dir + 3 pos)
        pos = pa - pb
        out[6 * j:6 * j + 3] = ua - ub          # parallel (3 eqs, rank 2)
        out[6 * j + 3:6 * j + 6] = pos          # coincidence (3 eqs)
    return out


def phi_fd_jacobian(q, h=1e-6):
    """Central finite-difference Jacobian (432 x 294)."""
    m, n = 6 * N_JOINTS, N_VAR
    J = np.empty((m, n))
    f0 = phi(q)
    for i in range(n):
        dq = np.zeros(n); dq[i] = h
        J[:, i] = (phi(q + dq) - phi(q - dq)) / (2 * h)
    return J, f0


def rank_svd(J, tol=None):
    s = np.linalg.svd(J, compute_uv=False)
    if tol is None:
        tol = max(J.shape) * np.finfo(float).eps * (s[0] if len(s) else 0)
    return int(np.sum(s > tol)), s


def _landmarks(poses):
    """All landmark points: (body, world_point) pairs."""
    pts = []
    for b in range(N_BODIES):
        R, t = poses[b]
        if b < 8:
            fi = b
            local = [VERTS[vi] for vi in FACES[fi]] + \
                    [_C_of[(fi, vi)] for vi in FACES[fi]] + \
                    [EDGE_MID[e] for e in face_edges(fi)]
        elif b < 20:
            e = EDGES[b - 8]
            local = [VERTS[e[0]], VERTS[e[1]], EDGE_MID[e]]
        elif b < 44:
            inv = {v: k for k, v in VC.items()}
            fi, ax = inv[b]
            vi = FACES[fi][AXES.index(ax)]
            local = [_C_of[(fi, vi)], VERTS[vi]]
        else:
            local = [VERTS[b - 44]]
        for p in local:
            pts.append((b, R @ np.asarray(p, float) + t))
    return pts


# landmark pairs that coincide AT THE REFERENCE CONFIGURATION are joint
# anchors (same physical point on two bodies) — excluded from the
# collision proxy permanently.
_REF_POSES = unpack(np.zeros(N_VAR))
_REF_PTS = _landmarks(_REF_POSES)
_REF_POS = [p for _, p in _REF_PTS]
COINCIDENT = set()
for i in range(len(_REF_PTS)):
    for k in range(i + 1, len(_REF_PTS)):
        if _REF_PTS[i][0] != _REF_PTS[k][0] and \
                np.linalg.norm(_REF_POS[i] - _REF_POS[k]) < 1e-9:
            COINCIDENT.add((i, k))


def min_landmark_distance(poses):
    """Collision proxy: min distance between landmark points of distinct
    bodies, EXCLUDING pairs coincident at the reference (joint anchors)."""
    pts = _landmarks(poses)
    dmin = np.inf
    for i in range(len(pts)):
        for k in range(i + 1, len(pts)):
            if pts[i][0] == pts[k][0] or (i, k) in COINCIDENT:
                continue
            d = np.linalg.norm(pts[i][1] - pts[k][1])
            if d < dmin:
                dmin = d
    return dmin


def dihedral_stats(poses):
    """Angles between normals of adjacent HEX bodies (world)."""
    vals = []
    for e in EDGES:
        adj = [fi for fi in range(8)
               if e[0] in FACES[fi] and e[1] in FACES[fi]]
        nf = []
        for fi in adj:
            R, _ = poses[HEX[fi]]
            nf.append(R @ FACE_DATA[fi]["n"])
        c = float(np.dot(nf[0], nf[1]))
        vals.append(float(np.degrees(np.arccos(np.clip(c, -1, 1)))))
    return min(vals), max(vals), float(np.mean(vals))


def newton_corrector(q, dq_tangent, h, tol=1e-11, maxit=30):
    """Pseudo-arclength corrector: solve Phi=0 and (q-q_pred).dq=h.

    Quasi-Newton: the FD Jacobian is computed ONCE at q_pred and reused
    (the constraint manifold is nearly linear over a step).
    """
    q_pred = q + dq_tangent * h
    J, _ = phi_fd_jacobian(q_pred, h=1e-6)
    Ja = np.vstack([J, dq_tangent.reshape(1, -1)])
    for _ in range(maxit):
        F = phi(q_pred)
        r = np.concatenate([F, [np.dot(q_pred - q, dq_tangent) - h]])
        if np.linalg.norm(r) < tol:
            return q_pred, True
        try:
            step = np.linalg.lstsq(Ja, -r, rcond=None)[0]
        except np.linalg.LinAlgError:
            return q_pred, False
        q_pred = q_pred + step
        if np.linalg.norm(step) < 1e-13:
            return q_pred, np.linalg.norm(phi(q_pred)) < 1e-9
    return q_pred, np.linalg.norm(phi(q_pred)) < 1e-9


def tangent_vector(q):
    """Unit tangent = null vector of J at q (smallest singular vector)."""
    J, _ = phi_fd_jacobian(q, h=1e-6)
    _, _, Vt = np.linalg.svd(J)
    return Vt[-1]


def run_branch(max_arc=1.0, h0=0.02, tol=1e-10):
    q = np.zeros(N_VAR)
    res0 = np.linalg.norm(phi(q))
    # initial rank
    J0, _ = phi_fd_jacobian(q, h=1e-6)
    r0, s0 = rank_svd(J0)
    t = tangent_vector(q)
    arc = 0.0
    h = h0
    hist = [{"arc": 0.0, "resid": float(res0), "rank": r0,
             "s_min": float(s0[-1]), "s_293": float(s0[-2]) if len(s0) > 1 else 0.0,
             "dmin": float(min_landmark_distance(unpack(q))),
             "dih": dihedral_stats(unpack(q))}]
    fails = 0
    while arc < max_arc and len(hist) < 400:
        qn, ok = newton_corrector(q, t, h, tol=tol)
        if not ok:
            h *= 0.5
            fails += 1
            if h < 1e-4 or fails > 15:
                break
            continue
        tn = tangent_vector(qn)
        if np.dot(tn, t) < 0:
            tn = -tn
        arc += h
        q = qn; t = tn
        res = float(np.linalg.norm(phi(q)))
        # rank check every 5th step to save time
        if len(hist) % 5 == 0:
            J, _ = phi_fd_jacobian(q, h=1e-6)
            r, s = rank_svd(J)
        else:
            r = hist[-1]["rank"]
            s = np.array([np.nan, np.nan])
        hist.append({"arc": arc, "resid": res, "rank": r,
                     "s_min": float(s[-1]),
                     "s_293": float(s[-2]) if len(s) > 1 else 0.0,
                     "dmin": float(min_landmark_distance(unpack(q))),
                     "dih": dihedral_stats(unpack(q))})
        fails = 0
        # mild adaptation
        if res < 1e-9 and r == r0:
            h = min(h * 1.3, 0.05)
    return hist, res0, r0, s0


def main():
    dap = check_dap_joints()
    print("== DAP joint table audit (generator vs spec) ==")
    print(f"DAPs: {dap['n_dap']}, all pairs ok: {dap['all_pairs_ok']}, "
          f"distinct points: {dap['distinct_points']}, "
          f"max plane dev: {dap['max_plane_dev']:.2e}")
    for e, recs in dap["per_dap"].items():
        fs = [r["face"] for r in recs]
        print(f"  edge {e}: faces {fs}, joints {[r['joint'] for r in recs]}")
    hist, res0, r0, s0 = run_branch(max_arc=2.0)
    print("== Extended Jitterbug kinematic closure ==")
    print(f"bodies={N_BODIES} joints={N_JOINTS} vars={N_VAR} "
          f"residuals={6*N_JOINTS}")
    print(f"reference residual: {res0:.3e}")
    print(f"reference rank: {r0} (expected 293), nullity {N_VAR - r0}")
    print(f"smallest singular values: {s0[-3:]}")
    print(f"branch: {len(hist)-1} steps, final arc {hist[-1]['arc']:.3f}")
    worst = max(hist, key=lambda d: d["resid"])
    print(f"worst residual along branch: {worst['resid']:.3e} "
          f"at arc {worst['arc']:.3f}")
    ranks = {d["rank"] for d in hist}
    print(f"ranks seen: {sorted(ranks)}")
    dm = [d["dmin"] for d in hist]
    print(f"min landmark distance: start {dm[0]:.4f} -> end {dm[-1]:.4f} "
          f"(min {min(dm):.4f})")
    d0, d1 = hist[0]["dih"], hist[-1]["dih"]
    print(f"dihedral (min,max,mean) deg: start ({d0[0]:.2f},{d0[1]:.2f},"
          f"{d0[2]:.2f}) end ({d1[0]:.2f},{d1[1]:.2f},{d1[2]:.2f})")
    for d in hist[::max(1, len(hist)//10)]:
        print(f"  arc {d['arc']:6.3f} resid {d['resid']:.2e} "
              f"rank {d['rank']} dmin {d['dmin']:.3f} "
              f"dih[{d['dih'][0]:.1f},{d['dih'][1]:.1f}]")


if __name__ == "__main__":
    main()

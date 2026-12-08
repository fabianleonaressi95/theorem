#!/usr/bin/env python3
"""T191: defect identities on Q6 -- cap quantization, Burgers circuits,
polar duality.

Follow-up to T190.  Three verifications:

A. CAP QUANTIZATION
   - Extract rotation axis/angle of the 12 polar-cap ss-face
     holonomies (shells 0 and 7).  Check whether 2pi/3 is a property
     of the seed radial directions alone: rebuild with a perturbed
     coframe E -> H must be unchanged (links use X only), T must move.
   - SU(2) lift: so3_to_su2(H) trace = cos(theta/2) = cos(pi/3).

B. BURGERS CIRCUITS
   - The face torsion T_f IS the developed-loop closure defect.
     Verify base-vertex consistency: compute T_f with the square
     traversed from each of its 4 vertices; the four values must be
     related by the connection transport (same defect, different
     frame).  Also check orientation reversal -> sign flip.
   - Report the 8 T-only faces' Burgers vectors explicitly.

C. POLAR DUALITY (local, not the global complement)
   - Cap map phi: vertex 8k+s -> 8(7-k)+s is NOT used; instead the
     local map psi: shell0 vertex s -> shell7 vertex s (same sign
     index) preserves ss faces.  Compare holonomy axes/angles and
     torsion norms face-by-face under psi.

Outputs audits/Q6_CARTAN_IDENTITIES.json.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import scripts.audit_q6_discrete_cartan as DC
import scripts.audit_q6_spinor_relative_holonomy as T181
from scripts.audit_q6_cartan_rt import face_info, cls_of

I3 = np.eye(3)


def axis_angle(R):
    c = float(np.clip((np.trace(R) - 1.0) / 2.0, -1.0, 1.0))
    th = float(np.arccos(c))
    v = np.array([R[2, 1] - R[1, 2], R[0, 2] - R[2, 0],
                  R[1, 0] - R[0, 1]])
    n = float(np.linalg.norm(v))
    return th, (v / n if n > 1e-12 else None)


def face_torsion_from(data, square, start):
    """Torsion of `square` traversed starting at position `start`
    (0..3), replicating build_discrete_cartan's oriented_edge rules."""
    links = data["links"]
    coframe_edges = data["coframe_edges"]
    edge_index = data["edge_index"]
    edges = data["edges"]

    def oriented_edge(a, b):
        if a < b:
            idx = edge_index[(a, b)]
            return links[idx], coframe_edges[idx]
        idx = edge_index[(b, a)]
        return links[idx].T, -links[idx] @ coframe_edges[idx]

    sq = list(square)
    rot = sq[start:] + sq[:start]
    P = I3.copy()
    torsion = np.zeros(3)
    for a, b in zip(rot, rot[1:] + rot[:1]):
        U, theta = oriented_edge(a, b)
        torsion += P.T @ theta
        P = U @ P
    return torsion, P


def run():
    X, edges = DC.reconstruct_seed()
    E = DC.spatial_coframes(X)
    data = DC.build_discrete_cartan(X, edges, E)
    squares = data["squares"]
    H = data["holonomies"]
    T = data["torsions"]
    Ha = data["curvature_angles"]
    tnorm = np.linalg.norm(T, axis=1)

    # ---------- A. cap quantization -----------------------------------
    capA = {"shell0": [], "shell7": []}
    for i, sq in enumerate(squares):
        pair, reps = face_info(sq)
        if cls_of(pair) == "ss":
            if reps == [0]:
                capA["shell0"].append(i)
            elif reps == [7]:
                capA["shell7"].append(i)
    cap_detail = {}
    for name, idxs in capA.items():
        entries = []
        for i in idxs:
            th, ax = axis_angle(H[i])
            # SU(2) lift trace
            S = T181.so3_to_su2(H[i])
            entries.append({
                "face": i, "angle": th, "axis": ax.tolist(),
                "su2_tr2": float(np.real(np.trace(S)) / 2.0),
                "su2_angle_half": float(np.arccos(np.clip(
                    np.real(np.trace(S)) / 2.0, -1, 1))),
            })
        cap_detail[name] = entries

    # coframe independence: perturb E, rebuild, compare H
    rng = np.random.default_rng(190)
    E_pert = E + 0.05 * rng.normal(size=E.shape)
    # re-orthonormalize? E is SPD coframe; small perturbation keeps SPD
    data_p = DC.build_discrete_cartan(X, edges, E_pert)
    dH = max(float(np.linalg.norm(data_p["holonomies"][i] - H[i]))
             for i in range(240))
    dT = max(float(np.linalg.norm(data_p["torsions"][i] - T[i]))
             for i in range(240))
    dHa = max(abs(float(data_p["curvature_angles"][i] - Ha[i]))
              for i in range(240))

    # ---------- B. Burgers circuits ------------------------------------
    # base-vertex consistency on ALL faces + orientation reversal
    base_cons = []
    orient_flip = []
    tonly = []
    for i, sq in enumerate(squares):
        sq_t = tuple(int(t) for t in sq)
        Ts = [face_torsion_from(data, sq_t, st)[0] for st in range(4)]
        # all four should have equal norm (same defect, rotated frame)
        norms = [float(np.linalg.norm(t)) for t in Ts]
        base_cons.append(max(norms) - min(norms))
        # orientation reversal: traverse reversed order from vertex 0
        rev = (sq_t[0], sq_t[3], sq_t[2], sq_t[1])
        # build a valid reversed traversal: reverse cyclic order
        rev2 = (sq_t[0], sq_t[1], sq_t[2], sq_t[3])
        # reversed orientation = swap two middle vertices
        revsq = (sq_t[0], sq_t[3], sq_t[2], sq_t[1])
        T_rev, _ = face_torsion_from(data, revsq, 0)
        orient_flip.append(float(np.linalg.norm(T[i] + T_rev)))
        if tnorm[i] > 1e-10 and Ha[i] <= 1e-10:
            tonly.append({
                "face": i, "pair": face_info(sq_t)[0],
                "reps": face_info(sq_t)[1],
                "burgers": T[i].tolist(),
                "burgers_norm": float(tnorm[i]),
            })

    # ---------- C. polar duality (local same-sign map) -----------------
    # shell0 vertex s = index s (rep0); shell7 vertex s = index 56+s.
    # ss faces of shell0: vertices {s, s^a, s^ab, s^b} for a,b in 0..2.
    # Under psi: s -> 56+s.  Compare holonomy axis/angle pairwise.
    def ss_faces_of_shell(k):
        out = []
        for i, sq in enumerate(squares):
            pair, reps = face_info(sq)
            if cls_of(pair) == "ss" and reps == [k]:
                out.append((i, pair, tuple(int(v) & 7 for v in sq)))
        return out

    f0 = ss_faces_of_shell(0)
    f7 = ss_faces_of_shell(7)
    # match by sign-pattern of vertices (v & 7)
    m0 = {sg: i for i, _, sg in f0}
    m7 = {sg: i for i, _, sg in f7}
    duality = []
    for sg, i0 in m0.items():
        i7 = m7.get(sg)
        if i7 is None:
            continue
        th0, ax0 = axis_angle(H[i0])
        th7, ax7 = axis_angle(H[i7])
        duality.append({
            "sign_pattern": list(sg),
            "face0": i0, "face7": i7,
            "angle0": th0, "angle7": th7,
            "axis0": ax0.tolist(), "axis7": ax7.tolist(),
            "axis_diff": float(np.linalg.norm(ax0 - ax7)),
            "t0": float(tnorm[i0]), "t7": float(tnorm[i7]),
        })

    out = {
        "A_cap_quantization": {
            "cap0": cap_detail["shell0"],
            "cap7": cap_detail["shell7"],
            "coframe_perturbation": {
                "dH_max": dH, "dT_max": dT, "dangle_max": dHa,
                "note": "H depends on X radial links only; "
                        "T depends on E coframe",
            },
        },
        "B_burgers": {
            "base_vertex_norm_spread_max": float(max(base_cons)),
            "orientation_reversal_residual_max": float(max(orient_flip)),
            "t_only_faces": tonly,
        },
        "C_polar_duality": {
            "n_pairs": len(duality),
            "pairs": duality,
            "angle_diffs": [abs(p["angle0"] - p["angle7"])
                            for p in duality],
            "axis_diffs": [p["axis_diff"] for p in duality],
        },
    }
    path = Path(__file__).resolve().parent.parent / "audits" / \
        "Q6_CARTAN_IDENTITIES.json"
    path.write_text(json.dumps(out, indent=2))
    print(json.dumps({
        "A": {"dH": dH, "dT": dT,
              "cap0_axes": [e["axis"] for e in cap_detail["shell0"]],
              "cap0_su2_tr2": [e["su2_tr2"] for e in
                               cap_detail["shell0"]]},
        "B": {"base_spread": max(base_cons),
              "orient_resid": max(orient_flip),
              "t_only": len(tonly)},
        "C": {"n_pairs": len(duality),
              "max_axis_diff": max(p["axis_diff"] for p in duality)
              if duality else None},
    }, indent=2))


if __name__ == "__main__":
    run()

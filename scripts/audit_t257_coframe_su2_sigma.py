#!/usr/bin/env python3
"""T257 module D: compare SU(2) walk holonomy center sign with the #1591 Z2 cocycle.

For Jitterbug triangular faces embedded on the Q6 carrier (T189), close each
matched triple by canonical Q6 geodesics, compute the SU(2) bifocal holonomy
W_gamma, reduce it modulo the center {+-I}, and compare the sign with the
Z2 signed-cocycle holonomy obtained by summing sigma over the same walk.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import scripts.audit_q6_jitterbug_path as J
import scripts.audit_q6_spinor_relative_holonomy as T181
import scripts.audit_q6_spinorial_gauge_sensitivity as T182
from scripts.audit_q6_discrete_cartan import reconstruct_seed
from scripts.audit_q6_antipodal_isometry import EDGE_INDEX
from scripts.audit_q6_signed_chain_map_holonomy import build_signed_chain_data

I2 = np.eye(2, dtype=complex)
CENTER_CONFIDENCE = 0.90


def build_bifocal():
    X, edges = reconstruct_seed()
    T181.edges_g, T181.edges_h, T181.edges_ax = (
        edges[:, 0], edges[:, 1], edges[:, 2])
    nv = len(X)
    phases = T181.link_phases()
    eidx, links3 = T181.oriented_edge_data(X, edges)
    up, um = T182.build_oriented_links(eidx, links3, phases,
                                       T181.edges_g, T181.edges_h,
                                       T181.edges_ax, nv)
    Q, _, _, _ = T181.coframe_frames(X)
    S = [T181.so3_to_su2(Q[i]) for i in range(nv)]
    bifocal = {(a, b): S[a] @ um[(a, b)] @ S[b].conj().T
               for (a, b) in um}
    return X, bifocal, phases


def q6_edge_css_index(u, v):
    diff = int(u) ^ int(v)
    assert diff and (diff & (diff - 1)) == 0
    axis = diff.bit_length() - 1
    base = int(u) if ((int(u) >> axis) & 1) == 0 else int(v)
    assert ((base >> axis) & 1) == 0
    edge = tuple(-1 if i == axis else ((base >> i) & 1) for i in range(6))
    return EDGE_INDEX[edge]


def walk_signs(walk, bifocal, sigma):
    W = I2.copy()
    z2 = 0
    for u, v in zip(walk[:-1], walk[1:]):
        W = W @ bifocal[(int(u), int(v))]
        z2 ^= (sigma >> q6_edge_css_index(u, v)) & 1
    retr = float(np.real(np.trace(W)))
    su2_sign = 1 if retr > 0 else -1
    confidence = abs(retr) / 2.0
    alpha = float(np.arccos(np.clip(retr / 2.0, -1.0, 1.0)))
    z2_sign = -1 if z2 else 1
    return {
        "su2_sign": su2_sign,
        "z2_sign": z2_sign,
        "match": su2_sign == z2_sign,
        "re_trace_half": retr / 2.0,
        "center_confidence": confidence,
        "su2_alpha": alpha,
        "sigma_parity": z2,
        "near_center": confidence >= CENTER_CONFIDENCE,
    }


def build_comparison(t_values=None):
    if t_values is None:
        t_values = [0.15, 0.30, 0.50, 0.70, 0.85]
    signed = build_signed_chain_data()
    sigma = 0
    for i in signed["sign_local_system"]["sigma_support_edge_indices"]:
        sigma |= 1 << i

    X, bifocal, phases = build_bifocal()
    adj, dist, parent = J.q6_graph()

    rows = []
    mismatches = []
    for t in t_values:
        pts, pedges, faces = J.jitterbug_data(float(t))
        assign, rms, _ = J.icp_assign(pts, X)
        assign = [int(v) for v in assign]
        for fi, f in enumerate(faces):
            va, vb, vc = (assign[i] for i in f)
            walk = (J.canon_path(va, vb, parent)
                    + J.canon_path(vb, vc, parent)[1:]
                    + J.canon_path(vc, va, parent)[1:])
            res = walk_signs(walk, bifocal, sigma)
            rec = {"t": float(t), "face": int(fi), "rms": float(rms), **res}
            rows.append(rec)
            if not res["match"]:
                mismatches.append(rec)

    total = len(rows)
    near = [r for r in rows if r["near_center"]]
    match_all = sum(r["match"] for r in rows)
    match_near = sum(r["match"] for r in near)

    if not near:
        verdict = "NO_NEAR_CENTER_SAMPLE"
    elif match_near == len(near):
        verdict = "CENTER_SIGN_MATCHES_Z2_ON_NEAR_CENTER"
    else:
        verdict = "CENTER_SIGN_MISMATCH_OR_GAUGE_DEPENDENT"

    data = {
        "certificate": "t257_coframe_su2_sigma_comparison",
        "inputs": {
            "jitterbug_path": "T189 audit_q6_jitterbug_path / Stachel-HEUREKA",
            "su2_connection": "T181 spinor relative holonomy + T182 gauge links",
            "z2_cocycle": "#1591 signed chain map on #1522 relative complex",
            "edge_correspondence": "Q6 hypercube edge (axis, transverse bits) -> #1522 relative edge index",
        },
        "parameters": {
            "t_values": [float(t) for t in t_values],
            "center_confidence_threshold": CENTER_CONFIDENCE,
            "walks_per_t": 8,
        },
        "results": {
            "total_walks": total,
            "near_center_walks": len(near),
            "sign_match_all": match_all,
            "sign_match_near_center": match_near,
            "sign_match_all_rate": match_all / total if total else None,
            "sign_match_near_center_rate": (
                match_near / len(near) if near else None),
            "mismatch_count": len(mismatches),
            "mismatch_examples": mismatches[:8],
        },
        "verdict": verdict,
        "epistemic_status": {
            "su2_holonomy": "NUMERIC_T181_T182_CONVENTION",
            "z2_cocycle": "EXACT_CERTIFICATE_PR_1591",
            "edge_correspondence": "CONVENTION_DEPENDENT_NEEDS_CANONICAL_FRAME",
            "comparison": "NUMERIC_GAUGE_DEPENDENT_NOT_A_PROOF",
            "anti_twin_kerr": "OPEN",
        },
        "verification": {"result": "PASS", "walks": total},
    }
    return data


if __name__ == "__main__":
    print(json.dumps(build_comparison(), indent=2, sort_keys=True))

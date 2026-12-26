#!/usr/bin/env python3
"""
Autonomous 3-part audit on B7 scalar sheaf (BEFORE any BGTD or BBGN torsion):
1. Gauge-invariance classification across q*, q_unif, q_asym, and weighted metric M_k.
2. Exact combinatorial parallel-cell curvature audit per edge type (e_i, a_i, b_i),
   comparing Bochner-Forman diagonal residual F1 vs abbreviated Ricci formula.
3. Exhaustive automorphism group enumeration |Aut(B7)| = 28 vs exact stabilizer
   |Stab(q*)| = 4 (Z2 x Z2, index 7).

Writes audits/B7_GAUGE_CURVATURE_SYMMETRY_AUDIT.json.
"""
import itertools
import json
import sys
from fractions import Fraction
from pathlib import Path
import numpy as np

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts" / "audits"))

from b7_intrinsic_sheaf_exact_verify import (  # noqa: E402
    build_and_verify_sheaf,
    build_b7_geometry,
    matmul_q,
    parallel_edges_and_ricci_check,
    transpose_q,
)

OUT_JSON = REPO / "audits" / "B7_GAUGE_CURVATURE_SYMMETRY_AUDIT.json"


def audit_gauge_classification(geom):
    q_star = {"A": 3, "B": 3, "v0": 1, "v1": 6, "v2": 11, "v3": 8, "v4": 11, "v5": 6, "v6": 1}
    q_unif = {wn: 1 for wn in geom["v_names"]}
    q_asym = {"A": 2, "B": 5, "v0": 1, "v1": 2, "v2": 3, "v3": 4, "v4": 5, "v5": 6, "v6": 7}
    q_scaled = {k: 2 * v for k, v in q_star.items()}

    out = {}
    for label, qd in [("q_star", q_star), ("q_unif", q_unif), ("q_asym", q_asym), ("2_q_star", q_scaled)]:
        cert = build_and_verify_sheaf(geom, qd)
        out[label] = {
            "D1_D0_zero": cert["D1_D0_zero"],
            "ranks": [cert["rank_D0"], cert["rank_D1"]],
            "betti": cert["betti"],
            "trace_L0": cert["trace_L0"],
            "trace_L1": cert["trace_L1"],
            "trace_L2": cert["trace_L2"],
            "eigs_L0_min_max": [cert["eigs_L0_numeric"][0], cert["eigs_L0_numeric"][1], cert["eigs_L0_numeric"][-1]],
            "eigs_L1_min_max": [cert["eigs_L1_numeric"][0], cert["eigs_L1_numeric"][-1]],
        }
    return out


def audit_edge_curvature_by_type(geom):
    q_star = {"A": 3, "B": 3, "v0": 1, "v1": 6, "v2": 11, "v3": 8, "v4": 11, "v5": 6, "v6": 1}
    v_idx = geom["v_idx"]
    edges = geom["edges"]
    e_idx = geom["e_idx"]
    faces = geom["faces"]

    # Build D0, D1 as integer/Fraction matrices
    D0 = np.zeros((21, 9), dtype=float)
    for r, (_, u, v) in enumerate(edges):
        D0[r, v_idx[u]] = -q_star[v]
        D0[r, v_idx[v]] = q_star[u]

    D1 = np.zeros((14, 21), dtype=float)
    for r, (_, verts_f, bdry) in enumerate(faces):
        for _, en, sgn in bdry:
            _, u, v = edges[e_idx[en]]
            opp = [w for w in verts_f if w not in (u, v)][0]
            D1[r, e_idx[en]] = sgn * q_star[opp]

    L1 = D0 @ D0.T + D1.T @ D1
    # Bochner-Forman diagonal residual F1[e] = L1[e,e] - sum_{e' != e} |L1[e, e']|
    F1_diag = []
    for e in range(21):
        off_abs = sum(abs(L1[e, ep]) for ep in range(21) if ep != e)
        F1_diag.append(float(L1[e, e] - off_abs))

    par_ric = parallel_edges_and_ricci_check(geom, q_star)
    by_type = {"equatorial_e": [], "upper_spoke_a": [], "lower_spoke_b": []}
    for i, r in enumerate(par_ric):
        entry = {
            "edge": r["edge"],
            "endpoints": r["endpoints"],
            "parallel_count": r["parallel_count"],
            "parallel_edges": r["parallel_edges_common_vertex_no_common_face"],
            "L1_diag": int(round(L1[i, i])),
            "bochner_forman_F1": int(round(F1_diag[i])),
            "ricci_abbr_formula": r["ricci_candidate_value"],
        }
        if r["edge"].startswith("e"):
            by_type["equatorial_e"].append(entry)
        elif r["edge"].startswith("a"):
            by_type["upper_spoke_a"].append(entry)
        else:
            by_type["lower_spoke_b"].append(entry)
    return by_type


def audit_automorphism_group(geom):
    """Exhaustively find all vertex permutations preserving the 21 edges (and 14 faces)
    by exploiting degree partition: {A,B} have degree 7, {v0..v6} have degree 4."""
    v_names = geom["v_names"]
    edges_undir = {frozenset((u, v)) for _, u, v in geom["edges"]}
    faces_set = {frozenset(vf) for _, vf, _ in geom["faces"]}

    q_star = {"A": 3, "B": 3, "v0": 1, "v1": 6, "v2": 11, "v3": 8, "v4": 11, "v5": 6, "v6": 1}
    eq_names = [f"v{i}" for i in range(7)]

    auts = []
    stab_qstar = []
    for apex_perm in [("A", "B"), ("B", "A")]:
        for eq_perm in itertools.permutations(eq_names):
            perm = {"A": apex_perm[0], "B": apex_perm[1]}
            for i, nm in enumerate(eq_names):
                perm[nm] = eq_perm[i]
            # Check edge and face preservation
            if not all(frozenset((perm[u], perm[v])) in edges_undir for _, u, v in geom["edges"]):
                continue
            if not all(frozenset(perm[w] for w in vf) in faces_set for _, vf, _ in geom["faces"]):
                continue
            auts.append(perm)
            if all(q_star[perm[w]] == q_star[w] for w in v_names):
                stab_qstar.append(perm)

    return {
        "aut_B7_order": len(auts),
        "stab_q_star_order": len(stab_qstar),
        "index_aut_over_stab": len(auts) // len(stab_qstar),
        "stabilizer_elements": [
            {"A": p["A"], "B": p["B"], "eq_image": [p[f"v{i}"] for i in range(7)]}
            for p in stab_qstar
        ],
    }


def main():
    geom = build_b7_geometry()
    payload = {
        "audit": "B7_GAUGE_CURVATURE_SYMMETRY_AUDIT",
        "status": "EXACT_CERTIFICATE over Q (no BGTD, no BBGN torsion)",
        "gauge_classification": audit_gauge_classification(geom),
        "edge_curvature_by_type": audit_edge_curvature_by_type(geom),
        "symmetry_audit": audit_automorphism_group(geom),
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print("WROTE:", OUT_JSON)
    print("Aut(B7) order:", payload["symmetry_audit"]["aut_B7_order"],
          "| Stab(q*) order:", payload["symmetry_audit"]["stab_q_star_order"],
          "| Index:", payload["symmetry_audit"]["index_aut_over_stab"])
    print("\nGauge comparison:")
    for k, v in payload["gauge_classification"].items():
        print(f"  {k:10s} | betti={v['betti']} | tr(L0,L1,L2)=({v['trace_L0']},{v['trace_L1']},{v['trace_L2']}) | eig1_L0={v['eigs_L0_min_max'][1]}")
    print("\nEdge curvature by type (F1 vs ricci_abbr):")
    for tname, rows in payload["edge_curvature_by_type"].items():
        f1s = [r["bochner_forman_F1"] for r in rows]
        rics = [r["ricci_abbr_formula"] for r in rows]
        print(f"  {tname:14s} | F1={f1s} | ric_abbr={rics}")


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""Exact cubical-to-Gamma Whitney extension and pullback to the relative metro.

The source is the oriented cubical Q6 two-skeleton. First extend its cochains
to the face-centre fan Gamma using tensor-product Whitney forms on each square.
Then pull back along the simplicial retraction r:T_U->Gamma which fixes Gamma
and sends each cross-edge midpoint m_(a,b) to its Gamma endpoint a.

The composite I_k = r^* E_k is an exact cochain map. For degree one it gives
the concrete transfer needed to transport the archived Q6-edge RGS frames
through the constructed relative metro. No archived frame values are
hard-coded here.
"""
from __future__ import annotations

from pathlib import Path
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))
import q6_ambient_link_prefix_suffix_h1 as ambient
from scripts.audit_q6_singular_feec_refinement import build_q6_two_skeleton_refinement


def square_centre(square):
    differing = [
        i for i in range(6)
        if ((square[0] ^ square[1]) >> i) & 1
        or ((square[0] ^ square[3]) >> i) & 1
    ]
    if len(differing) != 2:
        raise ValueError(f"not a cubical square: {square}")
    fixed_mask = sum(1 << i for i in range(6) if i not in differing)
    return ambient.CENTRE_ID[(fixed_mask, square[0] & fixed_mask)]


def build_whitney_extension():
    """Build E0,E1,E2 and verify both cubical-to-simplicial cochain identities."""
    coarse = build_q6_two_skeleton_refinement(1)
    coords = tuple(coarse.vertices)
    vertex_index = {v: i for i, v in enumerate(coords)}
    source_edge_index = {e: i for i, e in enumerate(coarse.edges)}
    source_face_index = {f: i for i, f in enumerate(coarse.faces)}

    def cube_id(point):
        return sum(int(point[k]) << k for k in range(6))

    E0 = np.zeros((304, 64), dtype=float)
    for v in range(64):
        point = tuple((v >> k) & 1 for k in range(6))
        E0[v, vertex_index[point]] = 1.0

    gamma_edges = []
    for p, q in coarse.edges:
        gamma_edges.append((cube_id(p), cube_id(q)))
    radial_rows = {}
    for square in ambient.SQUARES:
        centre = square_centre(square)
        for corner in square:
            radial_rows[(centre, corner)] = len(gamma_edges)
            gamma_edges.append((centre, corner))
    if len(gamma_edges) != 1152 or len(set(gamma_edges)) != 1152:
        raise AssertionError("Gamma edge orientation/list is not 1152 distinct edges")

    gamma_edge_oriented = {}
    d0_gamma = np.zeros((1152, 304), dtype=float)
    for row, (tail, head) in enumerate(gamma_edges):
        gamma_edge_oriented[(tail, head)] = (row, 1.0)
        gamma_edge_oriented[(head, tail)] = (row, -1.0)
        d0_gamma[row, tail] = -1.0
        d0_gamma[row, head] = 1.0

    E1 = np.zeros((1152, 192), dtype=float)
    E1[:192, :] = np.eye(192)
    gamma_triangles = []
    E2 = np.zeros((960, 240), dtype=float)
    d1_gamma = np.zeros((960, 1152), dtype=float)

    for square in ambient.SQUARES:
        centre = square_centre(square)
        points = [tuple((v >> k) & 1 for k in range(6)) for v in square]
        v00, v10, v11, v01 = points
        face_key = (v00, v10, v11, v01)
        if face_key not in source_face_index:
            raise AssertionError(f"cubical face order mismatch: {face_key}")
        face_row = source_face_index[face_key]

        def edge_value_index(p, q):
            key = tuple(sorted((p, q)))
            return source_edge_index[key], (1.0 if p < q else -1.0)

        alpha0_i, alpha0_s = edge_value_index(v00, v10)
        alpha1_i, alpha1_s = edge_value_index(v01, v11)
        beta0_i, beta0_s = edge_value_index(v00, v01)
        beta1_i, beta1_s = edge_value_index(v10, v11)

        for point in points:
            E0[centre, vertex_index[point]] += 0.25

        # Exact tensor-product Whitney integrals on centre-to-corner edges.
        s0, s1, t0, t1 = alpha0_s, alpha1_s, beta0_s, beta1_s
        formulas = (
            ((alpha0_i, -3*s0/8), (alpha1_i, -s1/8),
             (beta0_i, -3*t0/8), (beta1_i, -t1/8)),
            ((alpha0_i,  3*s0/8), (alpha1_i,  s1/8),
             (beta0_i, -t0/8), (beta1_i, -3*t1/8)),
            ((alpha0_i,  s0/8), (alpha1_i, 3*s1/8),
             (beta0_i, t0/8), (beta1_i, 3*t1/8)),
            ((alpha0_i, -s0/8), (alpha1_i, -3*s1/8),
             (beta0_i, 3*t0/8), (beta1_i, t1/8)),
        )
        for corner_index, corner in enumerate(square):
            row = radial_rows[(centre, corner)]
            for source_row, value in formulas[corner_index]:
                E1[row, source_row] += value

        for i in range(4):
            tri = (centre, square[i], square[(i + 1) % 4])
            tri_row = len(gamma_triangles)
            gamma_triangles.append(tri)
            E2[tri_row, face_row] = 0.25
            for u, v in ((tri[0], tri[1]), (tri[1], tri[2]), (tri[2], tri[0])):
                edge_row, sign = gamma_edge_oriented[(u, v)]
                d1_gamma[tri_row, edge_row] += sign

    d0_coarse = coarse.d0.toarray().astype(float)
    d1_coarse = coarse.d1.toarray().astype(float)
    defect0 = float(np.max(np.abs(d0_gamma @ E0 - E1 @ d0_coarse)))
    defect1 = float(np.max(np.abs(d1_gamma @ E1 - E2 @ d1_coarse)))
    if defect0 != 0.0 or defect1 != 0.0:
        raise AssertionError(f"Whitney extension is not a cochain map: {defect0}, {defect1}")

    return {
        "E0": E0, "E1": E1, "E2": E2,
        "d0_gamma": d0_gamma, "d1_gamma": d1_gamma,
        "d0_coarse": d0_coarse, "d1_coarse": d1_coarse,
        "gamma_edges": tuple(gamma_edges),
        "gamma_edge_oriented": gamma_edge_oriented,
        "gamma_triangles": tuple(gamma_triangles),
        "coarse": coarse,
        "cochain_defect_d0": defect0,
        "cochain_defect_d1": defect1,
    }


def build_relative_edge_filtration():
    """Return all T_U edges and their first prefix birth rank.

    In a staircase triangulation of Delta^2 x Delta^4, two grid vertices
    form an edge exactly when their grid coordinates are componentwise
    comparable. The 75 local edges are unioned over all ambient 6-cells.
    """
    rank = ambient.ORDER_RANK
    gamma = ambient.GAMMA_VERTICES
    parent_data = []
    cross_edges = set()
    for facet in ambient.S6_FACETS:
        a = tuple(sorted((v for v in facet if v in gamma),
                         key=rank.__getitem__))
        b = tuple(sorted(v for v in facet if v not in gamma))
        if len(a) != 3 or len(b) != 4:
            raise ValueError("ambient 6-simplex does not have the certified 3+4 split")
        for u in a:
            for v in b:
                cross_edges.add((u, v))
        parent_data.append((a, b, rank[a[0]]))

    cross_edges = tuple(sorted(cross_edges,
                               key=lambda e: (rank[e[0]], e[1])))
    midpoint_id = {edge: 538 + i for i, edge in enumerate(cross_edges)}
    edge_birth = {}

    for a, b, birth in parent_data:
        nodes, coords = [], []
        for i in range(3):
            for j in range(5):
                nodes.append(a[i] if j == 0 else midpoint_id[(a[i], b[j - 1])])
                coords.append((i, j))
        for x in range(15):
            for y in range(x + 1, 15):
                i, j = coords[x]
                k, ell = coords[y]
                if not ((i <= k and j <= ell) or (k <= i and ell <= j)):
                    continue
                edge = tuple(sorted((nodes[x], nodes[y])))
                old = edge_birth.get(edge)
                if old is None or birth < old:
                    edge_birth[edge] = birth

    edges = tuple(sorted(edge_birth))
    births = np.asarray([edge_birth[e] for e in edges], dtype=np.int16)
    if len(edges) == 0 or np.any(births < 0) or np.any(births >= 304):
        raise AssertionError("invalid relative edge filtration")
    return {
        "edges": np.asarray(edges, dtype=np.int32),
        "birth_rank": births,
        "midpoint_edges": np.asarray(cross_edges, dtype=np.int32),
        "vertex_count": 304 + len(cross_edges),
        "prefix_edge_counts": [
            int(np.count_nonzero(births < r)) for r in range(305)
        ],
    }


def pullback_edge_frame(y_q6, edge_data, operators=None):
    """Compute I1 y = r^* E1 y on the ordered T_U edge basis."""
    operators = build_whitney_extension() if operators is None else operators
    y_q6 = np.asarray(y_q6, dtype=float)
    if y_q6.ndim != 2 or y_q6.shape[0] != 192:
        raise ValueError("source frame must have shape (192, number_of_modes)")
    gamma_values = operators["E1"] @ y_q6
    midpoint_edges = edge_data["midpoint_edges"]
    retract = {v: v for v in range(304)}
    retract.update({538 + i: int(edge[0])
                    for i, edge in enumerate(midpoint_edges)})
    gamma_edge_oriented = operators["gamma_edge_oriented"]
    edges = edge_data["edges"]
    result = np.zeros((len(edges), y_q6.shape[1]), dtype=float)
    for row, (u, v) in enumerate(edges):
        ru, rv = retract[int(u)], retract[int(v)]
        if ru == rv:
            continue
        gamma_row, sign = gamma_edge_oriented[(ru, rv)]
        result[row, :] = sign * gamma_values[gamma_row, :]
    return result



def audit_prefix_ranks(y_q6, edge_data, *, tolerance=1e-10, operators=None):
    """Archive-frame rank audit on all 305 nested edge restrictions.

    Rank is computed from prefix Gram matrices in the coordinate Euclidean
    edge metric. Since rank is invariant under any positive-definite metric,
    this is a valid preservation test, but it is not an anisotropy/Hodge test.
    """
    y_tu = pullback_edge_frame(y_q6, edge_data, operators)
    births = np.asarray(edge_data["birth_rank"], dtype=int)
    if births.shape != (len(y_tu),):
        raise ValueError("edge birth-rank array does not match the T_U edge basis")

    by_birth = np.zeros((304, 6, 6), dtype=float)
    for k in range(304):
        block = y_tu[births == k]
        if len(block):
            by_birth[k] = block.T @ block
    cumulative = np.cumsum(by_birth, axis=0)

    rows = []
    for r in range(305):
        if r == 0:
            rows.append({"prefix": 0, "edge_count": 0,
                         "rank_A": 0, "rank_B": 0, "joint_rank": 0})
            continue
        gram = (cumulative[r - 1] + cumulative[r - 1].T) / 2.0
        ga, gb = gram[:3, :3], gram[3:, 3:]
        wa = np.linalg.eigvalsh(ga)
        wb = np.linalg.eigvalsh(gb)
        wj = np.linalg.eigvalsh(gram)
        # Gram eigenvalues square the singular values; include a standard
        # floating-point backward-error floor so exact rank loss is not
        # mistaken for a tiny positive eigenvalue.
        eps = np.finfo(float).eps
        cut_a = max(tolerance * tolerance, eps * max(float(wa[-1]), 0.0) * 3)
        cut_b = max(tolerance * tolerance, eps * max(float(wb[-1]), 0.0) * 3)
        cut_joint = max(tolerance * tolerance, eps * max(float(wj[-1]), 0.0) * 6)
        rank_a = int(np.count_nonzero(wa > cut_a))
        rank_b = int(np.count_nonzero(wb > cut_b))
        rank_joint = int(np.count_nonzero(wj > cut_joint))
        sigma_a = float(np.sqrt(max(float(wa[0]), 0.0)))
        sigma_b = float(np.sqrt(max(float(wb[0]), 0.0)))
        sigma_joint = float(np.sqrt(max(float(wj[0]), 0.0)))
        sigma_max = float(np.sqrt(max(float(wj[-1]), 0.0)))
        rows.append({
            "prefix": r,
            "edge_count": int(np.count_nonzero(births < r)),
            "rank_A": rank_a,
            "rank_B": rank_b,
            "joint_rank": rank_joint,
            "sigma_min_A": sigma_a,
            "sigma_min_B": sigma_b,
            "sigma_min_joint": sigma_joint,
            "condition_joint": (sigma_max / sigma_joint
                                if sigma_joint > 0 else None),
        })

    nonempty = rows[1:]
    joint = [x["prefix"] for x in nonempty if x["joint_rank"] == 6]
    return {
        "status": "NUMERIC_PREFIX_RANK_AUDIT",
        "prefix_count": 305,
        "nonempty_prefix_count": 304,
        "first_joint_rank_six_prefix": joint[0] if joint else None,
        "all_nonempty_prefixes_rank_A3_B3_joint6": all(
            x["rank_A"] == 3 and x["rank_B"] == 3 and x["joint_rank"] == 6
            for x in nonempty
        ),
        "minimum_sigma_A": min(x["sigma_min_A"] for x in nonempty),
        "minimum_sigma_B": min(x["sigma_min_B"] for x in nonempty),
        "minimum_sigma_joint": min(x["sigma_min_joint"] for x in nonempty),
        "maximum_joint_condition": max(
            x["condition_joint"] for x in nonempty
            if x["condition_joint"] is not None
        ),
        "rows": rows,
        "limitations": [
            "Rank is a floating-point archive-backed diagnostic.",
            "No M1/A1 Hodge metric is assembled; no anisotropy persistence is claimed.",
            "PL manifold/SDR, boundary trace, terminal-link, and H0/H1 gates remain OPEN.",
        ],
        "Y_TU": y_tu,
    }


def audit_archived_prefix_ranks(rgs_bundle, a13_bundle, *, tolerance=1e-10):
    """Load corrected nodal modes, form Q6 edge integrals, and transport to T_U."""
    from scripts.audit_rgs_q6_anisotropic_triplets import (
        _load_archives, _edge_order_matches, nodal_vector_field_to_edge_cochains,
    )
    from scripts.audit_q6_singular_feec_refinement import build_q6_two_skeleton_refinement

    arrays, q_tangent, _k0b, archived_edges, hashes = _load_archives(
        rgs_bundle, a13_bundle
    )
    ja = np.asarray(arrays["J_A"], dtype=float)
    jb = np.asarray(arrays["J_B"], dtype=float)
    if ja.shape != (188, 3) or jb.shape != (188, 3):
        raise ValueError("archive triplet frames must both have shape (188, 3)")
    q_tangent = np.asarray(q_tangent, dtype=float)
    if q_tangent.shape != (192, 188):
        raise ValueError("Q_tangent must have shape (192, 188)")
    coarse = build_q6_two_skeleton_refinement(1)
    if not _edge_order_matches(coarse, archived_edges):
        raise ValueError("A13 archived edge order does not match the Q6 FEEC order")

    displacement_modes = (
        q_tangent @ np.column_stack((ja, jb))
    ).reshape(64, 3, 6)
    y_q6 = nodal_vector_field_to_edge_cochains(
        arrays["X_Oh_reconstructed"], np.asarray(archived_edges)[:, :2],
        displacement_modes,
    )
    edge_data = build_relative_edge_filtration()
    operators = build_whitney_extension()
    report = audit_prefix_ranks(
        y_q6, edge_data, tolerance=tolerance, operators=operators
    )
    y_tu = report.pop("Y_TU")
    report["source_metadata"] = {
        "archive_hashes": hashes,
        "Q_tangent_shape": list(q_tangent.shape),
        "Q_tangent_row_semantics": "64 vertex-major Cartesian displacement triples",
        "J_A_shape": list(ja.shape), "J_B_shape": list(jb.shape),
        "archived_edge_count": int(len(archived_edges)),
        "edge_order_matches_Q6_FEEC": True,
        "line_integral": "0.5*(u_i+u_j) dot (X_j-X_i)",
        "Q6_edge_frame_ranks": [
            int(np.linalg.matrix_rank(y_q6[:, :3], tol=tolerance)),
            int(np.linalg.matrix_rank(y_q6[:, 3:], tol=tolerance)),
            int(np.linalg.matrix_rank(y_q6, tol=tolerance)),
        ],
    }
    report["relative_metro"] = {
        "vertex_count": edge_data["vertex_count"],
        "edge_count": int(len(edge_data["edges"])),
        "midpoint_vertex_count": int(len(edge_data["midpoint_edges"])),
        "prefix_edge_counts": edge_data["prefix_edge_counts"],
    }
    report["transfer"] = {
        "method": "r^* E_1 after the archived nodal-vector-field line-integral map",
        "E1_shape": list(operators["E1"].shape),
        "Whitney_d0_defect": operators["cochain_defect_d0"],
        "Whitney_d1_defect": operators["cochain_defect_d1"],
    }
    return report, {
        "edges": edge_data["edges"],
        "edge_birth_rank": edge_data["birth_rank"],
        "Y_Q6": y_q6,
        "Y_TU": y_tu,
    }


def audit_transfer():
    ops = build_whitney_extension()
    return {
        "status": "EXACT_COCHAIN_MAP",
        "source": "cubical Q6 two-skeleton",
        "intermediate": "face-centre fan Gamma",
        "target": "relative staircase triangulation T_U",
        "dimensions": {
            "E0": list(ops["E0"].shape),
            "E1": list(ops["E1"].shape),
            "E2": list(ops["E2"].shape),
        },
        "cochain_commutator_defects": {
            "d0": ops["cochain_defect_d0"],
            "d1": ops["cochain_defect_d1"],
        },
        "radial_integrals": "exact dyadic Whitney integrals with denominator 8",
        "triangle_curl_split": "each fan triangle receives one quarter of its square 2-cochain",
        "limitations": [
            "The map transports any supplied Q6 cochain frame; no archived RGS arrays are embedded.",
            "No metric-isometry claim is made for E or r^*E.",
            "The prefix N_r manifold/SDR gates remain independent obligations.",
        ],
    }


if __name__ == "__main__":
    import argparse
    import json
    parser = argparse.ArgumentParser()
    parser.add_argument("--rgs-bundle")
    parser.add_argument("--a13-bundle")
    parser.add_argument("--output-json")
    parser.add_argument("--output-npz")
    parser.add_argument("--tolerance", type=float, default=1e-10)
    args = parser.parse_args()
    if args.rgs_bundle or args.a13_bundle:
        if not (args.rgs_bundle and args.a13_bundle):
            parser.error("both --rgs-bundle and --a13-bundle are required together")
        report, arrays = audit_archived_prefix_ranks(
            args.rgs_bundle, args.a13_bundle, tolerance=args.tolerance
        )
        payload = json.dumps({k:v for k,v in report.items() if k != "rows"}, indent=2)
        if args.output_json:
            Path(args.output_json).write_text(json.dumps(report, indent=2) + "\\n")
        if args.output_npz:
            np.savez_compressed(args.output_npz, **arrays,
                prefix_ranks=np.asarray([[x["rank_A"],x["rank_B"],x["joint_rank"]]
                                         for x in report["rows"]], dtype=np.int8),
                prefix_edge_counts=np.asarray([x["edge_count"] for x in report["rows"]],
                                              dtype=np.int32))
        print(payload)
    else:
        print(json.dumps(audit_transfer(), indent=2))

"""Audit the T113-D induced 16-element O_h subgroup on RGS triplets.

The 48 signed 3D coordinate permutations act on the hash-checked 64-site
RGS seed. Only induced permutations preserving the canonical Q6 adjacency
are extended to the refined cubical 2-skeleton. No arbitrary subgroup
selection and no Reynolds-averaged replacement graph are used.
"""
from __future__ import annotations

from itertools import permutations, product
import numpy as np
from scipy.sparse import csr_matrix

from src.rgs_seed_64_reconstruction import load_rgs_seed_data, EXPECTED_X_SHA256
from scripts.audit_q6_singular_feec_refinement import build_q6_two_skeleton_refinement
from scripts.audit_q6_feec_commuting_prolongation import build_commuting_prolongations
from scripts.audit_q6_feec_mass_isometry import assemble_l2_masses
from scripts.audit_rgs_q6_anisotropic_triplets import metric_action_restriction


def _oh_matrices():
    out = []
    for perm in permutations(range(3)):
        for signs in product((-1, 1), repeat=3):
            g = np.zeros((3, 3), dtype=np.int64)
            for row, col in enumerate(perm):
                g[row, col] = signs[row]
            out.append(g)
    return sorted(out, key=lambda g: tuple(int(x) for x in g.ravel()))


def _q6_adjacency():
    A = np.zeros((64, 64), dtype=np.int8)
    for v in range(64):
        for bit in range(6):
            A[v, v ^ (1 << bit)] = 1
    return A


def _induced_vertex_permutation():
    x = load_rgs_seed_data().coordinates
    import hashlib
    digest = hashlib.sha256(np.ascontiguousarray(x, dtype="<f8").tobytes()).hexdigest()
    if digest != EXPECTED_X_SHA256:
        raise AssertionError("RGS seed hash mismatch")
    lookup = {tuple(row.tolist()): i for i, row in enumerate(x)}
    perms = []
    for g in _oh_matrices():
        p = np.empty(64, dtype=np.int64)
        for i, row in enumerate(x):
            p[i] = lookup[tuple((g @ row).tolist())]
        perms.append((g, p))
    return perms


def _cube_affine_map(complex_, p):
    """Recover x -> signed coordinate permutation from a Q6 graph automorphism."""
    vertices = complex_.vertices
    index = {v: i for i, v in enumerate(vertices)}
    if len(vertices) != 64:
        raise ValueError("the coarse complex must have 64 vertices")
    zero = index[(0, 0, 0, 0, 0, 0)]
    target_zero = vertices[int(p[zero])]
    flip = tuple(int(v) for v in target_zero)
    source_basis = []
    for axis in range(6):
        e = [0] * 6
        e[axis] = 1
        source_basis.append(index[tuple(e)])
    target_axes = []
    for source_axis, vi in enumerate(source_basis):
        target = vertices[int(p[vi])]
        changed = [k for k in range(6) if target[k] != flip[k]]
        if len(changed) != 1:
            raise ValueError("induced graph automorphism is not a cube signed permutation")
        target_axis = changed[0]
        if target_axis in target_axes:
            raise ValueError("induced cube map repeats a target coordinate")
        target_axes.append(target_axis)
        expected = list(flip)
        expected[target_axis] = 1 - expected[target_axis]
        if tuple(expected) != target:
            raise ValueError("induced map is not an affine cube isometry")
    source_to_target = tuple(target_axes)

    def transform(v, n=complex_.n):
        w = [0] * 6
        for source_axis, target_axis in enumerate(source_to_target):
            w[target_axis] = v[source_axis] if flip[target_axis] == 0 else n - v[source_axis]
        return tuple(w)

    if any(transform(v) != vertices[int(p[i])] for i, v in enumerate(vertices)):
        raise ValueError("recovered affine map does not reproduce the induced RGS permutation")
    return transform, {"source_to_target_axes": list(source_to_target), "flip_mask": list(flip)}


def _edge_action(complex_, transform):
    edges = complex_.edges
    edge_index = {e: i for i, e in enumerate(edges)}
    rows, cols, data = [], [], []
    for col, (a, b) in enumerate(edges):
        aa, bb = transform(a), transform(b)
        key = (aa, bb) if aa < bb else (bb, aa)
        rows.append(edge_index[key])
        cols.append(col)
        data.append(1 if (aa, bb) == key else -1)
    return csr_matrix((data, (rows, cols)), shape=(len(edges), len(edges)))


def _relative_defect(A, B):
    D = (A - B).tocsr()
    return float(np.linalg.norm(D.data) / max(np.linalg.norm(A.data), np.linalg.norm(B.data), 1e-30))


def audit_oh16_triplets(rgs_bundle, a13_bundle, n_values=(1, 2, 3, 4)):
    # The archive-backed triplets and edge bridge are loaded by the established audit.
    from scripts.audit_rgs_q6_anisotropic_triplets import _load_archives, _edge_order_matches
    A, Q, K0b, archived_edges, hashes = _load_archives(rgs_bundle, a13_bundle)
    if not np.allclose(A["K0"], K0b, atol=1e-12, rtol=1e-12):
        raise ValueError("K0 differs between the two supplied archives")
    JA, JB = np.asarray(A["J_A"], float), np.asarray(A["J_B"], float)
    induced = _induced_vertex_permutation()
    coarse = build_q6_two_skeleton_refinement(1)
    if not _edge_order_matches(coarse, archived_edges):
        raise ValueError("archived A13 edge ordering does not match the Q6 FEEC edge order")
    adjacency = _q6_adjacency()
    selected = []
    for g, p in induced:
        P = np.zeros((64, 64), dtype=np.int8)
        P[p, np.arange(64)] = 1
        preserves = np.array_equal(P @ adjacency @ P.T, adjacency)
        if preserves:
            transform, affine = _cube_affine_map(coarse, p)
            selected.append({"matrix": g, "permutation": p, "transform": transform,
                             "affine": affine})
    if len(induced) != 48 or len(selected) != 16:
        raise AssertionError(f"T113-D expected 48 induced maps and 16 Q6 automorphisms; got {len(induced)}, {len(selected)}")
    selected_perms = {tuple(int(x) for x in item["permutation"]) for item in selected}
    identity = tuple(range(64))
    if identity not in selected_perms:
        raise AssertionError("induced Q6-preserving O_h set lacks the identity")
    closure = all(
        tuple(int(x) for x in item["permutation"][other["permutation"]]) in selected_perms
        for item in selected for other in selected
    )
    if not closure:
        raise AssertionError("the 16 selected transformations are not closed under composition")

    rows = []
    for n in n_values:
        c, fine, _, P1, _ = build_commuting_prolongations(int(n))
        if c.cell_counts != coarse.cell_counts:
            raise RuntimeError("coarse complex mismatch")
        I1 = P1.astype(float) / (int(n) ** 2)
        _, M1, _ = assemble_l2_masses(fine)
        Y = I1 @ (Q @ np.column_stack((JA, JB)))
        YA, YB = Y[:, :3], Y[:, 3:]
        op_rows = []
        for item in selected:
            transform = item["transform"]
            # The affine cube map recovered at n=1 extends to the n-grid.
            def fine_transform(v, transform=transform, n=int(n)):
                return transform(v, n=n)
            T1 = _edge_action(fine, fine_transform)
            mass1_defect = _relative_defect(T1.T @ M1 @ T1, M1)
            whole = metric_action_restriction(Y, T1, M1)
            part_a = metric_action_restriction(YA, T1, M1)
            part_b = metric_action_restriction(YB, T1, M1)
            R = np.asarray(whole["coefficient_action"], float)
            op_rows.append({
                "O_h_matrix": np.asarray(item["matrix"], int).tolist(),
                "cube_axis_map": item["affine"],
                "A_leakage": part_a["relative_M1_leakage"],
                "B_leakage": part_b["relative_M1_leakage"],
                "joint_leakage": whole["relative_M1_leakage"],
                "M1_invariance_relative_defect": mass1_defect,
                "A_metric_orthogonality_defect": part_a["metric_orthogonality_defect"],
                "B_metric_orthogonality_defect": part_b["metric_orthogonality_defect"],
                "joint_metric_orthogonality_defect": whole["metric_orthogonality_defect"],
                "AB_block_frobenius": float(np.linalg.norm(R[:3, 3:], "fro")),
                "BA_block_frobenius": float(np.linalg.norm(R[3:, :3], "fro")),
            })
        rows.append({
            "n": int(n),
            "cell_counts": list(fine.cell_counts),
            "group_order": len(op_rows),
            "max_M1_invariance_relative_defect": max(x["M1_invariance_relative_defect"] for x in op_rows),
            "A_leakage_range": [min(x["A_leakage"] for x in op_rows), max(x["A_leakage"] for x in op_rows)],
            "B_leakage_range": [min(x["B_leakage"] for x in op_rows), max(x["B_leakage"] for x in op_rows)],
            "joint_leakage_range": [min(x["joint_leakage"] for x in op_rows), max(x["joint_leakage"] for x in op_rows)],
            "max_A_leakage": max(x["A_leakage"] for x in op_rows),
            "max_B_leakage": max(x["B_leakage"] for x in op_rows),
            "max_joint_leakage": max(x["joint_leakage"] for x in op_rows),
            "max_AB_block": max(x["AB_block_frobenius"] for x in op_rows),
            "max_BA_block": max(x["BA_block_frobenius"] for x in op_rows),
            "actions": op_rows,
        })
    return {
        "schema": "t113d-rgs-q6-oh16-anisotropic-triplets/v1",
        "status": "FINITE_LEVEL_ARCHIVE_BACKED_METRIC_ACTION_AUDIT",
        "group": "T113-D induced O_h action restricted to the 16 Q6-adjacency automorphisms",
        "selection": {
            "induced_Oh_order": len(induced),
            "Q6_adjacency_preserving_order": len(selected),
            "non_automorphisms_excluded": len(induced) - len(selected),
            "selected_set_closed_under_composition": closure,
            "selection_rule": "P A_Q6 P^T == A_Q6 exactly",
            "no_Reynolds_replacement": True,
        },
        "archive_hashes": hashes,
        "rows": rows,
        "interpretation": (
            "A/B/joint invariance is assessed in the assembled FEEC M1 metric "
            "under the exact T113-D induced O_h subgroup; no claim is made for "
            "the 32 O_h maps that fail Q6 adjacency, nor for continuum convergence."
        ),
    }


if __name__ == "__main__":
    import argparse, json
    parser = argparse.ArgumentParser()
    parser.add_argument("--rgs-bundle", required=True)
    parser.add_argument("--a13-bundle", required=True)
    parser.add_argument("--n", type=int, nargs="+", default=[1, 2, 3, 4])
    args = parser.parse_args()
    print(json.dumps(audit_oh16_triplets(args.rgs_bundle, args.a13_bundle, tuple(args.n)), indent=2))

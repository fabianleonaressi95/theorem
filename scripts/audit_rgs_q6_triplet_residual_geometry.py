"""Resolve the RGS Q6 codifferential fine-scale residual by edge source and face intersections.

The audit is finite-level and uses the existing intrinsic Q6 FEEC masses and
commuting prolongations. Local face contributions are split by their source
fine edge, then projected M0-orthogonally away from im(I0). Parent-face
contributions are grouped by their original Q6 square and their mutual Gram
products classified by shared coarse edge, shared coarse vertex, or disjoint.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import numpy as np
from scipy.sparse.linalg import splu

from scripts.audit_rgs_q6_triplet_codifferential import load_archived_triplets
from scripts.audit_q6_feec_commuting_prolongation import build_commuting_prolongations
from scripts.audit_q6_feec_mass_isometry import assemble_l2_masses


_LOCAL_M1 = np.array([
    [1/3, 1/6, 0, 0],
    [1/6, 1/3, 0, 0],
    [0, 0, 1/3, 1/6],
    [0, 0, 1/6, 1/3],
], dtype=float)


def _edge_key(a, b):
    return (a, b) if a < b else (b, a)


def _face_parent_key(face, n):
    axes = tuple(k for k in range(6)
                 if len({v[k] for v in face}) > 1)
    fixed_axes = [k for k in range(6) if k not in axes]
    fixed = tuple(face[0][k] // n for k in fixed_axes)
    return axes, fixed


def _parent_face_corners(key):
    axes, fixed = key
    fixed_axes = [k for k in range(6) if k not in axes]
    corners = set()
    for bits in ((0, 0), (0, 1), (1, 0), (1, 1)):
        vertex = [0] * 6
        for axis, value in zip(fixed_axes, fixed):
            vertex[axis] = value
        for axis, value in zip(axes, bits):
            vertex[axis] = value
        corners.add(tuple(vertex))
    return corners


def classify_parent_face_intersection(face_a, face_b):
    """Return shared_edge, shared_vertex, or disjoint from coarse corner sets."""
    count = len(set(face_a) & set(face_b))
    if count == 2:
        return "shared_edge"
    if count == 1:
        return "shared_vertex"
    if count == 0:
        return "disjoint"
    raise ValueError(f"invalid intersection of two distinct square faces: {count} corners")


def _inverse_sqrt_psd(matrix, relative_tol=1e-12):
    values, vectors = np.linalg.eigh((matrix + matrix.T) * 0.5)
    cutoff = max(float(values.max()) * relative_tol, 1e-14)
    keep = values > cutoff
    if not np.any(keep):
        raise ValueError("Gram block has zero numerical rank")
    return vectors[:, keep] @ np.diag(1.0 / np.sqrt(values[keep])) @ vectors[:, keep].T


def _m0_projected_residual(rhs, mass_lu, projection_lu, I0, M0):
    fine_codiff = mass_lu.solve(rhs)
    coefficients = projection_lu.solve(np.asarray(I0.T @ (M0 @ fine_codiff)))
    return fine_codiff - I0 @ coefficients


def _gram(A, B, M0):
    return np.asarray(A.T @ (M0 @ B), dtype=float)


def _block_traces(matrix):
    return {
        "AA_trace": float(np.trace(matrix[:3, :3])),
        "AB_trace": float(np.trace(matrix[:3, 3:])),
        "BA_trace": float(np.trace(matrix[3:, :3])),
        "BB_trace": float(np.trace(matrix[3:, 3:])),
        "frobenius_norm": float(np.linalg.norm(matrix, "fro")),
    }


def audit_residual_geometry(rgs_bundle, a13_bundle, n_values=(2, 3, 4)):
    YA, YB, provenance = load_archived_triplets(rgs_bundle, a13_bundle)
    Y = np.column_stack((YA, YB))
    rows = []

    for n in n_values:
        coarse, fine, P0, P1, _ = build_commuting_prolongations(int(n))
        I0 = P0.astype(float) / (n * n)
        I1 = P1.astype(float) / (n * n)
        M0, M1, _ = assemble_l2_masses(fine)
        X = I1 @ Y
        vertex_index = {v: i for i, v in enumerate(fine.vertices)}
        edge_index = {e: i for i, e in enumerate(fine.edges)}

        # Split d0.T M1 X into local square contributions, then into
        # individual source-edge contributions within each local square.
        parent_rhs = {}
        edge_rhs = {
            "coarse_1_skeleton": np.zeros((len(fine.vertices), 6)),
            "face_interior": np.zeros((len(fine.vertices), 6)),
        }
        local_rhs_sum = np.zeros((len(fine.vertices), 6))

        for face in fine.faces:
            p00, p10, p11, p01 = face
            corners = (p00, p10, p11, p01)
            vertex_ids = np.asarray([vertex_index[p] for p in corners], dtype=int)
            local_edges = (
                (p00, p10), (p01, p11), (p00, p01), (p10, p11)
            )
            edge_ids, signs = [], []
            for a, b in local_edges:
                key = _edge_key(a, b)
                edge_ids.append(edge_index[key])
                signs.append(1.0 if (a, b) == key else -1.0)
            edge_ids = np.asarray(edge_ids, dtype=int)
            signs = np.asarray(signs)
            local_mass = _LOCAL_M1 * signs[:, None] * signs[None, :]
            local_values = signs[:, None] * X[edge_ids, :]
            local_flux = local_mass @ local_values

            incidence = np.zeros((4, 4), dtype=float)
            for k, (a, b) in enumerate(local_edges):
                incidence[k, corners.index(a)] = -1.0
                incidence[k, corners.index(b)] = 1.0
            local_vertex_rhs = incidence.T @ local_flux
            local_rhs = np.zeros_like(local_rhs_sum)
            local_rhs[vertex_ids, :] = local_vertex_rhs
            local_rhs_sum += local_rhs

            parent = _face_parent_key(face, n)
            parent_rhs.setdefault(parent, np.zeros_like(local_rhs_sum))
            parent_rhs[parent] += local_rhs

            # Each column of local_flux is the M1 contribution sourced by
            # one local fine edge. Its support is on the original Q6 edge
            # skeleton (zero transverse interior coordinates), or in a
            # parent square's relative interior (one such coordinate).
            for j, (a, b) in enumerate(local_edges):
                source = np.zeros_like(local_rhs_sum)
                source[vertex_ids, :] = incidence[j, :, None] * local_flux[j, None, :]
                axis = next(k for k in range(6) if a[k] != b[k])
                transverse_interior = sum(
                    1 for k in range(6) if k != axis and 0 < a[k] < n
                )
                if transverse_interior == 0:
                    edge_rhs["coarse_1_skeleton"] += source
                elif transverse_interior == 1:
                    edge_rhs["face_interior"] += source
                else:
                    raise ValueError("fine edge lies outside the Q6 two-skeleton strata")

        exact_rhs = np.asarray(fine.d0.T @ (M1 @ X))
        source_rhs_error = float(np.linalg.norm(local_rhs_sum - exact_rhs))
        if source_rhs_error > 1e-9 * max(1.0, np.linalg.norm(exact_rhs)):
            raise AssertionError(f"local face RHS does not reconstruct d0.T M1 X: {source_rhs_error}")

        mass_lu = splu(M0.tocsc())
        projection_lu = splu((I0.T @ (M0 @ I0)).tocsc())
        Rperp = _m0_projected_residual(exact_rhs, mass_lu, projection_lu, I0, M0)
        Rgram = _gram(Rperp, Rperp, M0)

        # Edge-source stratum split.
        edge_residuals = {
            key: _m0_projected_residual(rhs, mass_lu, projection_lu, I0, M0)
            for key, rhs in edge_rhs.items()
        }
        edge_gram = {
            a: {b: _gram(edge_residuals[a], edge_residuals[b], M0).tolist()
                for b in edge_residuals}
            for a in edge_residuals
        }
        Gcc = np.asarray(edge_gram["coarse_1_skeleton"]["coarse_1_skeleton"])
        Gff = np.asarray(edge_gram["face_interior"]["face_interior"])
        Gcf = np.asarray(edge_gram["coarse_1_skeleton"]["face_interior"])
        canonical = np.linalg.svd(
            _inverse_sqrt_psd(Gcc) @ Gcf @ _inverse_sqrt_psd(Gff),
            compute_uv=False,
        )
        edge_reconstruction_error = float(np.linalg.norm(
            edge_residuals["coarse_1_skeleton"]
            + edge_residuals["face_interior"] - Rperp
        ))
        edge_total_gram = Gcc + Gff + Gcf + Gcf.T

        # Parent-square split and Gram interactions by coarse intersection.
        parent_keys = sorted(parent_rhs)
        parent_residuals = [
            _m0_projected_residual(parent_rhs[key], mass_lu, projection_lu, I0, M0)
            for key in parent_keys
        ]
        parent_corners = [_parent_face_corners(key) for key in parent_keys]
        self_gram = np.zeros((6, 6), dtype=float)
        for value in parent_residuals:
            self_gram += _gram(value, value, M0)
        categories = {
            key: {"count": 0, "cross_gram": np.zeros((6, 6)),
                  "signed_trace_sum": 0.0, "absolute_trace_sum": 0.0,
                  "trace_square_sum": 0.0}
            for key in ("shared_edge", "shared_vertex", "disjoint")
        }
        for i in range(len(parent_residuals)):
            for j in range(i + 1, len(parent_residuals)):
                category = classify_parent_face_intersection(
                    parent_corners[i], parent_corners[j]
                )
                cross = _gram(parent_residuals[i], parent_residuals[j], M0)
                item = categories[category]
                trace = float(np.trace(cross))
                item["count"] += 1
                item["cross_gram"] += cross
                item["signed_trace_sum"] += trace
                item["absolute_trace_sum"] += abs(trace)
                item["trace_square_sum"] += trace * trace
        parent_cross_sum = sum(
            (item["cross_gram"] for item in categories.values()),
            np.zeros((6, 6)),
        )
        parent_total_gram = self_gram + parent_cross_sum + parent_cross_sum.T
        parent_reconstruction = sum(parent_residuals, np.zeros_like(Rperp))

        category_report = {}
        for key, item in categories.items():
            category_report[key] = {
                "unordered_face_pairs": int(item["count"]),
                "cross_gram_sum": item["cross_gram"].tolist(),
                "cross_gram_blocks": _block_traces(item["cross_gram"]),
                "signed_trace_sum": float(item["signed_trace_sum"]),
                "absolute_trace_sum": float(item["absolute_trace_sum"]),
                "rms_pair_trace": float(np.sqrt(
                    item["trace_square_sum"] / max(item["count"], 1)
                )),
            }

        rows.append({
            "n": int(n),
            "fine_cell_counts": list(fine.cell_counts),
            "source_rhs_reconstruction_error": source_rhs_error,
            "Rperp_M0_norm_squared": float(np.trace(Rgram)),
            "edge_source_split": {
                "classes": ["coarse_1_skeleton", "face_interior"],
                "gram_blocks": edge_gram,
                "coarse_1_skeleton_self_energy": float(np.trace(Gcc)),
                "face_interior_self_energy": float(np.trace(Gff)),
                "twice_cross_term": float(2.0 * np.trace(Gcf)),
                "coarse_1_skeleton_fraction_of_total_squared_norm":
                    float(np.trace(Gcc) / np.trace(Rgram)),
                "face_interior_fraction_of_total_squared_norm":
                    float(np.trace(Gff) / np.trace(Rgram)),
                "cross_term_fraction_of_total_squared_norm":
                    float(2.0 * np.trace(Gcf) / np.trace(Rgram)),
                "canonical_correlations": canonical.tolist(),
                "reconstruction_error": edge_reconstruction_error,
                "gram_reconstruction_error": float(np.linalg.norm(
                    edge_total_gram - Rgram, "fro"
                )),
            },
            "parent_face_intersections": {
                "parent_face_count": len(parent_keys),
                "self_gram_sum": self_gram.tolist(),
                "categories": category_report,
                "residual_gram_reconstruction_error": float(np.linalg.norm(
                    parent_total_gram - Rgram, "fro"
                )),
                "residual_vector_reconstruction_error": float(
                    np.linalg.norm(parent_reconstruction - Rperp)
                ),
            },
        })

    return {
        "title": "Geometric source and intersection decomposition of the RGS Q6 FEEC fine-scale codifferential residual",
        "status": "FINITE_LEVEL_NUMERICALLY_REPLAYED; NO CONTINUUM CLAIM",
        "definition": "R_perp=(Id-P_I0) delta_f I1 Y, where P_I0 is the M0-orthogonal projection onto im(I0)",
        "edge_source_classes": {
            "coarse_1_skeleton": "fine source edges with no transverse coordinate strictly inside (0,n); these lie on the original Q6 one-skeleton",
            "face_interior": "fine source edges with exactly one transverse coordinate strictly inside (0,n); these lie in the relative interior of an original Q6 square",
        },
        "parent_face_intersection_classes": {
            "shared_edge": "two distinct original Q6 square faces share exactly two corners",
            "shared_vertex": "two distinct original Q6 square faces share exactly one corner",
            "disjoint": "two distinct original Q6 square faces share no corners",
        },
        "metric": "intrinsic assembled L2 mass M0",
        "provenance": provenance,
        "scope": "Archived six-dimensional RGS triplet space only; this does not test the separate 12+24 cellwise IVM ansatz and does not establish continuum convergence.",
        "rows": rows,
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--rgs-bundle", required=True)
    parser.add_argument("--a13-bundle", required=True)
    parser.add_argument("--n", type=int, nargs="+", default=[2, 3, 4])
    args = parser.parse_args()
    print(json.dumps(audit_residual_geometry(
        args.rgs_bundle, args.a13_bundle, tuple(args.n)
    ), indent=2))

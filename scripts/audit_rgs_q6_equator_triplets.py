#!/usr/bin/env python3
"""Equatorial restriction audit for the archived RGS A/B triplets on Q6.

The archive-derived edge Gram matrices below use the raw Euclidean cochain
inner product. They are diagnostics, NOT the assembled FEEC M1 metric and NOT
physical polarization observables. The script keeps combinatorial Q6
antipodality separate from any geometric Anti-Twin interpretation.
"""
from __future__ import annotations
import argparse, hashlib, io, json, zipfile
from pathlib import Path
import numpy as np


def load_inputs(rgs_bundle: str, a13_bundle: str):
    with zipfile.ZipFile(rgs_bundle) as z:
        arrays = {k: np.load(io.BytesIO(z.read(k + ".npy")), allow_pickle=False)
                   for k in ("J_A", "J_B", "J", "K0")}
        rgs_hash = hashlib.sha256(Path(rgs_bundle).read_bytes()).hexdigest()
    with zipfile.ZipFile(a13_bundle) as z:
        m = np.load(io.BytesIO(z.read(
            "A13_RGS_PSU_QLG_KAGGLE/RGS_PSU_all_matrices.npz")), allow_pickle=False)
        e = np.load(io.BytesIO(z.read(
            "A13_RGS_PSU_QLG_KAGGLE/RGS_PSU_fiber_connection_audit/"
            "psu_fibre_connection_matrices.npz")), allow_pickle=False)
        arrays.update({k: m[k] for k in ("X_Oh_reconstructed", "Q_tangent", "Q6_states")})
        arrays["edges"] = e["edges"]
        a13_hash = hashlib.sha256(Path(a13_bundle).read_bytes()).hexdigest()
    return arrays, {"188D_bundle_sha256": rgs_hash, "A13_bundle_sha256": a13_hash}


def _rank(a, tol=1e-10):
    return int(np.linalg.matrix_rank(a, tol=tol))


def build_equator_data(states: np.ndarray, edges: np.ndarray):
    states = np.asarray(states, dtype=int)
    edges = np.asarray(edges, dtype=int)
    if states.shape != (64, 6) or edges.shape != (192, 3):
        raise ValueError("expected Q6 states (64,6) and oriented edges (192,3)")
    weights = states.sum(axis=1)
    equator = np.flatnonzero(weights == 3)
    lower = np.flatnonzero(weights < 3)
    upper = np.flatnonzero(weights > 3)
    eset, lset = set(equator.tolist()), set(lower.tolist())
    lower_edges, upper_edges, internal_edges = [], [], []
    for k, (a, b, _axis) in enumerate(edges):
        a, b = int(a), int(b)
        if (a in eset) ^ (b in eset):
            other = b if a in eset else a
            (lower_edges if other in lset else upper_edges).append(k)
        elif a in eset and b in eset:
            internal_edges.append(k)
    state_index = {tuple(row.tolist()): i for i, row in enumerate(states)}
    antipode = np.array([state_index[tuple((1 - row).tolist())] for row in states])
    edge_lookup = {tuple(sorted((int(a), int(b)))): k for k, (a, b, _) in enumerate(edges)}
    edge_perm, edge_sign = [], []
    for a, b, _ in edges:
        aa, bb = int(antipode[int(a)]), int(antipode[int(b)])
        k = edge_lookup[tuple(sorted((aa, bb)))]
        ca, cb = map(int, edges[k, :2])
        edge_perm.append(k)
        edge_sign.append(1 if (ca, cb) == (aa, bb) else -1)
    return {
        "weights": weights, "equator_vertices": equator, "lower_vertices": lower,
        "upper_vertices": upper, "lower_edges": np.asarray(lower_edges, dtype=int),
        "upper_edges": np.asarray(upper_edges, dtype=int),
        "internal_edges": np.asarray(internal_edges, dtype=int),
        "antipode_vertices": antipode, "antipode_edge_permutation": np.asarray(edge_perm),
        "antipode_edge_sign": np.asarray(edge_sign),
    }


def line_integral_edge_modes(X, Q_tangent, edges, J):
    X = np.asarray(X, float); Q = np.asarray(Q_tangent, float)
    edges = np.asarray(edges, int); J = np.asarray(J, float)
    if X.shape != (64, 3) or Q.shape != (192, 188) or J.shape != (188, 6):
        raise ValueError("unexpected X, Q_tangent, or J dimensions")
    nodal_modes = (Q @ J).reshape(64, 3, 6)
    i, j = edges[:, 0], edges[:, 1]
    midpoint_modes = 0.5 * (nodal_modes[i] + nodal_modes[j])
    return np.einsum("ecm,ec->em", midpoint_modes, X[j] - X[i])


def gram_report(Y: np.ndarray, ids: np.ndarray):
    Z = Y[np.asarray(ids, dtype=int)]
    YA, YB = Z[:, :3], Z[:, 3:]
    GAA, GBB, GAB = YA.T @ YA, YB.T @ YB, YA.T @ YB
    def invsqrt(G):
        w, V = np.linalg.eigh((G + G.T) / 2)
        if w.min() <= 1e-12:
            raise ValueError("restricted triplet Gram is not positive definite")
        return (V / np.sqrt(w)[None, :]) @ V.T
    C = invsqrt(GAA) @ GAB @ invsqrt(GBB)
    return {
        "edge_count": int(len(ids)), "rank_A": _rank(YA), "rank_B": _rank(YB),
        "rank_joint": _rank(Z), "G_AA": GAA.tolist(), "G_BB": GBB.tolist(),
        "G_AB": GAB.tolist(), "normalized_cross_singular_values":
            np.linalg.svd(C, compute_uv=False).tolist(),
        "normalized_cross_frobenius": float(np.linalg.norm(C, "fro")),
    }


def audit(rgs_bundle: str, a13_bundle: str):
    A, hashes = load_inputs(rgs_bundle, a13_bundle)
    if not np.allclose(A["J"], np.column_stack((A["J_A"], A["J_B"])), atol=1e-12, rtol=1e-12):
        raise ValueError("archived J is not [J_A | J_B]")
    q = A["Q_tangent"]
    if not np.allclose(A["K0"], _npz_member(a13_bundle,
            "A13_RGS_PSU_QLG_KAGGLE/RGS_PSU_all_matrices.npz", "K0"), atol=1e-12, rtol=1e-12):
        raise ValueError("K0 differs between RGS and A13 bundles")
    eq = build_equator_data(A["Q6_states"], A["edges"])
    Y = line_integral_edge_modes(A["X_Oh_reconstructed"], q, A["edges"], A["J"])
    if (_rank(Y[:, :3]), _rank(Y[:, 3:]), _rank(Y)) != (3, 3, 6):
        raise ValueError("nodal-to-edge transport does not preserve ranks 3+3")
    low_ids, high_ids = eq["lower_edges"], eq["upper_edges"]
    interface_ids = np.concatenate((low_ids, high_ids))
    perm, sign = eq["antipode_edge_permutation"], eq["antipode_edge_sign"]
    Y_antipodal = sign[:, None] * Y[perm]
    coeff = np.linalg.lstsq(Y, Y_antipodal, rcond=None)[0]
    leakage = float(np.linalg.norm(Y @ coeff - Y_antipodal, "fro") /
                    max(np.linalg.norm(Y_antipodal, "fro"), 1e-30))
    X = A["X_Oh_reconstructed"]; anti = eq["antipode_vertices"]
    geom_anti_residual = float(np.linalg.norm(X[anti] + X) /
                               max(np.linalg.norm(X), 1e-30))
    return {
        "status": "NUMERIC_ARCHIVE_CONDITIONAL_RAW_EDGE_GRAM",
        "scope": "RGS/A13 archive-conditional; raw Euclidean edge-cochain Gram, not assembled FEEC M1; no physical polarization claim.",
        "input_hashes": hashes,
        "combinatorics": {
            "weight_level_counts": {str(k): int(np.sum(eq["weights"] == k)) for k in range(7)},
            "lower_vertices": int(len(eq["lower_vertices"])),
            "equator_vertices": int(len(eq["equator_vertices"])),
            "upper_vertices": int(len(eq["upper_vertices"])),
            "lower_interface_edges": int(len(low_ids)),
            "upper_interface_edges": int(len(high_ids)),
            "equator_internal_Q6_edges": int(len(eq["internal_edges"])),
            "antipode_edge_permutation_bijective": bool(len(set(perm.tolist())) == 192),
            "antipode_edge_orientation_signs": {str(int(k)): int(v) for k,v in zip(*np.unique(sign, return_counts=True))},
            "antipode_swaps_interface_sides": bool(set(perm[low_ids].tolist()) == set(high_ids.tolist()) and set(perm[high_ids].tolist()) == set(low_ids.tolist())),
        },
        "transport": {"Y_shape": list(Y.shape), "rank_A": _rank(Y[:, :3]),
                      "rank_B": _rank(Y[:, 3:]), "rank_joint": _rank(Y),
                      "line_integral": "1/2*(u_i+u_j) dot (X_j-X_i)"},
        "raw_edge_gram": {
            "all_interface": gram_report(Y, interface_ids),
            "lower_interface": gram_report(Y, low_ids),
            "upper_interface": gram_report(Y, high_ids),
        },
        "antipodal_compatibility": {
            "cochain_subspace_relative_leakage": leakage,
            "fitted_6x6_coefficient_action": coeff.tolist(),
            "geometric_embedding_central_inversion_relative_residual": geom_anti_residual,
            "interpretation": "Combinatorial Q6 antipode is exact, but these archived transported modes/coordinates are not shown to intertwine it with geometric central inversion.",
        },
        "epistemic_status": {
            "Q6_equator_counts_and_antipodal_edge_swap": "EXACT_COMBINATORIAL",
            "archived_188D_to_edge_rank_3_plus_3": "NUMERIC_ARCHIVE_CONDITIONAL",
            "equatorial_raw_edge_gram": "NUMERIC_ARCHIVE_CONDITIONAL",
            "FEEC_M1_equatorial_gram": "NOT_COMPUTED",
            "two_triplets_as_physical_polarizations": "OPEN",
        },
    }


def _npz_member(zip_path, archive, key):
    with zipfile.ZipFile(zip_path) as z:
        f = np.load(io.BytesIO(z.read(archive)), allow_pickle=False)
        return f[key]


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--rgs-bundle", required=True); p.add_argument("--a13-bundle", required=True)
    p.add_argument("--output")
    a = p.parse_args(); payload = json.dumps(audit(a.rgs_bundle, a.a13_bundle), indent=2, sort_keys=True)
    if a.output: Path(a.output).write_text(payload + "\n", encoding="utf-8")
    print(payload)

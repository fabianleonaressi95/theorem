#!/usr/bin/env python3
"""Prefixwise audit of the two archive-defined anisotropic RGS cochain sectors.

Input is an NPZ exported by an actually constructed common relative métro.
No synthetic or ambient-link data are accepted as a substitute for that input.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np


def sym(a: np.ndarray) -> np.ndarray:
    return (a + a.T) / 2.0


def invsqrt_spd(g: np.ndarray, tol: float) -> tuple[np.ndarray, np.ndarray]:
    w, v = np.linalg.eigh(sym(g))
    if w[0] <= tol:
        raise ValueError(f"Gram is not positive definite: lambda_min={w[0]:.6e}")
    return (v / np.sqrt(w)[None, :]) @ v.T, w


def sector_block(y: np.ndarray, m1: np.ndarray, a1: np.ndarray,
                 tol: float) -> dict:
    gram = sym(y.T @ m1 @ y)
    rank = int(np.linalg.matrix_rank(gram, tol=tol))
    result = {
        "rank": rank,
        "gram_eigenvalues": np.linalg.eigvalsh(gram).tolist(),
        "active": False,
    }
    if rank != 3:
        return result
    try:
        w, gram_eigs = invsqrt_spd(gram, tol)
    except ValueError:
        return result
    z = y @ w
    h = sym(z.T @ a1 @ z)
    d = h - np.trace(h) / 3.0 * np.eye(3)
    result.update({
        "active": True,
        "gram_eigenvalues": gram_eigs.tolist(),
        "H": h.tolist(),
        "D": d.tolist(),
        "tr_D2": float(np.trace(d @ d)),
        "det_D": float(np.linalg.det(d)),
        "relative_anisotropy": float(
            np.linalg.norm(d, "fro") / max(np.linalg.norm(h, "fro"), 1e-30)
        ),
        "_Z": z,
    })
    return result


def audit_arrays(data: dict[str, np.ndarray], tol: float = 1e-10) -> dict:
    required = {"prefix_ids", "edge_counts", "Y_A", "Y_B", "M1", "A1"}
    missing = required - set(data)
    if missing:
        raise ValueError(f"missing NPZ arrays: {sorted(missing)}")
    ids = np.asarray(data["prefix_ids"], dtype=int)
    counts = np.asarray(data["edge_counts"], dtype=int)
    ya, yb = np.asarray(data["Y_A"], float), np.asarray(data["Y_B"], float)
    m1s, a1s = np.asarray(data["M1"], float), np.asarray(data["A1"], float)
    n = len(ids)
    if n != 305 or counts.shape != (n,) or ya.shape[0] != n or yb.shape != ya.shape:
        raise ValueError("expected 305 prefixes and matching Y_A/Y_B arrays")
    if m1s.shape != (n, ya.shape[1], ya.shape[1]) or a1s.shape != m1s.shape:
        raise ValueError("M1 and A1 must have shape (305, max_edges, max_edges)")
    if np.any(counts <= 0) or np.any(counts > ya.shape[1]):
        raise ValueError("invalid edge_counts")
    if "cochain_commutator_norms" in data:
        comm = np.asarray(data["cochain_commutator_norms"], float)
        if comm.shape != (n, 2):
            raise ValueError("cochain_commutator_norms must have shape (305, 2)")
    else:
        comm = None

    rows = []
    first_joint_active = None
    for i, (prefix, m) in enumerate(zip(ids, counts)):
        sl = slice(0, int(m))
        M, A = sym(m1s[i, sl, sl]), sym(a1s[i, sl, sl])
        if np.linalg.eigvalsh(M)[0] <= tol:
            raise ValueError(f"prefix {prefix}: M1 is not positive definite")
        if np.linalg.eigvalsh(A)[0] < -tol:
            raise ValueError(f"prefix {prefix}: A1 is not positive semidefinite")
        a = sector_block(ya[i, sl, :], M, A, tol)
        b = sector_block(yb[i, sl, :], M, A, tol)
        row = {
            "prefix_id": int(prefix),
            "edge_count": int(m),
            "A": {k: v for k, v in a.items() if not k.startswith("_")},
            "B": {k: v for k, v in b.items() if not k.startswith("_")},
            "joint_rank": int(np.linalg.matrix_rank(
                np.column_stack((ya[i, sl, :], yb[i, sl, :])), tol=tol
            )),
        }
        if a["active"] and b["active"]:
            za, zb = a["_Z"], b["_Z"]
            hab = sym(np.block([
                [np.asarray(a["H"]), za.T @ A @ zb],
                [zb.T @ A @ za, np.asarray(b["H"])],
            ]))
            cross = za.T @ A @ zb
            row.update({
                "cross_energy_block": cross.tolist(),
                "cross_energy_singular_values": np.linalg.svd(
                    cross, compute_uv=False
                ).tolist(),
                "joint_hodge_block": hab.tolist(),
                "joint_hodge_eigenvalues": np.linalg.eigvalsh(hab).tolist(),
            })
            if row["joint_rank"] == 6 and first_joint_active is None:
                first_joint_active = int(prefix)
        if comm is not None:
            row["cochain_commutator_norms_d0_d1"] = comm[i].tolist()
            row["cochain_maps_commute_to_tolerance"] = bool(
                np.max(comm[i]) <= tol
            )
        else:
            row["cochain_map_status"] = "NOT_SUPPLIED; no commuting-map claim"
        rows.append(row)

    return {
        "title": "Q6 Track B prefixwise anisotropic RGS cochain audit",
        "status": "NUMERIC_DIAGNOSTIC_ONLY",
        "prefix_count": len(rows),
        "first_prefix_with_joint_rank_six": first_joint_active,
        "cochain_commutator_data_supplied": comm is not None,
        "rows": rows,
        "limitations": [
            "Input must come from one actually constructed relative triangulation and its cochain restrictions.",
            "This audit does not construct the métro or prove literal vertex-star identities.",
            "Metric/Hodge diagnostics do not certify PL links or induced H0/H1 maps.",
            "A missing or rank-deficient sector is reported, never silently dropped.",
            "Finite-prefix numerical output is not a continuum or representation theorem.",
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True, type=Path,
                        help="NPZ exported from the constructed common relative métro")
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--tolerance", type=float, default=1e-10)
    args = parser.parse_args()
    with np.load(args.input, allow_pickle=False) as z:
        report = audit_arrays({k: z[k] for k in z.files}, args.tolerance)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({
        "prefix_count": report["prefix_count"],
        "first_prefix_with_joint_rank_six": report["first_prefix_with_joint_rank_six"],
        "cochain_commutator_data_supplied": report["cochain_commutator_data_supplied"],
        "output": str(args.output),
    }, indent=2))


if __name__ == "__main__":
    main()

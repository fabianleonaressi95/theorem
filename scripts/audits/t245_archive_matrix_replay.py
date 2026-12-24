#!/usr/bin/env python3
"""T245 Archive Matrix Replay with exact rational failure witnesses and D8 x C2 check.

Verifies the four directed transporter problems over Q:
  - nodal A -> B : D_g Z_A = Z_B R_g
  - nodal B -> A : D_g Z_B = Z_A R_g
  - edge  A -> B : T_g Y_A = Y_B R_g
  - edge  B -> A : T_g Y_B = Y_A R_g
for all 16 elements of the Q6 adjacency-preserving subgroup D8 x C2 < O_h.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import zipfile
from pathlib import Path

import numpy as np
import sympy as sp

REPO = Path(__file__).resolve().parents[2]
if str(REPO) not in sys.path:
    sys.path.insert(0, str(REPO))

from scripts.audit_t245_fibonacci_q6_triplets import (
    EXPECTED_A13_SHA256,
    EXPECTED_RGS_SHA256,
    combinatorial_certificate,
    exact_anisotropy,
    exact_dyadic_matrix,
)
from scripts.audits import rgs_q6_oh16_stabilizer_classification as base


def _group_element_orders(S_mats: list[np.ndarray]) -> dict[int, int]:
    """Compute exact element-order distribution for the 16-element group."""
    I3 = np.eye(3, dtype=int)
    dist: dict[int, int] = {}
    for S in S_mats:
        cur = I3.copy()
        order = 0
        for k in range(1, 17):
            cur = cur @ S
            if np.array_equal(cur, I3):
                order = k
                break
        dist[order] = dist.get(order, 0) + 1
    return dist


def _is_abelian(S_mats: list[np.ndarray]) -> bool:
    for a in S_mats:
        for b in S_mats:
            if not np.array_equal(a @ b, b @ a):
                return False
    return True


def _check_d8_times_c2(S_mats: list[np.ndarray]) -> dict[str, object]:
    """Verify exact group-theoretic invariants of D8 x C2 (order 16, non-abelian).

    Element order distribution of D8 x C2:
      order 1: 1, order 2: 11, order 4: 4.
    (Note: Q8 x C2 has order 1: 1, order 2: 3, order 4: 12; abelian groups fail non-abelian check.)
    """
    orders = _group_element_orders(S_mats)
    non_abelian = not _is_abelian(S_mats)
    has_neg_I = any(np.array_equal(S, -np.eye(3, dtype=int)) for S in S_mats)
    is_d8_c2 = (len(S_mats) == 16) and non_abelian and has_neg_I and (orders == {1: 1, 2: 11, 4: 4})
    return {
        "group_order": len(S_mats),
        "is_non_abelian": non_abelian,
        "contains_central_inversion_minus_I": has_neg_I,
        "element_order_distribution": {str(k): v for k, v in sorted(orders.items())},
        "isomorphic_to_D8_times_C2": is_d8_c2,
    }


def exact_transporter_with_witnesses(
    source_int: np.ndarray,
    target_int: np.ndarray,
    actions: list[np.ndarray],
    S_mats: list[np.ndarray],
) -> dict[str, object]:
    """Test action[g] source = target R_g exactly over Q for all 16 elements.

    Records every successful R_g, and for every failure records R_g (from the
    pivot minor) together with the first nonzero exact rational witness of
    residual = action[g] source - target R_g.
    """
    S = sp.Matrix([[int(x) for x in row] for row in np.asarray(source_int, dtype=object).tolist()])
    Tgt = sp.Matrix([[int(x) for x in row] for row in np.asarray(target_int, dtype=object).tolist()])
    piv = Tgt.T.rref()[1]
    if len(piv) != Tgt.cols:
        raise ValueError("target frame is not full column rank")
    minor = Tgt[list(piv), :]
    minor_inv = minor.inv()

    successes = []
    failures = []
    for idx, action in enumerate(actions):
        A_sp = sp.Matrix(action.tolist())
        AS = A_sp * S
        R = minor_inv * AS[list(piv), :]
        residual = AS - Tgt * R
        R_str = [[str(R[i, j]) for j in range(R.cols)] for i in range(R.rows)]

        witness = None
        for r_i in range(residual.rows):
            for c_j in range(residual.cols):
                val = residual[r_i, c_j]
                if val != 0:
                    witness = {
                        "row": int(r_i),
                        "col": int(c_j),
                        "exact_rational_value": str(val),
                    }
                    break
            if witness is not None:
                break

        entry = {
            "element_index": idx,
            "S_3x3": S_mats[idx].tolist(),
            "R_g_exact": R_str,
        }
        if witness is None:
            successes.append(entry)
        else:
            entry["failure_witness"] = witness
            failures.append(entry)

    return {
        "pivot_rows": [int(p) for p in piv],
        "success_count": len(successes),
        "failure_count": len(failures),
        "successes": successes,
        "failures": failures,
    }


def run_replay(rgs_bundle: Path, a13_bundle: Path) -> dict[str, object]:
    rgs_hash = hashlib.sha256(rgs_bundle.read_bytes()).hexdigest()
    a13_hash = hashlib.sha256(a13_bundle.read_bytes()).hexdigest()
    if rgs_hash != EXPECTED_RGS_SHA256 or a13_hash != EXPECTED_A13_SHA256:
        raise ValueError(
            f"SHA-256 mismatch: got rgs={rgs_hash}, a13={a13_hash}"
        )

    with zipfile.ZipFile(rgs_bundle) as z:
        JA = np.load(z.open("J_A.npy"), allow_pickle=False)
        JB = np.load(z.open("J_B.npy"), allow_pickle=False)
        K0 = np.load(z.open("K0.npy"), allow_pickle=False)
    with zipfile.ZipFile(a13_bundle) as z:
        m = np.load(z.open(base.MATRIX_NPZ), allow_pickle=False)
        f = np.load(z.open(base.FIBRE_NPZ), allow_pickle=False)
        X = m["X_Oh_reconstructed"]
        Q = m["Q_tangent"]
        Adj = m["Q6_adjacency"]
        edges = f["edges"].astype(int)

    if JA.shape != (188, 3) or JB.shape != (188, 3) or K0.shape != (188, 188):
        raise ValueError("unexpected 188D bundle shapes")
    if Q.shape != (192, 188) or X.shape != (64, 3) or edges.shape != (192, 3):
        raise ValueError("unexpected A13 bundle shapes")

    full = []
    for S in base.signed_perms():
        p = base.perm_map(X, S)
        if p is not None:
            full.append((S, p))
    G = [(S, p) for S, p in full if np.array_equal(Adj[np.ix_(p, p)], Adj)]
    if (len(full), len(G)) != (48, 16):
        raise AssertionError(f"expected (48, 16), got {(len(full), len(G))}")

    S_mats = [S for S, _ in G]
    group_cert = _check_d8_times_c2(S_mats)
    if not group_cert["isomorphic_to_D8_times_C2"]:
        raise AssertionError(f"group of order 16 is not D8 x C2: {group_cert}")

    Ds = [base.vertex_lift(S, p) for S, p in G]
    Ts = [base.edge_lift(p, edges) for S, p in G]

    Qz, k_q = base.dyadic_int(Q)
    Jz, k_j = base.dyadic_int(np.column_stack((JA, JB)))
    Xz, k_x = base.dyadic_int(X)
    Z = Qz @ Jz

    B = np.zeros((192, 192), dtype=object)
    for eidx, (i, j) in enumerate(edges[:, :2]):
        for c in range(3):
            dx = int(Xz[j, c] - Xz[i, c])
            B[eidx, 3 * i + c] = dx
            B[eidx, 3 * j + c] = dx
    for D, T in zip(Ds, Ts):
        if not np.array_equal(B @ D, T @ B):
            raise AssertionError("chain-map identity B D_g = T_g B failed")
    Y = B @ Z

    nodal_A_to_B = exact_transporter_with_witnesses(Z[:, :3], Z[:, 3:], Ds, S_mats)
    nodal_B_to_A = exact_transporter_with_witnesses(Z[:, 3:], Z[:, :3], Ds, S_mats)
    edge_A_to_B = exact_transporter_with_witnesses(Y[:, :3], Y[:, 3:], Ts, S_mats)
    edge_B_to_A = exact_transporter_with_witnesses(Y[:, 3:], Y[:, :3], Ts, S_mats)

    JAq = exact_dyadic_matrix(JA)
    JBq = exact_dyadic_matrix(JB)
    K0q = exact_dyadic_matrix(K0)
    HAq = JAq.T * K0q * JAq
    HBq = JBq.T * K0q * JBq
    CABq = JAq.T * K0q * JBq
    JABq = JAq.row_join(JBq)
    joint_rank_exact = int(JABq.rank())
    cross_euclidean_exact = JAq.T * JBq

    def matrix_strings(M: sp.Matrix) -> list[list[str]]:
        return [[str(M[i, j]) for j in range(M.cols)] for i in range(M.rows)]

    return {
        "title": "T245 Exact Archive Matrix Replay",
        "epistemic_classification": {
            "sha256_verification": "EXACT_CERTIFICATE",
            "group_D8_times_C2_structure": "EXACT_CERTIFICATE",
            "chain_map_BD_equals_TB": "EXACT_CERTIFICATE",
            "transporter_tests_over_Q": "EXACT_CERTIFICATE",
            "anisotropy_eigenvalues_float": "NUMERIC",
            "physical_or_antitwin_interpretation": "OPEN",
        },
        "archive_sha256": {
            "188D_FINAL_BUNDLE.zip": rgs_hash,
            "A13_RGS_PSU_QLG_KAGGLE_BUNDLE.zip": a13_hash,
        },
        "dyadic_scaling_exponents": {"Q_tangent": k_q, "J_AB": k_j, "X_Oh": k_x},
        "full_point_group_order": len(full),
        "q6_preserving_subgroup": group_cert,
        "transporter_results": {
            "nodal_A_to_B": nodal_A_to_B,
            "nodal_B_to_A": nodal_B_to_A,
            "edge_A_to_B": edge_A_to_B,
            "edge_B_to_A": edge_B_to_A,
        },
        "transporter_summary": {
            "nodal_A_to_B": nodal_A_to_B["success_count"],
            "nodal_B_to_A": nodal_B_to_A["success_count"],
            "edge_A_to_B": edge_A_to_B["success_count"],
            "edge_B_to_A": edge_B_to_A["success_count"],
        },
        "actual_archived_triplets": {
            "A": exact_anisotropy(HAq),
            "B": exact_anisotropy(HBq),
            "cross_energy_block_CAB_exact": matrix_strings(CABq),
            "euclidean_cross_gram_JATJB_exact": matrix_strings(cross_euclidean_exact),
            "joint_rank_exact": joint_rank_exact,
        },
        "combinatorics": combinatorial_certificate(),
    }


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--rgs-bundle", type=Path, required=True)
    ap.add_argument("--a13-bundle", type=Path, required=True)
    ap.add_argument("--output", type=Path, default=REPO / "reports" / "T245_ARCHIVE_MATRIX_REPLAY.json")
    args = ap.parse_args()
    result = run_replay(args.rgs_bundle, args.a13_bundle)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print("transporter_summary:", result["transporter_summary"])
    print("q6_preserving_subgroup:", result["q6_preserving_subgroup"])
    print("wrote", args.output)


if __name__ == "__main__":
    main()

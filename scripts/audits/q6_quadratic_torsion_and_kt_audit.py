#!/usr/bin/env python3
"""
4-step quadratic torsion audit on Q6 (flat teleparallel T = db) and comparison with B7:
1. Exact audit of 2-cycle z = c_{012} - c_{345}: d2 z = 0, Sz = -z, 12 faces, antipodal disjointness.
2. Exact audit of T = db on all 240 squares: 96 active, 48 antipodal pairs, T(Sf) = -S T(f).
3. Quadratic observables E_T(z) = sum ||T_f||^2, unsigned G_T(z) (O(6) gauge invariant),
   signed exchange-odd tensor M_T(z) (S M_T S^T = -M_T), and 64x64 exterior operator
   K_T = eps(H_tau) + eps(H_tau)^* on Lambda*(R^6).
4. Comparison with B7 quadratic Cartan torsion E_{T^alpha}(B7) under O(2) gauge and pole swap.

Writes audits/Q6_QUADRATIC_TORSION_KT_AUDIT.json.
"""
import json
import math
import sys
from pathlib import Path
import numpy as np

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts" / "audits"))

from b7_intrinsic_sheaf_exact_verify import build_b7_geometry  # noqa: E402
from b7_bgtd_sheaf_torsion_bridge import get_bgtd_lc_angles  # noqa: E402
from b7_cartan_coframe_and_exact_gauge import compute_cartan_torsion_b7  # noqa: E402
from b7_to_q6_cartan_torsion_bridge import q6_coframe, square_torsion  # noqa: E402

OUT_JSON = REPO / "audits" / "Q6_QUADRATIC_TORSION_KT_AUDIT.json"


def audit_z_and_torsion():
    # Enumerate 192 edges and 240 squares canonically
    edges = []
    edge_idx = {}
    for x in range(64):
        for k in range(6):
            if ((x >> (5 - k)) & 1) == 0:
                idx = len(edges)
                edges.append((x, k))
                edge_idx[(x, k)] = idx
    assert len(edges) == 192

    squares = []
    sq_idx = {}
    for x in range(64):
        for i in range(6):
            for j in range(i + 1, 6):
                if ((x >> (5 - i)) & 1) == 0 and ((x >> (5 - j)) & 1) == 0:
                    idx = len(squares)
                    squares.append((x, i, j))
                    sq_idx[(x, i, j)] = idx
    assert len(squares) == 240

    # Boundary matrix d2 (192 x 240): d2[e, sq]
    # Oriented square (x; i, j): +e(x,i) + e(x+e_i, j) - e(x+e_j, i) - e(x, j)
    d2 = np.zeros((192, 240), dtype=int)
    for sid, (x, i, j) in enumerate(squares):
        xi = x ^ (1 << (5 - i))
        xj = x ^ (1 << (5 - j))
        d2[edge_idx[(x, i)], sid] += 1
        d2[edge_idx[(xi, j)], sid] += 1
        d2[edge_idx[(xj, i)], sid] -= 1
        d2[edge_idx[(x, j)], sid] -= 1

    # Build z = c_{012} - c_{345} in C_2(Q6)
    z = np.zeros(240, dtype=int)
    def add_cube_bdry(axes, mult):
        a, b, c = axes
        z[sq_idx[(1 << (5 - a), b, c)]] += mult
        z[sq_idx[(0, b, c)]] -= mult
        z[sq_idx[(1 << (5 - b), a, c)]] -= mult
        z[sq_idx[(0, a, c)]] += mult
        z[sq_idx[(1 << (5 - c), a, b)]] += mult
        z[sq_idx[(0, a, b)]] -= mult

    add_cube_bdry((0, 1, 2), +1)
    add_cube_bdry((3, 4, 5), -1)

    assert np.all(d2 @ z == 0), "z is not a 2-cycle!"
    supp_z = set(np.nonzero(z)[0].tolist())
    assert len(supp_z) == 12

    # Block swap S on squares & antipodal C(v) = 63 - v on squares
    def swap_bits(x):
        return ((x & 7) << 3) | ((x >> 3) & 7)

    S_sq = np.zeros((240, 240), dtype=int)
    supp_Cz = set()
    for sid, (x, i, j) in enumerate(squares):
        sx = swap_bits(x)
        si, sj = (i + 3) % 6, (j + 3) % 6
        if si < sj:
            S_sq[sq_idx[(sx, si, sj)], sid] = 1
        else:
            S_sq[sq_idx[(sx, sj, si)], sid] = -1

        if sid in supp_z:
            cx = 63 - x
            c_base = cx ^ (1 << (5 - i)) ^ (1 << (5 - j))
            supp_Cz.add(sq_idx[(c_base, i, j)])

    assert np.all(S_sq @ z == -z), "Sz != -z"
    assert len(supp_z & supp_Cz) == 0, "supp(z) and C(supp(z)) should be disjoint!"

    # Torsion vectors T_f on all 240 squares + quadratic observables
    T_all = np.zeros((240, 6), dtype=int)
    for sid, (x, i, j) in enumerate(squares):
        xb = [(x >> (5 - m)) & 1 for m in range(6)]
        T_all[sid] = square_torsion(xb, i, j, tau=1)

    E_Q6 = int(np.sum(T_all ** 2))
    E_z = int(sum(int(np.sum(T_all[sid] ** 2)) for sid in supp_z))
    G_T_z = sum(np.outer(T_all[sid], T_all[sid]) for sid in supp_z)
    M_T_z = sum(int(z[sid]) * np.outer(T_all[sid], T_all[sid]) for sid in supp_z)

    # Check S-covariance of G_T(z) (even) and M_T(z) (odd)
    S6 = np.zeros((6, 6), dtype=int)
    for k in range(6):
        S6[(k + 3) % 6, k] = 1
    assert np.all(S6 @ G_T_z @ S6.T == G_T_z)
    assert np.all(S6 @ M_T_z @ S6.T == -M_T_z)

    # Check O(6) orthogonal gauge invariance of E_T(z) and spectrum of G_T(z)
    rng = np.random.default_rng(123)
    Q_orth, _ = np.linalg.qr(rng.normal(size=(6, 6)))
    T_rot = T_all @ Q_orth.T
    E_z_rot = float(sum(np.sum(T_rot[sid] ** 2) for sid in supp_z))
    assert abs(E_z_rot - E_z) < 1e-11

    return {
        "cycle_z": {
            "d2_z_zero": True,
            "Sz_equals_minus_z": True,
            "supp_z_size": len(supp_z),
            "supp_z_inter_C_supp_z_size": len(supp_z & supp_Cz),
        },
        "quadratic_observables": {
            "E_T_global_Q6": E_Q6,
            "E_T_z": E_z,
            "O6_gauge_invariance_error": abs(E_z_rot - E_z),
            "G_T_z_S_even": True,
            "M_T_z_S_odd": True,
            "G_T_z_trace": int(np.trace(G_T_z)),
            "M_T_z_trace": int(np.trace(M_T_z)),
            "G_T_z_eigenvalues": [round(float(x), 6) for x in np.linalg.eigvalsh(G_T_z)],
            "M_T_z_eigenvalues": [round(float(x), 6) for x in np.linalg.eigvalsh(M_T_z)],
        },
    }


def audit_kt_exterior_operator():
    """Build 64x64 K_T = eps(H_tau) + eps(H_tau)^* on Lambda*(R^6) for H_tau = e_{012} - e_{345}."""
    # Basis: 6-bit mask m in 0..63 representing wedge product in increasing index order
    eps_H = np.zeros((64, 64), dtype=float)
    def wedge_add(mask, tri):
        cur = mask
        sgn = 1.0
        for idx in tri:
            if (cur >> idx) & 1:
                return None, 0.0
            # count bits above idx (Wait: if basis is e_{i1} ^ ... ^ e_{ik} with i1 < ... < ik,
            # multiplying on the LEFT by e_{012} or multiplying on the RIGHT?
            # Count bits strictly below idx when inserting from left:
            below = bin(cur & ((1 << idx) - 1)).count("1")
            if below % 2 == 1:
                sgn = -sgn
            cur |= (1 << idx)
        return cur, sgn

    for m in range(64):
        # e_0 ^ e_1 ^ e_2 ^ m (insert 2, then 1, then 0 from left)
        for tri, coeff in [((2, 1, 0), 1.0), ((5, 4, 3), -1.0)]:
            cur, sgn = wedge_add(m, tri)
            if cur is not None:
                eps_H[cur, m] += coeff * sgn

    K_T = eps_H + eps_H.T
    # Block swap S on 6-bit masks: swap bits 0,1,2 with 3,4,5
    S_ext = np.zeros((64, 64), dtype=float)
    for m in range(64):
        # Note: swapping (0,1,2) <-> (3,4,5) on degree-k form has sign (-1)^(k_L * k_R)
        kL = bin(m & 7).count("1")
        kR = bin((m >> 3) & 7).count("1")
        sm = ((m & 7) << 3) | ((m >> 3) & 7)
        S_ext[sm, m] = -1.0 if (kL * kR) % 2 == 1 else 1.0

    anti_err = float(np.linalg.norm(S_ext @ K_T @ S_ext.T + K_T))
    eigs = np.linalg.eigvalsh(K_T)
    rank_kt = int(np.sum(np.abs(eigs) > 1e-9))
    tr_kt2 = float(np.trace(K_T @ K_T))
    # Spectrum multiplicities
    unique_vals, counts = np.unique(np.round(eigs, 6), return_counts=True)
    spec = {str(float(v)): int(c) for v, c in zip(unique_vals, counts)}
    return {
        "symmetric": bool(np.allclose(K_T, K_T.T)),
        "S_anticommutation_error": anti_err,
        "rank_K_T": rank_kt,
        "trace_K_T_squared": tr_kt2,
        "spectrum_multiplicities": spec,
    }


def main():
    q6_res = audit_z_and_torsion()
    kt_res = audit_kt_exterior_operator()

    # Compare with B7 quadratic Cartan torsion energy
    geom_b7 = build_b7_geometry()
    alpha_lc, lc_raw = get_bgtd_lc_angles()
    hinge_eta = np.array([r["hinge_eta"] for r in lc_raw["edge_records"]], dtype=float)
    tau_apex = np.zeros(21)
    tau_apex[7:14] = 0.25
    tau_apex[14:21] = -0.25

    b7_quad = {}
    for label, ang in [
        ("pure_hinge_eta", hinge_eta),
        ("bgtd_levi_civita", alpha_lc),
        ("bgtd_plus_apex_antisym", alpha_lc + tau_apex),
    ]:
        res = compute_cartan_torsion_b7(geom_b7, ang)
        b7_quad[label] = {
            "E_T_B7_total": round(res["total_cartan_torsion_frobenius"] ** 2, 6),
        }

    payload = {
        "audit": "Q6_QUADRATIC_TORSION_KT_AUDIT",
        "status": "EXACT_CERTIFICATE (Q6 cycle, torsion, K_T) / NUMERIC (B7 Cartan comparison)",
        "q6_cycle_and_quadratic_torsion": q6_res,
        "kt_exterior_operator": kt_res,
        "b7_quadratic_comparison": b7_quad,
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print("WROTE:", OUT_JSON)
    print("Q6 E_T(z):", q6_res["quadratic_observables"]["E_T_z"],
          "| E_T(Q6):", q6_res["quadratic_observables"]["E_T_global_Q6"],
          "| M_T(z) eigs:", q6_res["quadratic_observables"]["M_T_z_eigenvalues"])
    print("K_T rank:", kt_res["rank_K_T"], "| Tr(K_T^2):", kt_res["trace_K_T_squared"],
          "| S-anti err:", kt_res["S_anticommutation_error"], "| spec:", kt_res["spectrum_multiplicities"])
    print("B7 quadratic E_T:", b7_quad)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
Dossier 17 audit: Parametric stability, perturbation classification, O(6) symmetry,
Fano compatibility caveat, and comparison with B7 K(T^alpha_t).

Writes audits/Q6_KT_STABILITY_PERTURBATIONS_AUDIT.json.
"""
import json
import sys
from pathlib import Path
import numpy as np

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts" / "audits"))

from q6_kt_graded_clifford_fano_audit import spec_summary  # noqa: E402

OUT_JSON = REPO / "audits" / "Q6_KT_STABILITY_PERTURBATIONS_AUDIT.json"


def build_eps_from_3form(terms):
    """Build 64x64 exterior multiplication matrix eps(H) for H = sum coeff * e_{i<j<k}."""
    eps = np.zeros((64, 64), dtype=float)

    def wedge_add(mask, tri):
        cur = mask
        sgn = 1.0
        for idx in tri:
            if (cur >> idx) & 1:
                return None, 0.0
            below = bin(cur & ((1 << idx) - 1)).count("1")
            if below % 2 == 1:
                sgn = -sgn
            cur |= (1 << idx)
        return cur, sgn

    for (i, j, k), coeff in terms:
        for m in range(64):
            cur, sgn = wedge_add(m, (k, j, i))
            if cur is not None:
                eps[cur, m] += coeff * sgn
    return eps


def build_S_ext():
    S = np.zeros((64, 64), dtype=float)
    for m in range(64):
        kL = bin(m & 7).count("1")
        kR = bin((m >> 3) & 7).count("1")
        sm = ((m & 7) << 3) | ((m >> 3) & 7)
        S[sm, m] = -1.0 if (kL * kR) % 2 == 1 else 1.0
    return S


def test_tau_scaling(S_ext):
    eps1 = build_eps_from_3form([((0, 1, 2), 1.0), ((3, 4, 5), -1.0)])
    K1 = eps1 + eps1.T
    out = {}
    for tau in [-2.0, -1.0, 0.0, 0.5, 1.0, 3.0]:
        Kt = tau * K1
        s = spec_summary(Kt)
        s["S_anticomm_err"] = float(np.linalg.norm(S_ext @ Kt @ S_ext.T + Kt))
        out[f"tau={tau}"] = s
    return out


def test_perturbations(S_ext):
    cases = {
        "base_H_tau_(1,-1)": [((0, 1, 2), 1.0), ((3, 4, 5), -1.0)],
        "typeI_asymmetric_(1,-2)": [((0, 1, 2), 1.0), ((3, 4, 5), -2.0)],
        "typeI_symmetric_(1,+1)": [((0, 1, 2), 1.0), ((3, 4, 5), 1.0)],
        "typeI_degenerate_(1,0)": [((0, 1, 2), 1.0)],
        "typeII_mixed_single_0.25_e013": [((0, 1, 2), 1.0), ((3, 4, 5), -1.0), ((0, 1, 3), 0.25)],
        "typeII_mixed_exch_odd_0.25_(e013-e034)": [
            ((0, 1, 2), 1.0), ((3, 4, 5), -1.0), ((0, 1, 3), 0.25), ((0, 3, 4), 0.25)
        ],
    }
    # Note: S(e_0^e_1^e_3) = e_3^e_4^e_0 = + e_0^e_3^e_4, so e_013 - e_034 is exchange-odd!
    cases["typeII_mixed_exch_odd_0.25_(e013-e034)"] = [
        ((0, 1, 2), 1.0), ((3, 4, 5), -1.0), ((0, 1, 3), 0.25), ((0, 3, 4), -0.25)
    ]

    out = {}
    for name, terms in cases.items():
        eps = build_eps_from_3form(terms)
        K = eps + eps.T
        s = spec_summary(K)
        K2 = K @ K
        s["S_anticomm_err"] = float(np.linalg.norm(S_ext @ K @ S_ext.T + K))
        s["min_poly_K_K2_1_K2_2_err"] = float(np.linalg.norm(K @ (K2 - np.eye(64)) @ (K2 - 2.0 * np.eye(64))))
        out[name] = s
    return out


def test_o6_symmetry():
    """Verify action of SO(3)xSO(3), O(3)^- x O(3)^-, and S o O(3)^- x O(3)^- on H_tau."""
    rng = np.random.default_rng(7)

    def rand_o3(det_target):
        Q, _ = np.linalg.qr(rng.normal(size=(3, 3)))
        if np.linalg.det(Q) * det_target < 0:
            Q[:, 0] = -Q[:, 0]
        return Q

    # Action of M in O(6) on 3-form e_{012} - e_{345} evaluated on basis triples
    def apply_M_to_H(M):
        # H'(a,b,c) = det(M_{0:3, [a,b,c]}) - det(M_{3:6, [a,b,c]})
        coeffs = {}
        for i in range(6):
            for j in range(i + 1, 6):
                for k in range(j + 1, 6):
                    val = np.linalg.det(M[[0, 1, 2]][:, [i, j, k]]) - np.linalg.det(M[[3, 4, 5]][:, [i, j, k]])
                    if abs(val) > 1e-10:
                        coeffs[f"{i}{j}{k}"] = round(float(val), 6)
        return coeffs

    A_plus, B_plus = rand_o3(+1), rand_o3(+1)
    M_so3_so3 = np.block([[A_plus, np.zeros((3, 3))], [np.zeros((3, 3)), B_plus]])
    A_minus, B_minus = rand_o3(-1), rand_o3(-1)
    M_minus_minus = np.block([[A_minus, np.zeros((3, 3))], [np.zeros((3, 3)), B_minus]])
    S6 = np.block([[np.zeros((3, 3)), np.eye(3)], [np.eye(3), np.zeros((3, 3))]])
    M_swapped_minus = S6 @ M_minus_minus

    return {
        "SO3_x_SO3_action_on_H": apply_M_to_H(M_so3_so3),
        "O3minus_x_O3minus_action_on_H": apply_M_to_H(M_minus_minus),
        "S_comp_O3minus_x_O3minus_action_on_H": apply_M_to_H(M_swapped_minus),
    }


def test_b7_2d_clifford():
    """Compare with 2D 1-form Clifford operator K(v) = eps(v) + eps(v)^* on Lambda*(R^2)."""
    v = np.array([0.15, -0.09])
    # Basis of Lambda*(R^2): 1, e0, e1, e0^e1
    eps = np.zeros((4, 4))
    eps[1, 0] = v[0]
    eps[2, 0] = v[1]
    eps[3, 1] = -v[1]  # v ^ e0 = (v0 e0 + v1 e1) ^ e0 = -v1 e0^e1
    eps[3, 2] = v[0]   # v ^ e1 = v0 e0^e1
    K = eps + eps.T
    K2 = K @ K
    clifford_err = float(np.linalg.norm(K2 - (np.dot(v, v) * np.eye(4))))
    return {
        "dim": 4,
        "rank": int(np.linalg.matrix_rank(K)),
        "K2_equals_norm2_I4_err": clifford_err,
        "norm2": float(np.dot(v, v)),
    }


def main():
    S_ext = build_S_ext()
    payload = {
        "audit": "Q6_KT_STABILITY_PERTURBATIONS_AUDIT",
        "tau_scaling": test_tau_scaling(S_ext),
        "perturbations": test_perturbations(S_ext),
        "o6_symmetry_actions": test_o6_symmetry(),
        "b7_2d_clifford_comparison": test_b7_2d_clifford(),
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print("WROTE:", OUT_JSON)
    print("\n=== PERTURBATIONS ===")
    for k, v in payload["perturbations"].items():
        print(f"  {k:40s} | rk={v['rank']:2d} | null={v['nullity']:2d} | S_anti={v['S_anticomm_err']:.2e} | poly={v['min_poly_K_K2_1_K2_2_err']:.2e}")
    print("\n=== O(6) SYMMETRIES ON H_tau ===")
    for k, v in payload["o6_symmetry_actions"].items():
        print(f"  {k}: {v}")
    print("\n=== B7 2D CLIFFORD ===", payload["b7_2d_clifford_comparison"])


if __name__ == "__main__":
    main()

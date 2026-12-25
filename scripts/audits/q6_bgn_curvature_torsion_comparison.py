#!/usr/bin/env python3
"""T386.21: local curvature commutators versus the exterior torsion operator."""
import importlib.util, json
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[2]
def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec); spec.loader.exec_module(mod); return mod
base = load("t38614", ROOT / "scripts/audits/q6_bgn_global_covariant_dirac.py")
cov = load("t38619", ROOT / "scripts/audits/q6_bgn_global_dirac_exchange_covariance.py")
lift = cov.lift
PERM = lift.PERM

def local_data(tau):
    original = base.edge_coframe
    def changed(x, k):
        b = original(x, k)
        return b if tau == 1 else [2 * int(a == k) - b[a] for a in range(6)]
    base.edge_coframe = changed
    try: W, K = base.fibre_data()
    finally: base.edge_coframe = original
    return [np.asarray(w.tolist(), dtype=float) for w in W], np.asarray(K.tolist(), dtype=float)

def fro_norm(A):
    return float(np.linalg.norm(A, ord="fro"))
def matrix_rank(A, tol=1e-9):
    return int(np.linalg.matrix_rank(A, tol=tol))
def compare_to_K(C, K):
    denom = float(np.sum(K * K))
    alpha = float(np.sum(C * K) / denom) if denom else 0.0
    residual = C - alpha * K
    cnorm = fro_norm(C)
    return {
        "projection_coefficient_onto_K": alpha,
        "commutator_frobenius_norm": cnorm,
        "K_frobenius_norm": fro_norm(K),
        "relative_residual_after_K_projection": fro_norm(residual) / cnorm if cnorm else 0.0,
        "commutator_rank": matrix_rank(C),
        "K_rank": matrix_rank(K),
        "commutator_is_scalar_multiple_of_K": bool(fro_norm(residual) <= 1e-9 * max(1.0, cnorm)),
    }

def audit():
    plus_W, plus_K = local_data(+1)
    minus_W, minus_K = local_data(-1)
    S0 = lift.exterior_swap_basis_order()
    S = S0.toarray() if hasattr(S0, "toarray") else np.asarray(S0, dtype=float)
    pairs = [(i, j) for i in range(6) for j in range(i + 1, 6)]
    records, exchange_errors = [], []
    for i, j in pairs:
        Cp = plus_W[i] @ plus_W[j] - plus_W[j] @ plus_W[i]
        Cm = minus_W[i] @ minus_W[j] - minus_W[j] @ minus_W[i]
        ip, jp = PERM[i], PERM[j]
        if ip > jp: ip, jp = jp, ip
        Cmp = minus_W[ip] @ minus_W[jp] - minus_W[jp] @ minus_W[ip]
        exchange_errors.append(fro_norm(S @ Cp @ S.T - Cmp))
        records.append({
            "pair": [i, j],
            "same_three_coordinate_block": i // 3 == j // 3,
            "plus_background_nonzero": fro_norm(Cp) > 1e-10,
            "plus": compare_to_K(Cp, plus_K),
            "minus": compare_to_K(Cm, minus_K),
        })
    active = [r for r in records if r["plus_background_nonzero"]]
    return {
        "stage": "T386.21", "fibre_dimension": 64,
        "torsion_operator": "K_T = wedge(e012 - e345) + wedge(e012 - e345)^*",
        "number_of_coordinate_pairs": len(pairs),
        "nonzero_plus_background_commutators": len(active),
        "zero_mixed_block_commutators": sum(not r["same_three_coordinate_block"] and not r["plus_background_nonzero"] for r in records),
        "active_pair_records": active,
        "all_pair_exchange_covariance_max_error": max(exchange_errors, default=0.0),
        "all_pair_exchange_covariance": bool(max(exchange_errors, default=0.0) <= 1e-9),
        "active_commutators_orthogonal_to_K_T": bool(all(
            abs(r[side]["projection_coefficient_onto_K"]) <= 1e-12
            for r in active for side in ("plus", "minus")
        )),
        "active_commutator_ranks": sorted(set(
            r["plus"]["commutator_rank"] for r in active
        )),
        "active_relative_projection_residuals": sorted(set(
            round(r[side]["relative_residual_after_K_projection"], 12)
            for r in active for side in ("plus", "minus")
        )),
        "interpretation": "Each local curvature block is [W_i,W_j]. Its Frobenius projection onto K_T and residual are reported separately; no identification with K_T is assumed.",
        "status": "NUMERIC_LOCAL_OPERATOR_COMPARISON",
    }

if __name__ == "__main__":
    result = audit()
    print(json.dumps(result, indent=2, sort_keys=True))
    assert result["nonzero_plus_background_commutators"] == 6
    assert result["zero_mixed_block_commutators"] == 9
    assert result["all_pair_exchange_covariance"]
    assert result["active_commutators_orthogonal_to_K_T"]
    assert result["active_commutator_ranks"] == [32]
    assert result["active_relative_projection_residuals"] == [1.0]

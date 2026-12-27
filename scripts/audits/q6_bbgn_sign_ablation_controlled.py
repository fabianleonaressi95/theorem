#!/usr/bin/env python3
"""
Controlled ablation comparing:
  1. Fixed sign (exchange-odd hard-coded: +1 on L, -1 on R)
  2. Validation-selected sign (s in {+1, -1} selected on val NLL)
  3. Learnable sign & rotation angles (theta_L, theta_R, gamma_L, gamma_R)
     optimized on train split via finite-difference gradient descent.

Maintains IDENTICAL splits (120 train / 60 val / 60 test), IDENTICAL seeds
(202601..202605), IDENTICAL stalk dim (d=4), and IDENTICAL readout budget.
"""
import json
import sys
import time
from pathlib import Path
import numpy as np

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts" / "audits"))

from q6_bbgn_fano_sheaf_ablation_bench import (  # noqa: E402
    SEEDS,
    build_q6_geometry,
    build_sheaf_laplacian_from_edge_maps,
    compute_metrics,
    dirichlet_energy,
    fit_ridge_and_temperature,
    generate_regime_a_data,
    generate_regime_b_data,
    propagate_features,
    softmax,
)

OUT_JSON = REPO / "audits" / "Q6_BBGN_SIGN_ABLATION.json"


def build_parametric_bbgn_operator(geom, theta_L, theta_R, gamma_L, gamma_R, d=4):
    """Build BBGN-Q6 operator with 4 scalar sheaf parameters:
    (theta_L, theta_R, gamma_L, gamma_R), using 96 antipodal pairs and M_Fano duality."""
    edges = geom["edges"]
    n_edges = len(edges)
    R_u = np.zeros((n_edges, d, d))
    R_v = np.zeros((n_edges, d, d))

    def rot_block(theta, sgn_coupling):
        c, s = np.cos(theta), np.sin(theta)
        Q = np.eye(d)
        Q[0, 0], Q[0, 1], Q[1, 0], Q[1, 1] = c, -s, s, c
        Q[2, 2], Q[2, 3], Q[3, 2], Q[3, 3] = c, -sgn_coupling * s, sgn_coupling * s, c
        return Q

    QL = rot_block(theta_L, 1.0)
    QR = rot_block(theta_R, -1.0)

    for e1, e2 in geom["antipodal_pairs"]:
        _, _, k1 = edges[e1]
        is_right = k1 >= 3
        Q_base = QR if is_right else QL
        gamma = gamma_R if is_right else gamma_L
        R_u[e1] = np.eye(d)
        R_v[e1] = gamma * Q_base
        R_u[e2] = np.eye(d)
        R_v[e2] = gamma * Q_base.T

    L_F = build_sheaf_laplacian_from_edge_maps(edges, R_u, R_v, n=64, d=d)
    P_sheaf = np.eye(64 * d) - (1.0 / 12.0) * L_F

    M64 = np.eye(64)
    iL, iR = geom["idx_fano_L"], geom["idx_fano_R"]
    D7 = geom["M_Fano"] / 3.0
    M64[np.ix_(iL, iL)] = 0.5 * np.eye(7) + 0.5 * D7
    M64[np.ix_(iR, iR)] = 0.5 * np.eye(7) + 0.5 * D7
    P_sheaf = np.kron(M64, np.eye(d)) @ P_sheaf
    return P_sheaf, L_F


def train_loss_ridge_cv(geom, params, X_tr, y_tr, depth=4, l2=1e-1):
    """Differentiable proxy on train: 2-fold CV ridge MSE on propagated features."""
    P_op, _ = build_parametric_bbgn_operator(geom, *params, d=4)
    F = propagate_features(X_tr, P_op, depth=depth, d=4).reshape(len(X_tr), -1)
    Y = np.eye(2)[y_tr] * 2.0 - 1.0
    # Split train 120 into 60/60 internal folds to avoid overfitting readout
    F1, Y1 = F[:60], Y[:60]
    F2, Y2 = F[60:], Y[60:]
    d_feat = F.shape[1]
    W1 = np.linalg.solve(F1.T @ F1 + l2 * np.eye(d_feat), F1.T @ Y1)
    W2 = np.linalg.solve(F2.T @ F2 + l2 * np.eye(d_feat), F2.T @ Y2)
    mse = 0.5 * (np.mean((F2 @ W1 - Y2) ** 2) + np.mean((F1 @ W2 - Y1) ** 2))
    return float(mse)


def optimize_learnable_params(geom, X_tr, y_tr, depth=4, steps=18, lr=0.35):
    """Optimize (theta_L, theta_R, gamma_L, gamma_R) with finite-difference GD on train CV MSE."""
    params = np.array([0.2, 0.2, 0.5, 0.0], dtype=float)
    eps = 1e-2
    for _ in range(steps):
        base = train_loss_ridge_cv(geom, params, X_tr, y_tr, depth=depth)
        grad = np.zeros(4)
        for j in range(4):
            p_plus = params.copy()
            p_plus[j] += eps
            grad[j] = (train_loss_ridge_cv(geom, p_plus, X_tr, y_tr, depth=depth) - base) / eps
        params = params - lr * grad
        # Clamp gamma_L, gamma_R in [-1.0, 1.0]
        params[2] = np.clip(params[2], -1.0, 1.0)
        params[3] = np.clip(params[3], -1.0, 1.0)
    return params


def run_regime(geom, gen_fn, noise_std, depth=4):
    variants = ["Fixed_Sign_BBGN", "Val_Selected_Sign_BBGN", "Learnable_Sign_BBGN"]
    rows = {v: [] for v in variants}

    for seed in SEEDS:
        rng = np.random.default_rng(seed)
        X, y = gen_fn(geom, n_samples=240, noise_std=noise_std, seed=seed)
        X_tr, y_tr = X[:120], y[:120]
        X_va, y_va = X[120:180], y[120:180]
        X_te, y_te = X[180:], y[180:]

        # 1. Fixed sign (+1 on L, -1 on R)
        t0 = time.perf_counter()
        th_L, th_R = rng.uniform(-0.5, 0.5), rng.uniform(-0.5, 0.5)
        P_fix, L_fix = build_parametric_bbgn_operator(geom, th_L, th_R, 1.0, -1.0, d=4)
        F_tr = propagate_features(X_tr, P_fix, depth=depth, d=4).reshape(120, -1)
        F_va = propagate_features(X_va, P_fix, depth=depth, d=4).reshape(60, -1)
        F_te = propagate_features(X_te, P_fix, depth=depth, d=4).reshape(60, -1)
        probs_fix = fit_ridge_and_temperature(F_tr, y_tr, F_va, y_va, F_te, n_cls=2, l2=1e-1)
        m_fix = compute_metrics(y_te, probs_fix)
        m_fix["latency_ms"] = (time.perf_counter() - t0) * 1000.0
        m_fix["dirichlet_energy"] = dirichlet_energy(propagate_features(X_te, P_fix, depth=depth, d=4), L_fix)
        rows["Fixed_Sign_BBGN"].append(m_fix)

        # 2. Validation-selected sign: s_R in {+1.0, -1.0}
        t0 = time.perf_counter()
        best_val_nll = 1e9
        best_probs = None
        best_L = None
        best_P = None
        best_s = -1.0
        for s_R in [1.0, -1.0]:
            P_cand, L_cand = build_parametric_bbgn_operator(geom, th_L, th_R, 1.0, s_R, d=4)
            Fc_tr = propagate_features(X_tr, P_cand, depth=depth, d=4).reshape(120, -1)
            Fc_va = propagate_features(X_va, P_cand, depth=depth, d=4).reshape(60, -1)
            Fc_te = propagate_features(X_te, P_cand, depth=depth, d=4).reshape(60, -1)
            # Evaluate val NLL with ridge
            Y_tr = np.eye(2)[y_tr] * 2.0 - 1.0
            W = np.linalg.solve(Fc_tr.T @ Fc_tr + 1e-1 * np.eye(Fc_tr.shape[1]), Fc_tr.T @ Y_tr)
            p_va = softmax(Fc_va @ W)
            val_nll = float(-np.mean(np.log(np.clip(p_va[np.arange(60), y_va], 1e-12, 1.0))))
            if val_nll < best_val_nll:
                best_val_nll = val_nll
                best_s = s_R
                best_P, best_L = P_cand, L_cand
                best_probs = fit_ridge_and_temperature(Fc_tr, y_tr, Fc_va, y_va, Fc_te, n_cls=2, l2=1e-1)
        m_val = compute_metrics(y_te, best_probs)
        m_val["selected_gamma_R"] = best_s
        m_val["latency_ms"] = (time.perf_counter() - t0) * 1000.0
        m_val["dirichlet_energy"] = dirichlet_energy(propagate_features(X_te, best_P, depth=depth, d=4), best_L)
        rows["Val_Selected_Sign_BBGN"].append(m_val)

        # 3. Learnable sign & rotations (optimized on train split only)
        t0 = time.perf_counter()
        opt_params = optimize_learnable_params(geom, X_tr, y_tr, depth=depth, steps=15, lr=0.35)
        P_lrn, L_lrn = build_parametric_bbgn_operator(geom, *opt_params, d=4)
        Fl_tr = propagate_features(X_tr, P_lrn, depth=depth, d=4).reshape(120, -1)
        Fl_va = propagate_features(X_va, P_lrn, depth=depth, d=4).reshape(60, -1)
        Fl_te = propagate_features(X_te, P_lrn, depth=depth, d=4).reshape(60, -1)
        probs_lrn = fit_ridge_and_temperature(Fl_tr, y_tr, Fl_va, y_va, Fl_te, n_cls=2, l2=1e-1)
        m_lrn = compute_metrics(y_te, probs_lrn)
        m_lrn["learned_gamma_L"] = float(opt_params[2])
        m_lrn["learned_gamma_R"] = float(opt_params[3])
        m_lrn["latency_ms"] = (time.perf_counter() - t0) * 1000.0
        m_lrn["dirichlet_energy"] = dirichlet_energy(propagate_features(X_te, P_lrn, depth=depth, d=4), L_lrn)
        rows["Learnable_Sign_BBGN"].append(m_lrn)

    summary = {}
    for v, v_rows in rows.items():
        summary[v] = {}
        for k in v_rows[0]:
            vals = np.array([r[k] for r in v_rows], dtype=float)
            summary[v][k] = {
                "mean": float(vals.mean()),
                "ci95_halfwidth": float(1.96 * vals.std(ddof=1) / np.sqrt(len(vals))),
            }
    return summary


def main():
    geom = build_q6_geometry()
    payload = {
        "audit": "Q6_BBGN_SIGN_ABLATION",
        "status": "NUMERIC controlled sign ablation (5 seeds, identical splits/budget)",
        "seeds": SEEDS,
        "depth_4": {
            "regime_A_heterophilic_exchange_odd": run_regime(geom, generate_regime_a_data, 0.90, depth=4),
            "regime_B_homophilic_even": run_regime(geom, generate_regime_b_data, 0.90, depth=4),
        },
        "depth_16": {
            "regime_A_heterophilic_exchange_odd": run_regime(geom, generate_regime_a_data, 0.90, depth=16),
            "regime_B_homophilic_even": run_regime(geom, generate_regime_b_data, 0.90, depth=16),
        },
    }
    OUT_JSON.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print("WROTE:", OUT_JSON)
    for d_key in ["depth_4", "depth_16"]:
        print(f"\n=== {d_key} ===")
        for reg_key in ["regime_A_heterophilic_exchange_odd", "regime_B_homophilic_even"]:
            print(f"  -- {reg_key} --")
            for v, m in payload[d_key][reg_key].items():
                extra = ""
                if "selected_gamma_R" in m:
                    extra = f" | sel_gR={m['selected_gamma_R']['mean']:+.2f}"
                if "learned_gamma_R" in m:
                    extra = f" | lrn_gL={m['learned_gamma_L']['mean']:+.2f}, lrn_gR={m['learned_gamma_R']['mean']:+.2f}"
                print(f"    {v:24s} | acc={m['accuracy']['mean']:.3f}±{m['accuracy']['ci95_halfwidth']:.3f} "
                      f"| nll={m['nll']['mean']:.3f} | E_dir={m['dirichlet_energy']['mean']:.4f}{extra}")


if __name__ == "__main__":
    main()

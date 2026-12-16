#!/usr/bin/env python3
"""D6->Q6 synthetic benchmark: continuous triangulation vs graph vs sheaf.

This is a controlled synthetic experiment, not a physiological validation.
The GNN/SNN are one fixed diffusion layer plus a ridge readout, not deep
end-to-end networks. The 49-sector ablation is evaluated on held-out stimuli.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.q6_d6_binocular import (  # noqa: E402
    CANONICAL_ZONE_EDGES, build_spherical_q6_sheaf, ray_from_angles,
)
from src.q6_sheaf_vision import Q6BinocularSheaf, q6_edges  # noqa: E402

BASELINE = 0.065
FIXATION = 0.30
SIGMA = 0.05
NOBS = 100
SEED = 20261215
TAU = 1.0 / 12.0


def rays(h, v):
    cv = np.cos(v)
    return np.stack((cv*np.sin(h), np.sin(v), cv*np.cos(h)), axis=-1)


def triangulate_batch(h_l, v_l, h_r, v_r):
    """Vectorized closest-ray triangulation for fixation-referenced angles."""
    hfix_l = np.arctan2(-BASELINE/2.0, FIXATION)
    hfix_r = np.arctan2(BASELINE/2.0, FIXATION)
    dl = rays(hfix_l+h_l, v_l)
    dr = rays(hfix_r+h_r, v_r)
    w_x = BASELINE
    b = np.sum(dl*dr, axis=1)
    d = dl[:, 0]*w_x
    e = dr[:, 0]*w_x
    den = 1.0-b*b
    safe = den > 1e-12
    t = np.full(len(den), -1.0)
    s = np.full(len(den), -1.0)
    t[safe] = (b[safe]*e[safe]-d[safe])/den[safe]
    s[safe] = (e[safe]-b[safe]*d[safe])/den[safe]
    valid = safe & (t > 0) & (s > 0)
    p_l = np.zeros_like(dl)
    p_r = np.zeros_like(dr)
    p_l[:, 0] = BASELINE/2.0
    p_r[:, 0] = -BASELINE/2.0
    p_l += t[:, None]*dl
    p_r += s[:, None]*dr
    mid = 0.5*(p_l+p_r)
    valid &= np.isfinite(mid[:, 2]) & (mid[:, 2] > 0)
    return mid, valid


def zone_vec(h, v):
    band = np.searchsorted(CANONICAL_ZONE_EDGES, np.abs(h), side="right")
    return 2*band + (v >= 0).astype(np.int64)


def tangent_basis(h, v):
    ray = rays(h, v)
    eh = np.stack((np.cos(h), np.zeros_like(h), -np.sin(h)), axis=-1)
    ev = np.stack((-np.sin(v)*np.sin(h), np.cos(v),
                   -np.sin(v)*np.cos(h)), axis=-1)
    return ray, eh, ev


def transport_batch(h0, v0, dh, dv, h1, v1):
    """Move local disparity vectors from sample ray to a state's mean ray."""
    c0, eh0, ev0 = tangent_basis(h0, v0)
    c1, eh1, ev1 = tangent_basis(np.asarray([h1]), np.asarray([v1]))
    c1 = c1[0]; eh1 = eh1[0]; ev1 = ev1[0]
    vec = dh[:, None]*eh0 + dv[:, None]*ev0
    cross = np.cross(c0, c1[None, :])
    sn = np.linalg.norm(cross, axis=1)
    cs = np.clip(c0 @ c1, -1.0, 1.0)
    rotated = vec.copy()
    good = sn > 1e-12
    if np.any(good):
        axis = cross[good]/sn[good, None]
        av = np.sum(axis*vec[good], axis=1)
        axv = np.cross(axis, vec[good])
        rotated[good] = (vec[good]*cs[good, None]
                         + axv*sn[good, None]
                         + axis*av[:, None]*(1.0-cs[good, None]))
    return np.stack((rotated @ eh1, rotated @ ev1), axis=1)


def make_stimuli():
    hc = np.linspace(-0.5, 0.5, 15)
    vc = np.linspace(-0.3, 0.3, 9)
    dh = np.linspace(-0.12, 0.12, 5)
    dv = np.linspace(-0.08, 0.08, 3)
    return [(h, v, x, y) for h in hc for v in vc for x in dh for y in dv]


def build_dataset():
    rng = np.random.default_rng(SEED)
    stimuli = make_stimuli()
    records = []
    skipped = 0
    for hc, vc, dh, dv in stimuli:
        hl, hr = hc-dh/2.0, hc+dh/2.0
        vl, vr = vc-dv/2.0, vc+dv/2.0
        exact, valid_exact = triangulate_batch(
            np.asarray([hl]), np.asarray([vl]),
            np.asarray([hr]), np.asarray([vr]))
        if not valid_exact[0]:
            skipped += 1
            continue
        target_z = float(exact[0, 2])
        h_l = hl+rng.normal(0.0, SIGMA, NOBS)
        v_l = vl+rng.normal(0.0, SIGMA, NOBS)
        h_r = hr+rng.normal(0.0, SIGMA, NOBS)
        v_r = vr+rng.normal(0.0, SIGMA, NOBS)
        z_l, z_r = zone_vec(h_l, v_l), zone_vec(h_r, v_r)
        q = 8*z_l+z_r
        records.append({
            "target_z": target_z, "h_l": h_l, "v_l": v_l,
            "h_r": h_r, "v_r": v_r, "q": q,
        })
    return records, skipped


def fit_state_frames(records, train_ids):
    sum_h = np.zeros(64); sum_v = np.zeros(64); count = np.zeros(64)
    all_h = []; all_v = []
    for idx in train_ids:
        r = records[int(idx)]
        hc = 0.5*(r["h_l"]+r["h_r"])
        vc = 0.5*(r["v_l"]+r["v_r"])
        all_h.append(hc); all_v.append(vc)
        q = r["q"]
        sum_h += np.bincount(q, weights=hc, minlength=64)
        sum_v += np.bincount(q, weights=vc, minlength=64)
        count += np.bincount(q, minlength=64)
    global_h = float(np.mean(np.concatenate(all_h)))
    global_v = float(np.mean(np.concatenate(all_v)))
    frames = []
    for q in range(64):
        if count[q] > 0:
            frames.append((float(sum_h[q]/count[q]), float(sum_v[q]/count[q])))
        else:
            frames.append((global_h, global_v))
    return frames, int(np.sum(count > 0)), count


def build_features(records, frames):
    X = np.zeros((len(records), 128), dtype=float)
    for i, r in enumerate(records):
        q_all = r["q"]
        hc_all = 0.5*(r["h_l"]+r["h_r"])
        vc_all = 0.5*(r["v_l"]+r["v_r"])
        dh_all = r["h_r"]-r["h_l"]
        dv_all = r["v_r"]-r["v_l"]
        for q in np.unique(q_all):
            mask = q_all == q
            hq, vq = frames[int(q)]
            comp = transport_batch(hc_all[mask], vc_all[mask],
                                   dh_all[mask], dv_all[mask], hq, vq)
            X[i, 2*int(q):2*int(q)+2] = comp.sum(axis=0)/NOBS
    return X


def laplacian_matrix(sheaf):
    matrix = np.zeros((128, 128), dtype=float)
    for col in range(128):
        basis = [[0.0, 0.0] for _ in range(64)]
        basis[col//2][col%2] = 1.0
        image = sheaf.laplacian(basis)
        for q, pair in enumerate(image):
            matrix[2*q:2*q+2, col] = pair
    return matrix


def ridge_fit(X, y, alpha):
    mean_x = X.mean(axis=0)
    mean_y = float(y.mean())
    xc, yc = X-mean_x, y-mean_y
    gram = xc.T@xc + alpha*np.eye(X.shape[1])
    weight = np.linalg.solve(gram, xc.T@yc)
    return mean_x, mean_y, weight


def ridge_predict(model, X):
    mean_x, mean_y, weight = model
    return (X-mean_x)@weight+mean_y


def score_model(X, y, train, val, test):
    candidates = (1e-8, 1e-6, 1e-4, 1e-2, 1.0)
    best = None
    for alpha in candidates:
        model = ridge_fit(X[train], y[train], alpha)
        pred = ridge_predict(model, X[val])
        rmse = float(np.sqrt(np.mean((pred-y[val])**2)))
        if best is None or rmse < best[0]:
            best = (rmse, alpha)
    alpha = best[1]
    fit_ids = np.concatenate((train, val))
    model = ridge_fit(X[fit_ids], y[fit_ids], alpha)
    pred = ridge_predict(model, X[test])
    z_pred = np.exp(pred)
    z_true = np.exp(y[test])
    metrics = {
        "selected_ridge_alpha": alpha,
        "validation_log_rmse": best[0],
        "test_log_rmse": float(np.sqrt(np.mean((pred-y[test])**2))),
        "test_median_absolute_relative_error": float(
            np.median(np.abs(z_pred-z_true)/z_true)),
        "test_mean_absolute_relative_error": float(
            np.mean(np.abs(z_pred-z_true)/z_true)),
    }
    return metrics, z_pred, z_true


def continuous_baseline(records, test):
    errors = []; valid_fracs = []
    for idx in test:
        r = records[int(idx)]
        points, valid = triangulate_batch(r["h_l"], r["v_l"],
                                          r["h_r"], r["v_r"])
        valid_fracs.append(float(np.mean(valid)))
        if np.any(valid):
            z_hat = float(np.median(points[valid, 2]))
            errors.append(abs(z_hat-r["target_z"])/r["target_z"])
    return {
        "test_median_absolute_relative_error": float(np.median(errors)),
        "test_mean_absolute_relative_error": float(np.mean(errors)),
        "mean_valid_ray_fraction": float(np.mean(valid_fracs)),
        "valid_stimulus_fraction": float(len(errors)/len(test)),
    }


def main():
    records, skipped = build_dataset()
    n = len(records)
    rng = np.random.default_rng(SEED+1)
    order = rng.permutation(n)
    n_train, n_val = int(0.70*n), int(0.15*n)
    train = order[:n_train]
    val = order[n_train:n_train+n_val]
    test = order[n_train+n_val:]
    frames, covered, state_counts = fit_state_frames(records, train)
    X = build_features(records, frames)
    y = np.log(np.asarray([r["target_z"] for r in records]))
    sheaf = build_spherical_q6_sheaf(frames)
    graph = Q6BinocularSheaf.flat()
    L_graph = laplacian_matrix(graph)
    L_sheaf = laplacian_matrix(sheaf)
    identity = np.eye(128)
    filter_graph = identity-TAU*L_graph
    filter_sheaf = identity-TAU*L_sheaf
    X_graph = X@filter_graph.T
    X_sheaf = X@filter_sheaf.T

    # The 49-sector mask removes precisely zL>0 and zR>0 nodes.
    X_sheaf_no49 = X_sheaf.copy()
    for zl in range(1, 8):
        for zr in range(1, 8):
            q = 8*zl+zr
            X_sheaf_no49[:, 2*q:2*q+2] = 0.0

    graph_metrics, graph_z, z_true = score_model(X_graph, y, train, val, test)
    sheaf_metrics, sheaf_z, _ = score_model(X_sheaf, y, train, val, test)
    no49_metrics, no49_z, _ = score_model(X_sheaf_no49, y, train, val, test)

    # Paired bootstrap over held-out stimuli; negative means sheaf has lower error.
    graph_err = np.abs(graph_z-z_true)/z_true
    sheaf_err = np.abs(sheaf_z-z_true)/z_true
    paired_delta = sheaf_err-graph_err
    boot_rng = np.random.default_rng(SEED+2)
    boot_means = np.asarray([
        np.mean(paired_delta[boot_rng.integers(0, len(paired_delta),
                                                len(paired_delta))])
        for _ in range(2000)
    ])
    paired_ci = np.percentile(boot_means, [2.5, 97.5]).tolist()

    report = {
        "status": "NUMERIC_SYNTHETIC_BENCHMARK",
        "scope": "D6 binocular angles -> Q6 states -> graph/sheaf diffusion",
        "protocol": {
            "stimuli_requested": 2025, "stimuli_used": n,
            "stimuli_skipped_nontriangulable": skipped,
            "observations_per_stimulus": NOBS, "noise_sigma_rad": SIGMA,
            "baseline_m": BASELINE, "fixation_distance_m": FIXATION,
            "seed": SEED, "split": "70/15/15 by stimulus",
            "zone_edges_rad": list(CANONICAL_ZONE_EDGES),
            "filter_tau": TAU,
            "features": "first-order occupancy-weighted local tangent disparity (2D)",
            "connection": "training-only state frames; spherical Levi-Civita transport",
            "readout": "ridge; alpha selected on validation set",
        },
        "q6": {
            "vertices": 64, "edges": len(q6_edges()),
            "partition": [1, 7, 7, 49],
            "training_states_observed": covered,
            "training_states_unobserved": 64-covered,
            "sector_49_training_mass_fraction": float(
                sum(state_counts[8*a+b] for a in range(1,8)
                    for b in range(1,8))/max(1.0,state_counts.sum())),
        },
        "continuous_triangulation": continuous_baseline(records, test),
        "ordinary_graph_diffusion": graph_metrics,
        "spherical_sheaf_diffusion": sheaf_metrics,
        "sheaf_without_49_sector": no49_metrics,
        "paired_sheaf_minus_graph_relative_error": {
            "mean_difference": float(np.mean(paired_delta)),
            "median_difference": float(np.median(paired_delta)),
            "bootstrap_95_percentile_CI_mean": [float(x) for x in paired_ci],
            "bootstrap_replicates": 2000,
            "interpretation": (
                "NO_DEMONSTRATED_SHEAF_ADVANTAGE" if paired_ci[0] <= 0 <= paired_ci[1]
                else ("SHEAF_LOWER_ERROR_IN_THIS_SYNTHETIC_BENCHMARK"
                      if paired_ci[1] < 0 else
                      "SHEAF_HIGHER_ERROR_IN_THIS_SYNTHETIC_BENCHMARK")
            ),
        },
        "sheaf_connection": {
            "curvature_energy": sheaf.curvature_energy(),
            "laplacian_min_eigenvalue": float(np.linalg.eigvalsh(L_sheaf).min()),
            "laplacian_max_eigenvalue": float(np.linalg.eigvalsh(L_sheaf).max()),
            "energy_identity": "L=delta*delta by construction",
        },
        "epistemic_limits": {
            "human_validation": "NOT_PERFORMED",
            "physiological_claim": "NOT_MADE",
            "deep_end_to_end_training": "NOT_IMPLEMENTED",
            "49_sector_mechanism": "NOT_ESTABLISHED",
        },
    }
    if report["sheaf_connection"]["laplacian_min_eigenvalue"] < -1e-8:
        raise AssertionError("sheaf Laplacian lost positive semidefiniteness")
    output = Path(__file__).resolve().parents[1] / "audits" / "Q6_D6_SHEAF_BENCHMARK.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

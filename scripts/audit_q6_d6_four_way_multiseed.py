#!/usr/bin/env python3
"""Four-way D6/Q6 ablation: feature geometry x connection, multi-seed/noise.

NUMERIC_SYNTHETIC_BENCHMARK only. No human or physiological validation.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "scripts"))
import audit_q6_d6_sheaf_benchmark as base  # noqa: E402


def exact_spherical_features(records, frames):
    """Aggregate Log_c(r_R)-Log_c(r_L) in each state's tangent frame."""
    out = np.zeros((len(records), 128), dtype=float)
    for i, record in enumerate(records):
        hl, vl = record["h_l"], record["v_l"]
        hr, vr = record["h_r"], record["v_r"]
        rl, rr = base.rays(hl, vl), base.rays(hr, vr)
        center_sum = rl + rr
        norms = np.linalg.norm(center_sum, axis=1)
        valid = norms > 1e-10
        center = np.zeros_like(rl)
        center[valid] = center_sum[valid] / norms[valid, None]
        dot_l = np.clip(np.sum(center * rl, axis=1), -1.0, 1.0)
        dot_r = np.clip(np.sum(center * rr, axis=1), -1.0, 1.0)
        theta_l, theta_r = np.arccos(dot_l), np.arccos(dot_r)
        sin_l, sin_r = np.sin(theta_l), np.sin(theta_r)
        scale_l = np.ones_like(theta_l)
        scale_r = np.ones_like(theta_r)
        mask_l, mask_r = np.abs(sin_l) > 1e-12, np.abs(sin_r) > 1e-12
        scale_l[mask_l] = theta_l[mask_l] / sin_l[mask_l]
        scale_r[mask_r] = theta_r[mask_r] / sin_r[mask_r]
        log_l = scale_l[:, None] * (rl - dot_l[:, None] * center)
        log_r = scale_r[:, None] * (rr - dot_r[:, None] * center)
        delta = log_r - log_l
        hc = np.arctan2(center[:, 0], center[:, 2])
        vc = np.arctan2(center[:, 1],
                        np.sqrt(center[:, 0]**2 + center[:, 2]**2))
        eh = np.stack((np.cos(hc), np.zeros_like(hc), -np.sin(hc)), axis=1)
        ev = np.stack((-np.sin(vc)*np.sin(hc), np.cos(vc),
                       -np.sin(vc)*np.cos(hc)), axis=1)
        dh, dv = np.sum(delta*eh, axis=1), np.sum(delta*ev, axis=1)
        q_all = record["q"]
        for q in np.unique(q_all[valid]):
            mask = (q_all == q) & valid
            if not np.any(mask):
                continue
            hq, vq = frames[int(q)]
            comp = base.transport_batch(hc[mask], vc[mask], dh[mask],
                                        dv[mask], hq, vq)
            out[i, 2*int(q):2*int(q)+2] = comp.sum(axis=0) / len(q_all)
    return out


def run_condition(seed, sigma):
    base.SEED, base.SIGMA = int(seed), float(sigma)
    records, skipped = base.build_dataset()
    n = len(records)
    rng = np.random.default_rng(int(seed) + 1)
    order = rng.permutation(n)
    n_train, n_val = int(.70*n), int(.15*n)
    train, val = order[:n_train], order[n_train:n_train+n_val]
    test = order[n_train+n_val:]
    frames, covered, counts = base.fit_state_frames(records, train)
    X_first = base.build_features(records, frames)
    X_exact = exact_spherical_features(records, frames)
    y = np.log(np.asarray([r["target_z"] for r in records]))
    sheaf = base.build_spherical_q6_sheaf(frames)
    graph = base.Q6BinocularSheaf.flat()
    Lg, Ls = base.laplacian_matrix(graph), base.laplacian_matrix(sheaf)
    I = np.eye(128)
    X = {
        "first_order_flat": X_first @ (I-base.TAU*Lg).T,
        "first_order_levi_civita": X_first @ (I-base.TAU*Ls).T,
        "exact_log_flat": X_exact @ (I-base.TAU*Lg).T,
        "exact_log_levi_civita": X_exact @ (I-base.TAU*Ls).T,
    }
    metrics, predictions, truth = {}, {}, None
    for name, features in X.items():
        m, pred, actual = base.score_model(features, y, train, val, test)
        metrics[name], predictions[name], truth = m, pred, actual
    deltas = {}
    for feature in ("first_order", "exact_log"):
        delta = (np.abs(predictions[feature+"_levi_civita"]-truth)/truth
                 - np.abs(predictions[feature+"_flat"]-truth)/truth)
        brng = np.random.default_rng(int(seed)+int(sigma*10000)+3)
        boot = np.asarray([
            np.mean(delta[brng.integers(0, len(delta), len(delta))])
            for _ in range(2000)
        ])
        ci = np.percentile(boot, [2.5, 97.5])
        deltas[feature+"_sheaf_minus_flat"] = {
            "mean": float(np.mean(delta)),
            "median": float(np.median(delta)),
            "bootstrap_95_ci": [float(ci[0]), float(ci[1])],
            "verdict": ("NO_DEMONSTRATED_CONNECTION_ADVANTAGE"
                        if ci[0] <= 0 <= ci[1] else
                        "LEVI_CIVITA_LOWER_ERROR" if ci[1] < 0
                        else "LEVI_CIVITA_HIGHER_ERROR"),
        }
    # Interaction: does exact-vs-first-order benefit depend on connection?
    for connection in ("flat", "levi_civita"):
        exact_minus_first = (
            np.abs(predictions["exact_log_"+connection]-truth)/truth
            - np.abs(predictions["first_order_"+connection]-truth)/truth
        )
        deltas["exact_log_minus_first_order_"+connection] = {
            "mean": float(np.mean(exact_minus_first)),
            "median": float(np.median(exact_minus_first)),
        }
    return {
        "seed": int(seed), "noise_sigma_rad": float(sigma),
        "stimuli_used": n, "stimuli_skipped": skipped,
        "training_states_observed": covered,
        "sector_49_training_mass_fraction": float(
            sum(counts[8*a+b] for a in range(1,8) for b in range(1,8))
            / max(1.0, counts.sum())),
        "models": metrics, "paired_contrasts": deltas,
        "laplacian_min_eigenvalue": float(np.linalg.eigvalsh(Ls).min()),
    }


def main():
    seeds = (20261215, 20261216, 20261217)
    noise_levels = (0.02, 0.05, 0.08)
    results = [run_condition(seed, sigma)
               for sigma in noise_levels for seed in seeds]
    report = {
        "status": "NUMERIC_SYNTHETIC_MULTI_SEED_BENCHMARK",
        "design": {
            "factorial_models": [
                "first_order_flat", "first_order_levi_civita",
                "exact_log_flat", "exact_log_levi_civita"],
            "seeds": list(seeds), "noise_sigma_rad": list(noise_levels),
            "stimuli_split": "70/15/15 by stimulus",
            "readout": "ridge; alpha selected on validation set",
            "feature_comparison": "same noisy rays and training-only state frames",
            "connection_comparison": "same Q6 nodes and feature matrices",
            "bootstrap_replicates_per_paired_contrast": 2000,
        },
        "results": results,
        "epistemic_limits": {
            "human_validation": "NOT_PERFORMED",
            "physiological_claim": "NOT_MADE",
            "49_sector_mechanism": "NOT_ESTABLISHED",
            "conclusion_scope": "synthetic protocol only",
        },
    }
    out = ROOT / "audits" / "Q6_D6_FOUR_WAY_MULTISEED.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2, sort_keys=True)+"\n")
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

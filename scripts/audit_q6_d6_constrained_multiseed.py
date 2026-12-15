#!/usr/bin/env python3
"""Five-seed benchmark of constrained, direction-shared Q6 binocular sheaf maps."""
from __future__ import annotations

import json
from pathlib import Path
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts import audit_q6_d6_sheaf_benchmark as base  # noqa: E402
from src.q6_d6_binocular import build_spherical_q6_sheaf  # noqa: E402
from src.q6_learned_binocular_sheaf import (  # noqa: E402
    fit_edge_restrictions, fit_direction_shared_restrictions,
    learned_sheaf_laplacian,
)
from src.q6_sheaf_vision import Q6BinocularSheaf  # noqa: E402
from src.q6_weitzenbock import block_bochner_weitzenboeck  # noqa: E402

SEEDS = (20261215, 20261216, 20261217, 20261218, 20261219)
SHARED_REGULARIZATION_GRID = (0.05, 0.2, 0.5, 1.0, 2.0)
SHARED_MAX_DEVIATION = 0.20


def filtered_features(features, laplacian):
    eigen_max = float(np.linalg.eigvalsh(laplacian)[-1])
    tau = 0.9 / eigen_max if eigen_max > 1e-12 else 0.0
    return features @ (np.eye(128) - tau * laplacian).T, tau


def hierarchical_bootstrap(delta_by_seed, seed, replicates=4000):
    """Resample seeds, then held-out stimuli within each sampled seed."""
    rng = np.random.default_rng(seed)
    n_seeds = len(delta_by_seed)
    n_obs = min(len(x) for x in delta_by_seed)
    means = np.empty(replicates, dtype=float)
    for b in range(replicates):
        chosen = rng.integers(0, n_seeds, n_seeds)
        sample_means = []
        for s in chosen:
            values = delta_by_seed[int(s)]
            ids = rng.integers(0, len(values), n_obs)
            sample_means.append(float(np.mean(values[ids])))
        means[b] = np.mean(sample_means)
    return {
        "mean_shared_minus_reference_relative_error": float(
            np.mean([np.mean(x) for x in delta_by_seed])),
        "hierarchical_bootstrap_95_percentile_CI": [
            float(x) for x in np.percentile(means, [2.5, 97.5])
        ],
        "bootstrap_replicates": replicates,
        "resampling": "seeds with replacement, then test stimuli within each sampled seed",
    }


def main():
    all_results = []
    deltas = {"graph": [], "spherical": [], "edgewise": []}
    shared_reg_selected = []
    forman_norms = []
    for seed in SEEDS:
        # The synthetic observation noise and stimulus split both follow this seed.
        base.SEED = seed
        records, skipped = base.build_dataset()
        n = len(records)
        order = np.random.default_rng(seed + 1).permutation(n)
        n_train, n_val = int(0.70*n), int(0.15*n)
        train = order[:n_train]
        val = order[n_train:n_train+n_val]
        test = order[n_train+n_val:]

        frames, covered, state_counts = base.fit_state_frames(records, train)
        features = base.build_features(records, frames)
        y = np.log(np.asarray([r["target_z"] for r in records]))

        graph_lap = base.laplacian_matrix(Q6BinocularSheaf.flat())
        spherical_lap = base.laplacian_matrix(build_spherical_q6_sheaf(frames))
        x_graph = features @ (np.eye(128)-base.TAU*graph_lap).T
        x_spherical = features @ (np.eye(128)-base.TAU*spherical_lap).T

        graph_metrics, graph_z, z_true = base.score_model(x_graph, y, train, val, test)
        spherical_metrics, spherical_z, _ = base.score_model(
            x_spherical, y, train, val, test)

        edgewise_params = fit_edge_restrictions(features, train,
                                                regularization=0.05,
                                                max_deviation=0.45)
        edgewise_lap = learned_sheaf_laplacian(edgewise_params)
        x_edgewise, edgewise_tau = filtered_features(features, edgewise_lap)
        edgewise_metrics, edgewise_z, _ = base.score_model(
            x_edgewise, y, train, val, test)

        # Select the shrinkage strength using validation RMSE only.
        candidates = []
        for reg in SHARED_REGULARIZATION_GRID:
            params = fit_direction_shared_restrictions(
                features, train, regularization=reg,
                max_deviation=SHARED_MAX_DEVIATION)
            lap = learned_sheaf_laplacian(params)
            x_candidate, tau = filtered_features(features, lap)
            metrics, _z, _truth = base.score_model(
                x_candidate, y, train, val, test)
            candidates.append((metrics["validation_log_rmse"], reg, params, lap, tau))
        candidates.sort(key=lambda item: (item[0], item[1]))
        best_val, best_reg, shared_params, shared_lap, shared_tau = candidates[0]
        shared_features, _ = filtered_features(features, shared_lap)
        shared_metrics, shared_z, _ = base.score_model(
            shared_features, y, train, val, test)
        shared_reg_selected.append(best_reg)

        z_true_arr = np.asarray(z_true)
        err_shared = np.abs(shared_z-z_true_arr)/z_true_arr
        deltas["graph"].append(err_shared-np.abs(graph_z-z_true_arr)/z_true_arr)
        deltas["spherical"].append(
            err_shared-np.abs(spherical_z-z_true_arr)/z_true_arr)
        deltas["edgewise"].append(
            err_shared-np.abs(edgewise_z-z_true_arr)/z_true_arr)

        split = block_bochner_weitzenboeck(shared_lap, block_size=2)
        eigenvalues = np.linalg.eigvalsh(shared_lap)
        t_values = 0.5*(shared_params.left_scales-shared_params.right_scales)
        direction_values = np.asarray([
            t_values[next(i for i, edge in enumerate(__import__(
                "src.q6_sheaf_vision", fromlist=["q6_edges"]).q6_edges())
                if edge[2] == k)]
            for k in range(6)
        ])
        forman_norms.append(float(np.linalg.norm(split.forman, ord="fro")))

        all_results.append({
            "seed": seed,
            "stimuli_used": n,
            "stimuli_skipped": skipped,
            "split_sizes": {"train": len(train), "validation": len(val), "test": len(test)},
            "training_states_observed": covered,
            "training_states_unobserved": 64-covered,
            "sector_49_training_mass_fraction": float(
                sum(state_counts[8*a+b] for a in range(1,8)
                    for b in range(1,8))/max(1.0, state_counts.sum())),
            "metrics": {
                "ordinary_graph": graph_metrics,
                "orthogonal_spherical_sheaf": spherical_metrics,
                "edgewise_learned_384_parameter": edgewise_metrics,
                "direction_shared_12_parameter": shared_metrics,
            },
            "selected_shared_regularization": best_reg,
            "selected_validation_log_rmse": best_val,
            "candidate_validation_log_rmse": [
                {"regularization": item[1], "validation_log_rmse": item[0]}
                for item in candidates
            ],
            "operator": {
                "parameter_count": 12,
                "laplacian_min_eigenvalue": float(eigenvalues[0]),
                "laplacian_max_eigenvalue": float(eigenvalues[-1]),
                "bochner_min_eigenvalue": split.bochner_min_eigenvalue,
                "decomposition_reconstruction_error": split.reconstruction_error,
                "forman_frobenius_norm": float(np.linalg.norm(split.forman, ord="fro")),
                "forman_nonzero_vertex_blocks": int(sum(
                    np.linalg.norm(block, ord="fro") > 1e-9
                    for block in split.forman_blocks)),
                "gain_min": float(min(shared_params.left_scales.min(),
                                      shared_params.right_scales.min())),
                "gain_max": float(max(shared_params.left_scales.max(),
                                      shared_params.right_scales.max())),
                "direction_t_values": direction_values.tolist(),
                "edgewise_reference_filter_tau": edgewise_tau,
                "shared_filter_tau": shared_tau,
            },
        })
        if split.reconstruction_error > 1e-8:
            raise AssertionError("Bochner-Forman decomposition failed")
        if split.bochner_min_eigenvalue < -1e-8 or eigenvalues[0] < -1e-8:
            raise AssertionError("PSD certificate failed")

    comparisons = {
        name: hierarchical_bootstrap(values, 20261290+i)
        for i, (name, values) in enumerate(deltas.items())
    }
    mean_metrics = {}
    metric_names = (
        "ordinary_graph", "orthogonal_spherical_sheaf",
        "edgewise_learned_384_parameter", "direction_shared_12_parameter")
    for model in metric_names:
        mean_metrics[model] = {
            key: float(np.mean([row["metrics"][model][key] for row in all_results]))
            for key in ("test_log_rmse", "test_mean_absolute_relative_error",
                        "test_median_absolute_relative_error")
        }

    report = {
        "status": "NUMERIC_FIVE_SEED_SYNTHETIC_BENCHMARK",
        "scope": "D6 binocular synthetic observations -> Q6 local tangent features -> learned sheaf diffusion -> depth ridge readout",
        "protocol": {
            "seeds": list(SEEDS),
            "stimuli_per_seed": 2025,
            "observations_per_stimulus": base.NOBS,
            "noise_sigma_rad": base.SIGMA,
            "split": "70/15/15 by stimulus, independently permuted for each seed",
            "restriction_fit": "training only",
            "shared_parameterization": "six direction classes, two diagonal stalk coordinates per class; 12 total parameters",
            "symmetric_gauge": "A_e=diag(1+t_k), B_e=diag(1-t_k)",
            "max_gain_deviation": SHARED_MAX_DEVIATION,
            "regularization_grid": list(SHARED_REGULARIZATION_GRID),
            "regularization_selection": "validation log-RMSE only",
            "readout": "same validation-selected ridge protocol as base D6 audit",
            "bootstrap": "hierarchical paired bootstrap over seeds and held-out stimuli",
        },
        "q6": {"vertices":64,"edges":192,"partition":[1,7,7,49]},
        "mean_test_metrics_across_seeds": mean_metrics,
        "shared_minus_reference_relative_error": comparisons,
        "selected_regularization_by_seed": shared_reg_selected,
        "mean_shared_forman_frobenius_norm": float(np.mean(forman_norms)),
        "per_seed": all_results,
        "epistemic_limits": {
            "synthetic_only": True,
            "human_eye_tracking": "NOT_USED",
            "neural_data": "NOT_USED",
            "physiological_claim": "NOT_MADE",
            "49_sector_mechanism": "NOT_ESTABLISHED",
            "bootstrap_unit": "synthetic stimuli nested within five independently seeded datasets; this does not replace independent human participants",
        },
    }
    out = Path(__file__).resolve().parents[1] / "audits" / "Q6_D6_CONSTRAINED_MULTISEED.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

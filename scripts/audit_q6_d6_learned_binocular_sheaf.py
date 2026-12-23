#!/usr/bin/env python3
"""Train-only learned-restriction benchmark for binocular Q6 D6."""
from __future__ import annotations

import json
from pathlib import Path
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.q6_d6_binocular import build_spherical_q6_sheaf  # noqa: E402
from src.q6_learned_binocular_sheaf import (  # noqa: E402
    fit_edge_restrictions, forman_block_norms, heldout_node_residual_profile,
    learned_sheaf_laplacian,
)
from src.q6_sheaf_vision import Q6BinocularSheaf  # noqa: E402
from src.q6_weitzenbock import block_bochner_weitzenboeck  # noqa: E402
from scripts import audit_q6_d6_sheaf_benchmark as base  # noqa: E402


def rankdata(values):
    order = np.argsort(values, kind="mergesort")
    ranks = np.empty(len(values), dtype=float)
    ranks[order] = np.arange(len(values), dtype=float)
    return ranks


def correlation(a, b):
    a, b = np.asarray(a, dtype=float), np.asarray(b, dtype=float)
    if np.std(a) < 1e-15 or np.std(b) < 1e-15:
        return None
    return float(np.corrcoef(a, b)[0, 1])


def main():
    records, skipped = base.build_dataset()
    n = len(records)
    rng = np.random.default_rng(base.SEED + 1)
    order = rng.permutation(n)
    n_train, n_val = int(0.70*n), int(0.15*n)
    train = order[:n_train]
    val = order[n_train:n_train+n_val]
    test = order[n_train+n_val:]

    frames, covered, state_counts = base.fit_state_frames(records, train)
    features = base.build_features(records, frames)
    y = np.log(np.asarray([r["target_z"] for r in records]))

    # Baselines reproduce the existing benchmark protocol.
    graph = Q6BinocularSheaf.flat()
    spherical = build_spherical_q6_sheaf(frames)
    graph_lap = base.laplacian_matrix(graph)
    spherical_lap = base.laplacian_matrix(spherical)
    graph_filter = np.eye(128) - base.TAU*graph_lap
    spherical_filter = np.eye(128) - base.TAU*spherical_lap
    x_graph = features @ graph_filter.T
    x_spherical = features @ spherical_filter.T

    # Fit only on the training partition. Validation/test never calibrate maps.
    params = fit_edge_restrictions(features, train)
    learned_lap = learned_sheaf_laplacian(params)
    eigenvalues = np.linalg.eigvalsh(learned_lap)
    lambda_max = float(eigenvalues[-1])
    learned_tau = 0.9 / lambda_max if lambda_max > 1e-12 else 0.0
    learned_filter = np.eye(128) - learned_tau*learned_lap
    x_learned = features @ learned_filter.T

    graph_metrics, graph_z, z_true = base.score_model(x_graph, y, train, val, test)
    spherical_metrics, spherical_z, _ = base.score_model(
        x_spherical, y, train, val, test)
    learned_metrics, learned_z, _ = base.score_model(x_learned, y, train, val, test)

    def paired_delta(a, b, seed):
        ea = np.abs(a-z_true)/z_true
        eb = np.abs(b-z_true)/z_true
        delta = ea-eb
        boot_rng = np.random.default_rng(seed)
        boot = np.asarray([
            np.mean(delta[boot_rng.integers(0, len(delta), len(delta))])
            for _ in range(2000)
        ])
        return {
            "mean_learned_minus_reference": float(np.mean(delta)),
            "median_learned_minus_reference": float(np.median(delta)),
            "bootstrap_95_percentile_CI_mean": [
                float(x) for x in np.percentile(boot, [2.5, 97.5])
            ],
            "replicates": 2000,
            "interpretation": (
                "LEARNED_LOWER_ERROR_IN_THIS_SYNTHETIC_BENCHMARK"
                if np.percentile(boot, 97.5) < 0 else
                "LEARNED_HIGHER_ERROR_IN_THIS_SYNTHETIC_BENCHMARK"
                if np.percentile(boot, 2.5) > 0 else
                "NO_DEMONSTRATED_DIFFERENCE"
            ),
        }

    split = block_bochner_weitzenboeck(learned_lap, block_size=2)
    forman = forman_block_norms(learned_lap)
    residual = heldout_node_residual_profile(features[test], params)
    pearson = correlation(forman, residual)
    spearman = correlation(rankdata(forman), rankdata(residual))

    edge_t = 0.5*(params.left_scales-params.right_scales)
    report = {
        "status": "NUMERIC_SYNTHETIC_TRAIN_ONLY_LEARNED_SHEAF_BENCHMARK",
        "scope": "D6 binocular disparity features -> learned Q6 edge restrictions -> depth readout",
        "protocol": {
            "stimuli_used": n,
            "stimuli_skipped_nontriangulable": skipped,
            "split": "70/15/15 by stimulus; same deterministic split as base benchmark",
            "seed": base.SEED,
            "restriction_fit": "training features only; one positive diagonal gain pair per edge and stalk coordinate",
            "calibration_objective": "min_t sum_train(((1+t)x_u-(1-t)x_v)^2) + 2 lambda_e t^2",
            "regularization": params.regularization,
            "max_gain_deviation": params.max_deviation,
            "learned_filter_tau": learned_tau,
            "readout": "same validation-selected ridge readout as baseline",
        },
        "q6": {
            "vertices": 64,
            "edges": 192,
            "partition": [1, 7, 7, 49],
            "training_states_observed": covered,
            "training_states_unobserved": 64-covered,
            "sector_49_training_mass_fraction": float(
                sum(state_counts[8*a+b] for a in range(1, 8)
                    for b in range(1, 8))/max(1.0, state_counts.sum())
            ),
        },
        "metrics": {
            "ordinary_graph_diffusion": graph_metrics,
            "orthogonal_spherical_sheaf": spherical_metrics,
            "learned_nonorthogonal_sheaf": learned_metrics,
        },
        "paired_comparisons": {
            "learned_vs_graph": paired_delta(learned_z, graph_z, base.SEED+31),
            "learned_vs_spherical": paired_delta(learned_z, spherical_z, base.SEED+32),
        },
        "learned_operator": {
            "laplacian_min_eigenvalue": float(eigenvalues[0]),
            "laplacian_max_eigenvalue": lambda_max,
            "bochner_min_eigenvalue": split.bochner_min_eigenvalue,
            "decomposition_reconstruction_error": split.reconstruction_error,
            "forman_frobenius_norm": float(np.linalg.norm(split.forman, ord="fro")),
            "forman_nonzero_vertex_blocks": int(np.sum(forman > 1e-9)),
            "gain_min": float(min(params.left_scales.min(), params.right_scales.min())),
            "gain_max": float(max(params.left_scales.max(), params.right_scales.max())),
            "mean_absolute_edge_gain_asymmetry": float(np.mean(np.abs(edge_t))),
        },
        "forman_localization_diagnostic": {
            "target": "held-out edge-consistency residual energy, attributed equally to incident vertices",
            "pearson_correlation_forman_norm_vs_heldout_residual": pearson,
            "spearman_correlation_forman_norm_vs_heldout_residual": spearman,
            "interpretation": "DESCRIPTIVE_ONLY_NOT_A_CAUSAL_OR_PHYSIOLOGICAL_CLAIM",
        },
        "epistemic_limits": {
            "human_validation": "NOT_PERFORMED",
            "physiological_claim": "NOT_MADE",
            "learned_restrictions": "synthetic calibration from training-only features; not learned from human eye-tracking or neural data",
            "49_sector_mechanism": "NOT_ESTABLISHED",
        },
    }
    if split.reconstruction_error > 1e-8:
        raise AssertionError("Bochner-Forman decomposition failed to reconstruct learned Laplacian")
    if split.bochner_min_eigenvalue < -1e-8:
        raise AssertionError("Bochner term is not PSD")
    if eigenvalues[0] < -1e-8:
        raise AssertionError("learned sheaf Laplacian is not PSD")
    out = Path(__file__).resolve().parents[1] / "audits" / "Q6_D6_LEARNED_BINOCULAR_SHEAF.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

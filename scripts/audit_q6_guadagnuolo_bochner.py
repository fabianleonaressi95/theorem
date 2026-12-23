#!/usr/bin/env python3
"""Generate reproducible JSON audit comparing Q6 against Guadagnuolo et al. (2026)."""
from __future__ import annotations

import json
import sys
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO))

from src.q6_guadagnuolo_audit import (
    anisotropic_bochner_sheaf_example,
    anisotropic_gremban_walk_audit,
    bochner_forman_q6_audit,
    cheeger_frustration_audit,
    harmonic_morphism_audit,
    random_partition_conformality_residual,
    random_partition_conformality_audit,
    train_q6_sheaf_mpnn_conviction_audit,
)
from src.q6_sheaf_vision import q6_edges
from src.q6_vector_sheaf import Q6VectorSheaf


def main() -> None:
    rng = np.random.default_rng(20261223)
    flat = Q6VectorSheaf.constant(rank=2)
    transports = {
        (u, v): np.linalg.qr(rng.normal(size=(2, 2)))[0]
        for u, v, _ in q6_edges()
    }
    curved = Q6VectorSheaf.from_edge_transports(transports, rank=2)

    out = {
        "audit": "Q6_GUADAGNUOLO_BOCHNER_HARMONIC",
        "references": ["arXiv:2610.28455v3", "arXiv:2604.08386v2"],
        "bochner_weitzenboeck_q6": {
            "flat_r2_deg0": bochner_forman_q6_audit(flat, 0),
            "flat_r2_deg1": bochner_forman_q6_audit(flat, 1),
            "flat_r2_deg2": bochner_forman_q6_audit(flat, 2),
            "curved_r2_deg0": bochner_forman_q6_audit(curved, 0),
            "curved_r2_deg1": bochner_forman_q6_audit(curved, 1),
            "curved_r2_deg2": bochner_forman_q6_audit(curved, 2),
        },
        "harmonic_morphisms_q6": {
            **{f"Q6_to_Q{k}": harmonic_morphism_audit(tuple(range(k))) for k in range(1, 6)},
            "Q6_to_Q3_right": harmonic_morphism_audit((3, 4, 5)),
            "Q6_to_Q3_nonconsecutive": harmonic_morphism_audit((0, 2, 4)),
            "random_balanced_partition_negative_control": random_partition_conformality_audit(),
        },
        "cheeger_and_frustration_q6": {
            "flat_r2": cheeger_frustration_audit(flat),
            "curved_r2": cheeger_frustration_audit(curved),
        },
        "gremban_random_walk_q6": {
            "flat_r2": anisotropic_gremban_walk_audit(flat, n_steps=50),
            "curved_r2_isotropic": anisotropic_gremban_walk_audit(curved, n_steps=50),
            "anisotropic_gl2": anisotropic_gremban_walk_audit(anisotropic_bochner_sheaf_example(), n_steps=50),
        },
        "conviction_score_sheaf_mpnn_q6": train_q6_sheaf_mpnn_conviction_audit(),
    }
    out_path = REPO / "audits" / "Q6_GUADAGNUOLO_AUDIT.json"
    out_path.write_text(json.dumps(out, indent=2) + "\n")
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()

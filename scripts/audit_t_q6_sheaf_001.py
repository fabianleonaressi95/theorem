"""Reproducible audit for the first explicit Q6 cellular local-system example."""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np

from src.q6_cellular_sheaf import Q6CellularLocalSystem


def main() -> None:
    models = {
        "scalar_trivial": Q6CellularLocalSystem.trivial(rank=1),
        "rank2_trivial": Q6CellularLocalSystem.trivial(rank=2),
        "rank2_flat_isotropic_gauge_trivial": Q6CellularLocalSystem(
            tuple(np.diag([2.0, 3.0]) for _ in range(6))
        ),
        "rank2_flat_anisotropic": Q6CellularLocalSystem.anisotropic_diagonal(
            (2, 3, 5, 7, 11, 13)
        ),
    }
    report = {
        "title": "T-Q6-SHEAF-001",
        "status": "NUMERIC_WITH_EXACT_ALGEBRAIC_IDENTITIES",
        "models": {name: model.summary() for name, model in models.items()},
        "equivariance": {
            "isotropic_S6_residual": models["rank2_flat_isotropic_gauge_trivial"].equivariance_residual(
                (2, 5, 1, 4, 0, 3)
            )
        },
        "limitations": [
            "Floating-point matrix assembly and eigenspectra are NUMERIC.",
            "The identity d1*d0=0 follows algebraically from pairwise commuting transports.",
            "The anisotropic model is not S6-equivariant; it retains only coordinate symmetries preserving its transport assignment.",
            "All commuting constant transports on this cube are gauge-equivalent to the trivial local system.",
            "This is a flat local system, so every square holonomy is identity.",
            "Nontrivial face curvature requires a separate curved-connection complex and is not claimed here.",
            "No claim is made about the full GL(3,2) x GL(3,2) symmetry group."
        ],
    }
    path = Path("audits/T_Q6_SHEAF_001.json")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

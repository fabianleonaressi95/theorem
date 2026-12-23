#!/usr/bin/env python3
"""Exact block Bochner--Weitzenboeck audit for the Q6 binocular connection."""
from __future__ import annotations

import json
from pathlib import Path
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.q6_sheaf_vision import Q6BinocularSheaf  # noqa: E402
from src.q6_weitzenbock import (  # noqa: E402
    block_bochner_weitzenboeck, dense_sheaf_laplacian,
)


def main() -> None:
    cases = {
        "flat_connection": Q6BinocularSheaf.flat(),
        "orthogonal_coordinate_connection": Q6BinocularSheaf.coordinate_rotations(
            (0.1, -0.2, 0.3, -0.4, 0.5, -0.6)
        ),
    }
    report = {
        "status": "EXACT_CERTIFICATE_WITH_FLOATING_POINT_TOLERANCE",
        "scope": "degree-zero rank-two Q6 binocular connection sheaf",
        "decomposition": "A = B + F; B_ij=A_ij off diagonal; B_ii=sum_j sqrt(A_ij A_ij^T); F=A-B",
        "cases": {},
        "interpretation": {
            "forman_remainder": (
                "zero for orthogonal connection transports; this is expected because "
                "each off-diagonal block has matrix absolute value equal to identity"
            ),
            "physiology": "NO_PHYSIOLOGICAL_CLAIM",
            "optical_curvature": "NOT_THE_SAME_OBJECT",
            "next_model_question": (
                "A nonzero vertex Forman profile requires a more general learned/non-orthogonal "
                "cellular sheaf operator; it must be estimated and validated, not inserted by hand."
            ),
        },
    }
    for name, sheaf in cases.items():
        a = dense_sheaf_laplacian(sheaf)
        split = block_bochner_weitzenboeck(a, block_size=2)
        profile = []
        for block in split.forman_blocks:
            profile.extend(np.linalg.eigvalsh(block).tolist())
        result = {
            "dimension": int(a.shape[0]),
            "reconstruction_frobenius_error": split.reconstruction_error,
            "bochner_min_eigenvalue": split.bochner_min_eigenvalue,
            "bochner_max_eigenvalue": float(np.linalg.eigvalsh(split.bochner).max()),
            "forman_frobenius_norm": float(np.linalg.norm(split.forman, ord="fro")),
            "forman_profile_eigenvalue_range": [
                float(min(profile)), float(max(profile))
            ],
            "forman_nonzero_blocks": int(sum(
                np.linalg.norm(block, ord="fro") > 1e-9
                for block in split.forman_blocks
            )),
        }
        if result["reconstruction_frobenius_error"] > 1e-9:
            raise AssertionError(f"{name}: decomposition identity failed")
        if result["bochner_min_eigenvalue"] < -1e-8:
            raise AssertionError(f"{name}: Bochner term is not PSD")
        if result["forman_frobenius_norm"] > 1e-8:
            raise AssertionError(f"{name}: orthogonal connection should have F=0")
        report["cases"][name] = result

    out = Path(__file__).resolve().parents[1] / "audits" / "Q6_D6_BOCHNER_WEITZENBOECK.json"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

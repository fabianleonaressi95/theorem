"""Prove the panel-plane multiplicity distinction between Stachel M_O and M_T.

M_O has eight distinct panel planes (octahedral face planes). M_T has four
distinct panel planes, each occupied by two panels (tetrahedral face planes).
This multiplicity is invariant under rigid motions and rules out an intersection
of the two branches as fully labelled rigid-panel configurations, even though
their convex hulls can both be octahedra at special endpoints.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audit_vesica_jitterbug_stachel_reconstruction import reconstruct as reconstruct_mo
from scripts.audit_vesica_jitterbug_stachel_mt_reconstruction import reconstruct as reconstruct_mt


def _plane_key(normal, point, digits=9):
    n = np.asarray(normal, dtype=float)
    n = n / np.linalg.norm(n)
    d = float(n @ np.asarray(point, dtype=float))
    # Canonicalize the unoriented plane: (n,d) and (-n,-d) are identical.
    first = next((x for x in n if abs(float(x)) > 1e-10), 1.0)
    if first < 0:
        n, d = -n, -d
    return tuple(np.round(np.r_[n, d], digits))


def plane_multiplicities_mo(t):
    report = reconstruct_mo(t)
    counts = {}
    for panel in report["face_geometry"].values():
        vertices = np.asarray(panel["vertices"], dtype=float)
        normal = np.asarray(panel["outward_normal"], dtype=float)
        key = _plane_key(normal, vertices.mean(axis=0))
        counts[key] = counts.get(key, 0) + 1
    return sorted(counts.values())


def plane_multiplicities_mt(lam):
    report = reconstruct_mt(lam)
    counts = {}
    for panel in report["panels"].values():
        vertices = np.asarray(panel["vertices"], dtype=float)
        normal = np.asarray(panel["geometric_outward_normal"], dtype=float)
        key = _plane_key(normal, vertices.mean(axis=0))
        counts[key] = counts.get(key, 0) + 1
    return sorted(counts.values())


def audit():
    mo_samples = [0.1, 0.25, 0.5, 0.75, 0.9]
    mt_samples = [0.1, 0.2, 1.0 / 3.0, 0.4, 0.49]
    mo = {str(t): plane_multiplicities_mo(t) for t in mo_samples}
    mt = {str(lam): plane_multiplicities_mt(lam) for lam in mt_samples}
    mo_ok = all(values == [1] * 8 for values in mo.values())
    mt_ok = all(values == [2] * 4 for values in mt.values())
    return {
        "status": "PASS" if mo_ok and mt_ok else "FAIL",
        "M_O": {
            "samples": mo,
            "distinct_panel_plane_count": 8,
            "multiplicity_pattern": "eight distinct planes, one panel per plane",
        },
        "M_T": {
            "samples": mt,
            "distinct_panel_plane_count": 4,
            "multiplicity_pattern": "four distinct planes, two panels per plane",
        },
        "invariant": (
            "The number and multiplicity of distinct unoriented panel planes are "
            "preserved by any rigid motion and any relabelling of the eight panels. "
            "Therefore M_O and M_T do not intersect as fully labelled rigid-panel "
            "configurations on these branches. Their octahedral endpoint solids "
            "share a convex-hull type, not a common panel configuration."
        ),
        "epistemic_status": (
            "LITERATURE_STRUCTURE_RECONSTRUCTED_ANALYTICALLY; "
            "PLANE_MULTIPLICITY_NUMERICALLY_VERIFIED; NOT_PHYSICAL_METROLOGY"
        ),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--all-samples", action="store_true")
    args = parser.parse_args()
    report = audit()
    print(json.dumps(report, indent=2))
    if report["status"] != "PASS":
        raise SystemExit("M_O/M_T panel-plane separation audit failed")


if __name__ == "__main__":
    main()

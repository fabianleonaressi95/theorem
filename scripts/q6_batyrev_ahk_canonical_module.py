#!/usr/bin/env python3
"""Exact finite search target for a Batyrev--AHK canonical-module quotient.

This script computes the seven S_6-orbits in Int(Pi_6), the initial
canonical-module dimensions, and the required AHK multiplication-rank
profile. It does NOT compute the ranks of multiplication by a candidate eta.
"""
from __future__ import annotations

from collections import Counter
import importlib.util
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "scripts" / "q6_permutohedral_batyrev_jacobian.py"
SPEC = importlib.util.spec_from_file_location("q6_permutohedral_batyrev_jacobian", SOURCE)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


def certificate() -> dict:
    data = MODULE.certificate()
    points = MODULE.lattice_points()
    interior = MODULE.interior_points(points)
    orbit_counts = Counter(tuple(sorted(x)) for x in interior)
    orbits = [
        {"sorted_coordinate_multiset": list(kind), "orbit_size": count}
        for kind, count in sorted(orbit_counts.items())
    ]

    face = data["interior_module_face_resolution"]
    canonical_dimensions = {
        "degree_1": len(interior),
        "degree_2": face["D_delta_degree_two_dimension"],
        "degree_3": face["D_delta_degree_three_dimension"],
    }
    assert canonical_dimensions == {
        "degree_1": 560,
        "degree_2": 23921,
        "degree_3": 83006,
    }
    assert len(orbits) == 7
    assert sum(row["orbit_size"] for row in orbits) == 560

    return {
        "status": "EXACT_CANONICAL_MODULE_SEARCH_TARGET_ONLY",
        "canonical_module_dimensions_certified": canonical_dimensions,
        "full_jacobian_hilbert_vector": [1, 2926, 45106, 83006, 23921, 560],
        "canonical_module_hilbert_vector_degrees_1_to_6": [
            560, 23921, 83006, 45106, 2926, 1
        ],
        "ahk_eulerian_target_rank_profile": [1, 57, 302, 302, 57, 1],
        "interior_point_S6_orbit_count": len(orbits),
        "interior_point_S6_orbits": orbits,
        "candidate_eta_search_space_if_invariant": "Q(A_x)-linear combinations of the seven orbit sums",
        "eta_multiplication_ranks_computed": False,
        "next_required_computation": "exact ranks of R_f^k -> D_Delta,f^(k+1) induced by candidate eta",
    }


if __name__ == "__main__":
    print(json.dumps(certificate(), indent=2))

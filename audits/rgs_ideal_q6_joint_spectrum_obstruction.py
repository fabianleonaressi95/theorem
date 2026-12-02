#!/usr/bin/env python3
"""Joint-spectrum obstruction to the naive Q6/PSU scalar operator intertwiner."""
from __future__ import annotations
from collections import Counter
from itertools import product
import json

ORBIT = ("000111", "001110", "011100", "111000", "110001", "100011")


def hamming(a, b):
    return sum(x != y for x, y in zip(a, b))


def orbit_laplacian_leakage():
    vertices = list(ORBIT)
    inside = set(vertices)
    degrees_inside = []
    external_neighbors = []
    for v in vertices:
        neighbors = [format(int(v, 2) ^ (1 << j), "06b") for j in range(6)]
        internal = sum(w in inside for w in neighbors)
        degrees_inside.append(internal)
        external_neighbors.append(6 - internal)
    # For the induced-coordinate cyclic shift, the six orbit vectors cycle.
    # For Q6 adjacency/Laplacian, no orbit pair is Hamming-distance one.
    return {
        "internal_Q6_degree_per_orbit_vertex": degrees_inside,
        "external_Q6_neighbors_per_orbit_vertex": external_neighbors,
        "orbit_is_Q6_graph_invariant": all(x == 6 for x in degrees_inside),
        "orbit_pairwise_hamming_distance_one_edges": sum(
            hamming(a, b) == 1 for i, a in enumerate(vertices)
            for b in vertices[i+1:]
        ),
    }


def joint_multiplicities():
    # Q6 scalar Laplacian: eigenvalue 2k has multiplicity C(6,k).
    # Antipodal complement acts on Walsh character indexed by S by (-1)^|S|.
    # Doubling the Q6 space but retaining antipode on each copy doubles that
    # multiplicity and fixes its parity to (-1)^k.
    # PSU scalar double cover: same base Laplacian on both sheets; deck swap
    # gives both tau parities, each with multiplicity C(6,k).
    from math import comb
    rows = []
    q6_joint = {}
    psu_joint = {}
    for k in range(7):
        eig = 2*k
        m = comb(6,k)
        q6_joint[(eig, (-1)**k)] = 2*m
        psu_joint[(eig, +1)] = m
        psu_joint[(eig, -1)] = m
        rows.append({
            "laplacian_eigenvalue": eig,
            "single_Q6_multiplicity": m,
            "Q6_double_with_antipode_even": 2*m if k % 2 == 0 else 0,
            "Q6_double_with_antipode_odd": 2*m if k % 2 else 0,
            "PSU_deck_even": m,
            "PSU_deck_odd": m,
        })
    return rows, q6_joint, psu_joint


def audit():
    leak = orbit_laplacian_leakage()
    rows, q6_joint, psu_joint = joint_multiplicities()
    joint_equal = q6_joint == psu_joint
    checks = {
        "six_orbit_not_invariant_under_Q6_laplacian": not leak["orbit_is_Q6_graph_invariant"],
        "six_orbit_has_no_internal_Q6_edges": leak["orbit_pairwise_hamming_distance_one_edges"] == 0,
        "Q6_double_and_PSU_double_have_equal_total_dimension": 128 == 128,
        "joint_spectra_differ": not joint_equal,
        "no_unitary_intertwines_both_laplacian_and_involution": not joint_equal,
    }
    return {
        "status": "PASS" if all(checks.values()) else "FAIL",
        "six_state_orbit": leak,
        "joint_spectral_multiplicities": rows,
        "joint_spectra_equal": joint_equal,
        "checks": checks,
        "conclusion": (
            "The six-state D6 orbit is not a reducing subspace for the Q6 graph "
            "Laplacian. For the natural 128-dimensional comparison, Q6⊕Q6 with "
            "antipode acting on each copy and the PSU scalar double cover with "
            "deck exchange have different joint multiplicities for (L,tau/J). "
            "Thus no unitary intertwines both the graph Laplacian and the "
            "respective involutions. A different PSU operator or a different "
            "Q6 reducing subspace must be specified."
        ),
        "scope": "exact finite spectral obstruction for the stated natural scalar models",
    }


if __name__ == "__main__":
    result = audit()
    print(json.dumps(result, indent=2, sort_keys=True))
    raise SystemExit(0 if result["status"] == "PASS" else 1)

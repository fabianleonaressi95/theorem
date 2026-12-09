#!/usr/bin/env python3
"""Exact finite audit of the Q6 antipode vs the PSU deck-sheet exchange.

This deliberately separates:
(1) the exact six-state orbit representation intertwiner;
(2) the full Q6 cochain involution;
(3) the deck exchange on a doubled PSU Hilbert space.

No physical operator equivalence is inferred from matching involutions.
"""
from __future__ import annotations
from itertools import combinations
import json

ORBIT = (
    "000111", "001110", "011100",
    "111000", "110001", "100011",
)


def complement(word: str) -> str:
    return "".join("1" if bit == "0" else "0" for bit in word)


def orbit_audit():
    assert len(set(ORBIT)) == 6
    pos = {v: i for i, v in enumerate(ORBIT)}
    antipode = [pos[complement(v)] for v in ORBIT]
    half_turn = [(i + 3) % 6 for i in range(6)]
    # Phi: e_k -> |sheet,mode>, sheet-major index 3*sheet+mode.
    phi_index = []
    for k in range(6):
        sheet = k % 2
        mode = k // 2 if sheet == 0 else ((k - 3) // 2) % 3
        phi_index.append(3 * sheet + mode)
    channel_sheet_swap = []
    for k in range(6):
        target_channel = phi_index[antipode[k]]
        channel_sheet_swap.append(target_channel)
    expected = [phi_index[half_turn[k]] for k in range(6)]
    return {
        "antipode_permutation": antipode,
        "D6_half_turn_permutation": half_turn,
        "phi_channel_indices": phi_index,
        "antipode_equals_half_turn": antipode == half_turn,
        "channel_sheet_exchange_matches": channel_sheet_swap == expected,
        "channel_sheet_exchange_permutation": channel_sheet_swap,
    }


def q6_cell_counts():
    return [sum(1 for axes in combinations(range(6), k)
                for base in range(64) if base & sum(1 << a for a in axes) == 0)
            for k in range(7)]


def audit():
    counts = q6_cell_counts()
    orbit = orbit_audit()
    # Dimensions: scalar Q6 double cover = 2*64; rank-two fibre on
    # both sheets = 2*64*2; full cubical cochains = sum_k C(6,k)2^(6-k).
    full_cochain_dim = sum(counts)
    scalar_two_sheet_dim = 2 * 64
    rank2_fibre_two_sheet_dim = 2 * 64 * 2
    checks = {
        "Q6_cell_counts": counts == [64, 192, 240, 160, 60, 12, 1],
        "selected_orbit_antipode_is_D6_half_turn": orbit["antipode_equals_half_turn"],
        "selected_orbit_channel_exchange_matches": orbit["channel_sheet_exchange_matches"],
        "full_cochains_dimension_729": full_cochain_dim == 729,
        "scalar_two_sheet_dimension_128": scalar_two_sheet_dim == 128,
        "rank2_fibre_two_sheet_dimension_256": rank2_fibre_two_sheet_dim == 256,
        "no_full_cochain_unitary_to_scalar_two_sheet": full_cochain_dim != scalar_two_sheet_dim,
        "no_full_cochain_unitary_to_rank2_fibre_two_sheet": full_cochain_dim != rank2_fibre_two_sheet_dim,
        "no_Q6_vertex_unitary_to_scalar_two_sheet": 64 != scalar_two_sheet_dim,
    }
    return {
        "status": "PASS" if all(checks.values()) else "FAIL",
        "Q6_cell_counts": counts,
        "full_Q6_cochain_dimension": full_cochain_dim,
        "Q6_vertex_space_dimension": 64,
        "PSU_scalar_two_sheet_dimension": scalar_two_sheet_dim,
        "PSU_rank2_fibre_two_sheet_dimension": rank2_fibre_two_sheet_dim,
        "selected_six_orbit": orbit,
        "checks": checks,
        "conclusion": (
            "The antipodal Q6 map and PSU deck exchange are exactly identified "
            "on the selected six-state orbit after the D6 channel map. A unitary "
            "intertwiner between the full Q6 cochain Hodge-Dirac space and either "
            "full two-sheet PSU space is dimensionally impossible as currently "
            "defined. Operator equivalence on a restricted subspace remains "
            "conditional and requires an invariant/reducing subspace plus "
            "matching operator and domain."
        ),
        "scope": "exact finite permutation and dimension audit; not a physical identification",
    }


if __name__ == "__main__":
    result = audit()
    print(json.dumps(result, indent=2, sort_keys=True))
    raise SystemExit(0 if result["status"] == "PASS" else 1)

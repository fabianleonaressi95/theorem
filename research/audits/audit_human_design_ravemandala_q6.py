#!/usr/bin/env python3
"""Exact audit of the Human Design Rave Mandala / zodiac overlay and Q6 order.

Conventions:
- tropical longitude in degrees, Aries begins at 0;
- Gate 41 begins at 2 degrees Aquarius (302 degrees);
- Gate width is 360/64 = 45/8 degrees;
- zodiac sign width is 30 degrees;
- King Wen hexagram bits are bottom-line first, yang=1, yin=0.

This is a structural audit only. It makes no claim about Human Design's
interpretive or physical assertions.
"""
from collections import Counter
from fractions import Fraction
import json

GATE_ORDER = [
    41, 19, 13, 49, 30, 55, 37, 63, 22, 36, 25, 17,
    21, 51, 42, 3, 27, 24, 2, 23, 8, 20, 16, 35,
    45, 12, 15, 52, 39, 53, 62, 56, 31, 33, 7, 4,
    29, 59, 40, 64, 47, 6, 46, 18, 48, 57, 32, 50,
    28, 44, 1, 43, 14, 34, 9, 5, 26, 11, 10, 58,
    38, 54, 61, 60,
]

# King Wen numbers 1..64, each six bits bottom-to-top, yang=1.
KING_WEN_BITS = [
    "111111", "000000", "100010", "010001", "111010", "010111", "010000", "000010",
    "111011", "110111", "111000", "000111", "101111", "111101", "001000", "000100",
    "100110", "011001", "110000", "000011", "100101", "101001", "000001", "100000",
    "100111", "111001", "100001", "011110", "010010", "101101", "001110", "011100",
    "001111", "111100", "000101", "101000", "101011", "110101", "001010", "010100",
    "110001", "100011", "111110", "011111", "000110", "011000", "010110", "011010",
    "101110", "011101", "100100", "001001", "001011", "110100", "101100", "001101",
    "011011", "110110", "010011", "110010", "110011", "001100", "101010", "010101",
]

GATE_WIDTH = Fraction(45, 8)
START = Fraction(302)
TURN = Fraction(360)
SIGN_WIDTH = Fraction(30)
SIGNS = [
    "Aries", "Taurus", "Gemini", "Cancer", "Leo", "Virgo",
    "Libra", "Scorpio", "Sagittarius", "Capricorn", "Aquarius", "Pisces",
]


def gate_index(longitude: Fraction) -> int:
    shifted = (longitude - START) % TURN
    return int(shifted // GATE_WIDTH)


def sign_index(longitude: Fraction) -> int:
    return int(longitude // SIGN_WIDTH)


def main() -> None:
    assert len(GATE_ORDER) == 64
    assert sorted(GATE_ORDER) == list(range(1, 65))
    assert len(KING_WEN_BITS) == 64
    assert len(set(KING_WEN_BITS)) == 64

    gate_boundaries = {(START + i * GATE_WIDTH) % TURN for i in range(64)}
    sign_boundaries = {i * SIGN_WIDTH for i in range(12)}
    assert len(gate_boundaries) == 64
    assert len(sign_boundaries) == 12
    assert gate_boundaries.isdisjoint(sign_boundaries)

    boundaries = sorted(gate_boundaries | sign_boundaries)
    assert len(boundaries) == 76
    endpoints = boundaries + [TURN]

    cells = []
    overlap = [[Fraction(0) for _ in range(64)] for _ in range(12)]
    for left, right in zip(endpoints, endpoints[1:]):
        assert right > left
        midpoint = (left + right) / 2
        gi = gate_index(midpoint)
        si = sign_index(midpoint)
        width = right - left
        overlap[si][gi] += width
        cells.append((left, right, si, gi))

    assert len(cells) == 76
    assert sum(map(sum, overlap), Fraction(0)) == TURN
    assert all(width > 0 for row in overlap for width in row if width)
    assert all(sum(row) == SIGN_WIDTH for row in overlap)
    assert all(sum(overlap[s][i] for s in range(12)) == GATE_WIDTH for i in range(64))

    # Exact C4 equivariance: +90 degrees = +3 signs = +16 Gate slots.
    c4_incidence = all(
        overlap[(s + 3) % 12][(i + 16) % 64] == overlap[s][i]
        for s in range(12) for i in range(64)
    )
    assert c4_incidence

    # A 30-degree rotation does not preserve the Gate-boundary set.
    assert all((b + SIGN_WIDTH) % TURN not in gate_boundaries for b in gate_boundaries)
    # No smaller positive zodiac rotation (30 or 60 degrees) preserves the
    # boundary set; the first nontrivial preserving rotation is 90 degrees.
    for rotation in (SIGN_WIDTH, 2 * SIGN_WIDTH):
        assert any((b + rotation) % TURN not in gate_boundaries for b in gate_boundaries)
    assert all((b + 3 * SIGN_WIDTH) % TURN in gate_boundaries for b in gate_boundaries)
    # No reflection in the zodiac dihedral group D12 preserves the Gate grid.
    reflection_preserving = [
        k for k in range(12)
        if all((k * SIGN_WIDTH - b) % TURN in gate_boundaries for b in gate_boundaries)
    ]
    assert reflection_preserving == []

    hamming = []
    for i, gate in enumerate(GATE_ORDER):
        nxt = GATE_ORDER[(i + 1) % 64]
        a = int(KING_WEN_BITS[gate - 1], 2)
        b = int(KING_WEN_BITS[nxt - 1], 2)
        hamming.append((a ^ b).bit_count())
    distance_counts = Counter(hamming)
    assert distance_counts == {1: 34, 2: 16, 3: 8, 4: 4, 5: 2}

    # The +90-degree C4 action is not an automorphism of Q6.
    gate_rotation = {GATE_ORDER[i]: GATE_ORDER[(i + 16) % 64] for i in range(64)}
    q6_edges = [
        (a, b) for a in range(1, 65) for b in range(a + 1, 65)
        if (int(KING_WEN_BITS[a - 1], 2) ^ int(KING_WEN_BITS[b - 1], 2)).bit_count() == 1
    ]
    image_edge_distances = Counter(
        (int(KING_WEN_BITS[gate_rotation[a] - 1], 2)
         ^ int(KING_WEN_BITS[gate_rotation[b] - 1], 2)).bit_count()
        for a, b in q6_edges
    )
    assert image_edge_distances == {1: 128, 5: 64}

    # CRT reconstruction in The Unifier T14, checked on every residue.
    for x in range(12):
        reconstructed = (4 * (x % 3) - 3 * (x % 4)) % 12
        assert reconstructed == x

    report = {
        "gate_count": len(GATE_ORDER),
        "gate_width_degrees": "45/8",
        "sign_count": len(SIGNS),
        "sign_width_degrees": "30",
        "gate_sign_boundary_coincidences": 0,
        "common_refinement_cells": len(cells),
        "incidence_matrix_units": "eighths of a degree; rows=12 signs; columns=64 Gates in Mandala order",
        "incidence_matrix_c4_equivariant": c4_incidence,
        "first_nontrivial_rotation_preserving_gate_partition": "90 degrees (3 signs, 16 Gates)",
        "zodiac_D12_reflections_preserving_gate_partition": [],
        "intersection_with_zodiac_D12_as_partition_symmetries": "C4 rotations only",
        "gate_sign_overlap_total_degrees": "360",
        "gate_order_is_permutation": True,
        "king_wen_bit_convention": "bottom-to-top; yang=1; yin=0",
        "successive_gate_hamming_distance_counts": {
            str(k): distance_counts[k] for k in sorted(distance_counts)
        },
        "mandala_order_is_q6_hamiltonian_cycle": False,
        "c4_gate_permutation_is_q6_automorphism": False,
        "q6_edge_image_hamming_distances_under_c4": {"1": 128, "5": 64},
        "crt_t14_all_12_residues": True,
    }
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()

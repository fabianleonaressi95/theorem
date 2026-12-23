#!/usr/bin/env python3
"""Exact audit of the C60/Q6 label partition 64 = 60 + 3 + 1.

A Q6 label is a pair (u,v) in F_2^3 x F_2^3, encoded by integers 0..7.
The three distinguished axis labels are (e_i,e_i), e_i in {1,2,4};
the distinguished radial/zero label is (0,0).  This is a partition
of labels, not a graph embedding or an eigenspace decomposition.
Only the Python standard library is used.
"""
from __future__ import annotations

from fractions import Fraction
from itertools import product
import json
from pathlib import Path

BITS = (1, 2, 4)
T = tuple(range(8))
Q6 = tuple(product(T, repeat=2))
RADIAL = (0, 0)
AXES = tuple((w, w) for w in BITS)
RESIDUAL = tuple(s for s in Q6 if s != RADIAL and s not in AXES)


def block_name(state: tuple[int, int]) -> str:
    u, v = state
    if u == 0 and v == 0:
        return "zero"
    if v == 0:
        return "left_only"
    if u == 0:
        return "right_only"
    return "mixed"


def apply_matrix(rows: tuple[int, int, int], vector: int) -> int:
    """Apply a 3x3 F2 matrix represented by row bitmasks to vector."""
    out = 0
    for i, row in enumerate(rows):
        if ((row & vector).bit_count() & 1):
            out |= 1 << i
    return out


def rank_f2(rows: tuple[int, int, int]) -> int:
    a = list(rows)
    rank = 0
    for col in range(3):
        pivot = next((i for i in range(rank, 3) if (a[i] >> col) & 1), None)
        if pivot is None:
            continue
        a[rank], a[pivot] = a[pivot], a[rank]
        for i in range(3):
            if i != rank and ((a[i] >> col) & 1):
                a[i] ^= a[rank]
        rank += 1
    return rank


def gl32() -> tuple[tuple[int, int, int], ...]:
    return tuple(rows for rows in product(T, repeat=3) if rank_f2(rows) == 3)


def act_diagonally(g, state):
    u, v = state
    return apply_matrix(g, u), apply_matrix(g, v)



def q5_add(a, b):
    """Add elements a+b*sqrt(5) represented by Fraction pairs."""
    return (a[0] + b[0], a[1] + b[1])


def q5_sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def q5_mul(a, b):
    return (a[0] * b[0] + 5 * a[1] * b[1],
            a[0] * b[1] + a[1] * b[0])


def q5_div(a, b):
    denominator = b[0] * b[0] - 5 * b[1] * b[1]
    if denominator == 0:
        raise ZeroDivisionError("zero divisor in Q(sqrt(5))")
    numerator = q5_mul(a, (b[0], -b[1]))
    return (numerator[0] / denominator, numerator[1] / denominator)


def golden_section_cosine_audit():
    """Exact Stachel tau-cosine identities in Q(sqrt(5))."""
    half = Fraction(1, 2)
    one = (Fraction(1), Fraction(0))
    two = (Fraction(2), Fraction(0))
    three = (Fraction(3), Fraction(0))
    seven = (Fraction(7), Fraction(0))
    sqrt5 = (Fraction(0), Fraction(1))

    t_phi = q5_mul(q5_sub(sqrt5, one), (half, Fraction(0)))
    t_phi2 = q5_mul(q5_sub(three, sqrt5), (half, Fraction(0)))
    ell_sq_phi = q5_add(
        q5_sub(q5_mul(three, q5_mul(t_phi, t_phi)),
               q5_mul(three, t_phi)), one)
    ell_sq_phi2 = q5_add(
        q5_sub(q5_mul(three, q5_mul(t_phi2, t_phi2)),
               q5_mul(three, t_phi2)), one)
    expected_ell_sq = (Fraction(7), Fraction(-3))
    assert ell_sq_phi == expected_ell_sq
    assert ell_sq_phi2 == expected_ell_sq

    n_phi = q5_sub(two, q5_mul(three, t_phi))
    n_phi2 = q5_sub(two, q5_mul(three, t_phi2))
    denominator = (Fraction(4), Fraction(0))
    cos_sq_phi = q5_div(q5_mul(n_phi, n_phi),
                        q5_mul(denominator, ell_sq_phi))
    cos_sq_phi2 = q5_div(q5_mul(n_phi2, n_phi2),
                         q5_mul(denominator, ell_sq_phi2))
    expected_cos_sq_phi = (Fraction(7, 16), Fraction(-3, 16))
    expected_cos_sq_phi2 = (Fraction(5, 8), Fraction(0))
    assert cos_sq_phi == expected_cos_sq_phi
    assert cos_sq_phi2 == expected_cos_sq_phi2

    # Shape ratios: t/(1-t)=Phi at t=1/Phi, and reciprocal at 1/Phi^2.
    ratio_phi = q5_div(t_phi, q5_sub(one, t_phi))
    ratio_phi2 = q5_div(q5_sub(one, t_phi2), t_phi2)
    expected_phi = (Fraction(1, 2), Fraction(1, 2))
    assert ratio_phi == expected_phi
    assert ratio_phi2 == expected_phi

    return {
        "ell_squared_at_both_golden_parameters": "7 - 3*sqrt(5)",
        "cos_tau_squared_at_t_1_over_phi": "(7 - 3*sqrt(5))/16",
        "cos_tau_squared_at_t_1_over_phi_squared": "5/8",
        "positive_cos_tau_at_t_1_over_phi_squared": "sqrt(10)/4",
        "shape_ratio_at_both_golden_parameters": "(1 + sqrt(5))/2",
        "fixed_panel_dihedral_cosine": "-1/3",
        "status": "EXACT_Q_SQRT5_IDENTITIES",
    }


def audit() -> dict:
    assert len(Q6) == 64
    assert len(set(Q6)) == 64
    assert len(AXES) == 3 and len(set(AXES)) == 3
    assert RADIAL not in AXES
    assert set(RESIDUAL).isdisjoint({RADIAL, *AXES})
    assert set(Q6) == set(RESIDUAL) | {RADIAL, *AXES}

    blocks = {name: sum(block_name(s) == name for s in Q6)
              for name in ("zero", "left_only", "right_only", "mixed")}
    residual_blocks = {name: sum(block_name(s) == name for s in RESIDUAL)
                       for name in ("zero", "left_only", "right_only", "mixed")}

    # Factor swap fixes the radial label and preserves the three diagonal axes.
    swap_preserves = (
        (RADIAL[1], RADIAL[0]) == RADIAL
        and {(v, u) for u, v in AXES} == set(AXES)
        and {(v, u) for u, v in RESIDUAL} == set(RESIDUAL)
    )

    # The diagonal copy of GL(3,2) preserves the 3-axis set iff it permutes
    # the three coordinate basis vectors. Its exact stabilizer has order 6.
    group = gl32()
    axis_stabilizer = tuple(
        g for g in group
        if {apply_matrix(g, e) for e in BITS} == set(BITS)
    )
    full_diagonal_gl_preserves = all(
        {act_diagonally(g, s) for s in AXES} == set(AXES) for g in group
    )

    # Coordinate complement (u,v) -> (u xor 7, v xor 7) does not preserve
    # the distinguished 3+1 set; record rather than hide this obstruction.
    complement = lambda s: (s[0] ^ 7, s[1] ^ 7)
    complement_preserves_exceptional = (
        complement(RADIAL) == RADIAL
        and {complement(s) for s in AXES} == set(AXES)
    )

    # Spherical frame: two meridian planes xz,yz and equator xy.
    # Their pairwise intersections give the x,y,z axes.
    geometry = {
        "meridian_planes": ["xz", "yz"],
        "equatorial_plane": "xy",
        "axis_intersections": {
            "z": "xz intersect yz",
            "x": "xz intersect xy",
            "y": "yz intersect xy",
        },
        "radial_constraint": "for each C60 vertex r_i: ||r_i-c||^2 = R^2",
        "radial_label_is_a_laplacian_null_eigenvector": False,
    }

    return {
        "status": "EXACT_COMBINATORIAL_PASS",
        "state_space": "F2^3 x F2^3",
        "counts": {
            "total": len(Q6),
            "radial_zero_label": 1,
            "three_diagonal_axis_labels": len(AXES),
            "residual": len(RESIDUAL),
            "sum_check": 1 + len(AXES) + len(RESIDUAL),
        },
        "distinguished_labels": {
            "radial_zero": [list(RADIAL)],
            "axes": [list(s) for s in AXES],
        },
        "block_counts_1_plus_7_plus_7_plus_49": blocks,
        "residual_block_counts": residual_blocks,
        "symmetry": {
            "GL3_2_order": len(group),
            "diagonal_GL3_2_stabilizer_of_axis_triple_order": len(axis_stabilizer),
            "axis_stabilizer_is_coordinate_S3": len(axis_stabilizer) == 6,
            "full_diagonal_GL3_2_preserves_axis_triple": full_diagonal_gl_preserves,
            "factor_swap_preserves_partition": swap_preserves,
            "bitwise_complement_preserves_exceptional_set": complement_preserves_exceptional,
        },
        "geometry": geometry,
        "golden_section_cosine": golden_section_cosine_audit(),
        "scope": {
            "is_label_partition": True,
            "is_C60_graph_embedding": False,
            "is_Laplacian_eigenspace_decomposition": False,
            "C60_radial_constraint_applies_to_all_60_vertices": True,
            "C60_to_60_residual_state_bijection": "set-level candidate; choose basepoint in the regular A5 torsor",
            "C60_adjacency_preserving_embedding_into_Q6_hamming_graph": False,
        },
    }


def main() -> None:
    report = audit()
    out = Path("research/T276I_C60_Q6_3AXES_RADIAL_AUDIT.json")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))
    print(f"wrote {out}")


if __name__ == "__main__":
    main()

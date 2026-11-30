"""Dodecahedral antipodal quotient: RP2 and its orientation local system.

This audit uses the actual T146 dual dodecahedral cell structure:
20 vertices, 30 edges, 12 pentagonal faces, with its geometric antipodal
involution and signed actions on oriented edges/faces.

The free antipodal quotient of the dodecahedral 2-sphere is RP2. We compute
the quotient cellular chain complex with trivial and sign rank-one rational
local systems. Integer boundary matrices satisfy d^2=0 exactly; modular
ranks over F_1000003 meeting chain-complex upper bounds certify the rational
ranks. No spectral coefficient is fitted.
"""
from __future__ import annotations

import json
import sys
from itertools import combinations
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audit_t146_dodecahedron_q6_dual_barycentre import (  # noqa: E402
    PSI_SG,
    barycentre_lift,
    dodecahedron_edge_chain_lift,
    dodecahedron_face_boundaries,
    dual_data,
)

PRIME = 1000003


def signed_permutation_data(matrix):
    """Return target index and orientation sign for every source basis cell."""
    matrix = np.asarray(matrix, dtype=int)
    if matrix.shape[0] != matrix.shape[1]:
        raise ValueError("signed permutation must be square")
    target, sign = [], []
    for col in range(matrix.shape[1]):
        nz = np.flatnonzero(matrix[:, col])
        if len(nz) != 1 or abs(int(matrix[nz[0], col])) != 1:
            raise AssertionError("action is not a signed permutation")
        target.append(int(nz[0]))
        sign.append(int(matrix[nz[0], col]))
    if len(set(target)) != len(target):
        raise AssertionError("action is not bijective")
    return target, sign


def quotient_projection(target, sign, character):
    """Map original oriented cells to antipodal quotient coinvariants."""
    if character not in (-1, 1):
        raise ValueError("character must be +1 or -1")
    n = len(target)
    representatives = sorted({min(i, target[i]) for i in range(n)})
    if len(set(representatives)) * 2 != n:
        raise AssertionError("antipodal action must be free on cells")
    index = {cell: i for i, cell in enumerate(representatives)}
    projection = np.zeros((len(representatives), n), dtype=int)
    for cell in range(n):
        opposite = target[cell]
        representative = min(cell, opposite)
        # If cell is the non-representative, S e_rep = s e_cell and
        # [S e_rep] = character [e_rep], hence [e_cell]=s*character[e_rep].
        coefficient = 1 if cell == representative else sign[representative] * character
        projection[index[representative], cell] = coefficient
    return representatives, projection


def quotient_boundary(boundary, source_action, target_action, character):
    source_target, source_sign = signed_permutation_data(source_action)
    target_target, target_sign = signed_permutation_data(target_action)
    source_reps, source_projection = quotient_projection(
        source_target, source_sign, character
    )
    target_reps, target_projection = quotient_projection(
        target_target, target_sign, character
    )
    # Each quotient source basis vector is represented by its canonical
    # original cell; apply the original boundary and project target cells.
    result = target_projection @ np.asarray(boundary, dtype=int)[:, source_reps]
    return target_reps, source_reps, result


def rank_mod(matrix, prime=PRIME):
    a = np.asarray(matrix, dtype=object)
    if a.size == 0:
        return 0
    a = np.asarray([[int(x) % prime for x in row] for row in a], dtype=int)
    rows, cols = a.shape
    pivot_row = 0
    for col in range(cols):
        pivot = next((r for r in range(pivot_row, rows) if a[r, col]), None)
        if pivot is None:
            continue
        a[[pivot_row, pivot]] = a[[pivot, pivot_row]]
        inv = pow(int(a[pivot_row, col]), prime - 2, prime)
        a[pivot_row] = (a[pivot_row] * inv) % prime
        for r in range(pivot_row + 1, rows):
            factor = int(a[r, col])
            if factor:
                a[r] = (a[r] - factor * a[pivot_row]) % prime
        pivot_row += 1
        if pivot_row == rows:
            break
    return pivot_row


def max_abs(matrix):
    return max((abs(int(x)) for x in np.asarray(matrix).flat), default=0)


def build_complex(character):
    x, faces, dual, edges, anti_face, anti_vertex = dual_data(PSI_SG)
    B = barycentre_lift(faces)
    D1, C, _, _, _, _, S1 = dodecahedron_edge_chain_lift(
        faces, edges, B, anti_face
    )
    D2, S2, _ = dodecahedron_face_boundaries(
        faces, edges, anti_face, anti_vertex, S1
    )
    S0 = np.zeros((20, 20), dtype=int)
    for i, j in enumerate(anti_face):
        S0[int(j), i] = 1

    d1 = np.asarray(D1, dtype=int)
    d2 = np.asarray(D2, dtype=int)
    # Check that the signed antipodal action is a chain map before quotienting.
    if max_abs(S0 @ d1 - d1 @ S1) or max_abs(S1 @ d2 - d2 @ S2):
        raise AssertionError("antipodal action does not commute with boundary")

    reps0, reps1, qd1 = quotient_boundary(d1, S1, S0, character)
    reps1b, reps2, qd2 = quotient_boundary(d2, S2, S1, character)
    if reps1 != reps1b:
        raise AssertionError("inconsistent edge orbit representatives")
    d_squared = qd1 @ qd2
    if max_abs(d_squared):
        raise AssertionError(f"quotient d^2 != 0: {max_abs(d_squared)}")

    dims = [len(reps0), len(reps1), len(reps2)]
    ranks = [rank_mod(qd1), rank_mod(qd2)]
    upper1 = min(dims[1], dims[0] - (1 if character == 1 else 0))
    upper2 = min(dims[2], dims[1] - ranks[0])
    upper = [upper1, upper2]
    if ranks != upper:
        raise AssertionError(f"modular ranks {ranks} != chain upper bounds {upper}")
    betti = [
        dims[0] - ranks[0],
        dims[1] - ranks[0] - ranks[1],
        dims[2] - ranks[1],
    ]
    return {
        "deck_character": character,
        "quotient": "dodecahedral 2-sphere / antipode = RP^2",
        "chain_dimensions_degrees_0_to_2": dims,
        "boundary_ranks_degrees_1_to_2_mod_prime": ranks,
        "chain_upper_bounds_degrees_1_to_2": upper,
        "betti_degrees_0_to_2": betti,
        "d_squared_max_abs_residual": max_abs(d_squared),
        "ranks_certified_over_Q": ranks == upper,
        "integer_boundary_matrices": {
            "d1": qd1.tolist(),
            "d2": qd2.tolist(),
        },
    }


def run_audit():
    trivial = build_complex(+1)
    sign = build_complex(-1)
    if trivial["chain_dimensions_degrees_0_to_2"] != [10, 15, 6]:
        raise AssertionError("unexpected RP2 quotient cell counts")
    if trivial["boundary_ranks_degrees_1_to_2_mod_prime"] != [9, 6]:
        raise AssertionError("unexpected untwisted RP2 boundary ranks")
    if trivial["betti_degrees_0_to_2"] != [1, 0, 0]:
        raise AssertionError("untwisted RP2 rational homology mismatch")
    if sign["boundary_ranks_degrees_1_to_2_mod_prime"] != [10, 5]:
        raise AssertionError("unexpected sign-local-system boundary ranks")
    if sign["betti_degrees_0_to_2"] != [0, 0, 1]:
        raise AssertionError("orientation local-system homology mismatch")
    return {
        "status": "pass",
        "source": "T146 polar-dual dodecahedral cell complex",
        "source_cell_counts": [20, 30, 12],
        "quotient": "RP^2",
        "local_systems": {
            "trivial": trivial,
            "orientation_sign": sign,
        },
        "relative_cylinder": {
            "pair": "(RP^2 x I, RP^2 x {0,1})",
            "homology_shift": "H_k(pair;L)=H_{k-1}(RP^2;L)",
            "trivial_relative_betti_degrees_1_to_3": [1, 0, 0],
            "orientation_sign_relative_betti_degrees_1_to_3": [0, 0, 1],
        },
        "geometric_interpretation": (
            "The antipodal quotient of the dodecahedral surface is RP2. "
            "The sign local system is its orientation local system and retains "
            "one top-degree H2 class; on the relative two-sheet cylinder this "
            "becomes a degree-3 class, not a degree-1 bridge charge."
        ),
        "distinction": (
            "This is the dodecahedral antipodal deck action. It is not the "
            "internal PSU/Anti-Twin sheet exchange, nor the Q6 RP5 quotient."
        ),
        "scope": (
            "Exact integer quotient chain matrices and modular rational-rank "
            "certificates. No local matter action, Q-ball, axial U(1), "
            "continuum limit, or 1/120 derivation is inferred."
        ),
    }


if __name__ == "__main__":
    report = run_audit()
    # Omit the full matrices from the human-readable console report.
    console = dict(report)
    for key in ("local_systems",):
        console[key] = {
            label: {k: v for k, v in data.items() if k != "integer_boundary_matrices"}
            for label, data in report[key].items()
        }
    print(json.dumps(console, indent=2))

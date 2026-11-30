"""Exact rational 2- and 3-chain extension of the T146 dodecahedron->Q6 lift.

The T146 barycentre/averaged-path maps C0,C1 and dodecahedral boundary D2
are reused.  Unlike the historical Moore-Penrose face fill, this audit
solves B2 C2 = C1 D2 over Q, averages the solution with the antipodal
involution to enforce exact equivariance, and then fills the image of the
dodecahedral fundamental 2-cycle by Q6 cubical 3-cells.

The construction is deterministic (free variables set to zero before
antipodal averaging), rational, and not claimed to be a canonical geometric
embedding or a quasi-isomorphism.
"""
from __future__ import annotations

from fractions import Fraction
from itertools import combinations
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from scripts.audit_t146_dodecahedron_q6_dual_barycentre import (
    PSI_SG, dual_data, barycentre_lift, dodecahedron_edge_chain_lift,
    dodecahedron_face_boundaries, q6_edge_complex, q6_square_complex,
)


def F(value):
    return Fraction(float(value)).limit_denominator(10000)


def rref_solve(A, B):
    """Solve A X=B over Q by RREF; free variables are fixed to zero."""
    m, n = len(A), len(A[0])
    p = len(B[0])
    M = [[F(A[i][j]) for j in range(n)] +
         [F(B[i][k]) for k in range(p)] for i in range(m)]
    pivots = []
    row = 0
    for col in range(n):
        pivot = next((r for r in range(row, m) if M[r][col]), None)
        if pivot is None:
            continue
        M[row], M[pivot] = M[pivot], M[row]
        scale = M[row][col]
        M[row] = [x / scale for x in M[row]]
        for r in range(m):
            if r == row or not M[r][col]:
                continue
            factor = M[r][col]
            M[r] = [M[r][j] - factor * M[row][j]
                    for j in range(n + p)]
        pivots.append(col)
        row += 1
        if row == m:
            break
    for r in range(row, m):
        if not any(M[r][j] for j in range(n)) and any(M[r][n+k] for k in range(p)):
            raise ValueError("inconsistent rational chain equation")
    X = [[Fraction(0) for _ in range(p)] for _ in range(n)]
    for r, col in enumerate(pivots):
        for k in range(p):
            X[col][k] = M[r][n+k]
    return X, len(pivots)


def matmul(A, B):
    rows, inner, cols = len(A), len(B), len(B[0])
    out = [[Fraction(0) for _ in range(cols)] for _ in range(rows)]
    for i in range(rows):
        for k in range(inner):
            if A[i][k]:
                for j in range(cols):
                    out[i][j] += A[i][k] * B[k][j]
    return out


def transpose(A):
    return [list(row) for row in zip(*A)]


def max_abs(A):
    return max((abs(x) for row in A for x in row), default=Fraction(0))


def q6_cube_3_boundary(squares, square_boundary):
    """Cubical d3: C3(Q6)->C2(Q6), with ordered coordinate orientations."""
    square_index = {}
    for idx, (base, i, j) in enumerate(squares):
        square_index[(base, i, j)] = idx
    columns = []
    for axes in combinations(range(6), 3):
        fixed = [b for b in range(6) if b not in axes]
        for mask in range(8):
            base = sum(((mask >> k) & 1) << b for k, b in enumerate(fixed))
            col = [Fraction(0) for _ in squares]
            for r, axis in enumerate(axes):
                rem = tuple(a for a in axes if a != axis)
                low_base = base
                high_base = base | (1 << axis)
                low = square_index[(low_base, rem[0], rem[1])]
                high = square_index[(high_base, rem[0], rem[1])]
                sign = Fraction((-1) ** r)
                col[high] += sign
                col[low] -= sign
            columns.append(col)
    return transpose(columns)


def run_audit():
    x, faces, dual, edges, anti_face, anti_vertex = dual_data(PSI_SG)
    B0 = barycentre_lift(faces)
    D1, C1f, _, _, _, _, S1 = dodecahedron_edge_chain_lift(
        faces, edges, B0, anti_face
    )
    D2f, S2f, cycles = dodecahedron_face_boundaries(
        faces, edges, anti_face, anti_vertex, S1
    )
    qedges, qindex, qd1 = q6_edge_complex()
    squares, qd2f, Sq1f, Sq2f = q6_square_complex(qedges, qindex)

    # Convert the already-defined T146 rational path chains and incidence maps.
    C1 = [[F(C1f[i, j]) for j in range(C1f.shape[1])]
          for i in range(C1f.shape[0])]
    D2 = [[F(D2f[i, j]) for j in range(D2f.shape[1])]
          for i in range(D2f.shape[0])]
    B2 = [[F(qd2f[i, j]) for j in range(qd2f.shape[1])]
          for i in range(qd2f.shape[0])]
    S2 = [[F(Sq2f[i, j]) for j in range(Sq2f.shape[1])]
          for i in range(Sq2f.shape[0])]
    Sd2 = [[F(S2f[i, j]) for j in range(S2f.shape[1])]
           for i in range(S2f.shape[0])]

    rhs = matmul(C1, D2)
    C2raw, rank_d2 = rref_solve(B2, rhs)

    # Exact chain-level antipodal average: C2 = (C2raw + Sq2 C2raw Sd2^{-1})/2.
    # Sd2 is a signed permutation, so its inverse is its transpose.
    transported = matmul(matmul(S2, C2raw), transpose(Sd2))
    C2 = [[(C2raw[i][j] + transported[i][j]) / 2
           for j in range(len(D2[0]))] for i in range(len(C2raw))]

    face_residual = matmul(B2, C2)
    face_error = [[face_residual[i][j] - rhs[i][j]
                   for j in range(len(rhs[0]))] for i in range(len(rhs))]
    equiv_left = matmul(S2, C2)
    equiv_right = matmul(C2, Sd2)
    equiv_error = [[equiv_left[i][j] - equiv_right[i][j]
                    for j in range(len(D2[0]))]
                   for i in range(len(equiv_left))]

    # Fundamental dodecahedral 2-cycle: set z_0=1 and solve D2[:,1:] z'=-D2[:,0].
    z_tail, rank_fund = rref_solve(
        [[D2[i][j] for j in range(1, len(D2[0]))] for i in range(len(D2))],
        [[-D2[i][0]] for i in range(len(D2))],
    )
    z = [Fraction(1)] + [z_tail[j][0] for j in range(len(z_tail))]
    dodeca_cycle_error = matmul(D2, [[v] for v in z])
    anti_z = matmul(Sd2, [[v] for v in z])
    orientation_error = [[anti_z[i][0] + z[i]] for i in range(len(z))]

    image_cycle = matmul(C2, [[v] for v in z])
    q_cycle_error = matmul(B2, image_cycle)

    B3 = q6_cube_3_boundary(squares, qd2f)
    filler, rank_d3 = rref_solve(B3, image_cycle)
    fill_error = [[v[0] - image_cycle[i][0]
                   for i, v in enumerate(matmul(B3, filler))]]

    # Verify the Q6 cubical chain identity d2*d3=0 exactly.
    d2d3 = matmul(B2, B3)
    chain_identity_error = max_abs(d2d3)

    # Summaries: all arithmetic after reconstruction is in Q.
    denominators = [v.denominator for row in C2 for v in row]
    filler_denominators = [v.denominator for row in filler for v in row]
    image_support = sum(bool(row[0]) for row in image_cycle)
    filler_support = sum(bool(row[0]) for row in filler)

    checks = {
        "dodecahedron_to_q6_2_boundary_exact": max_abs(face_error) == 0,
        "antipodal_equivariance_exact": max_abs(equiv_error) == 0,
        "dodecahedral_fundamental_cycle_closed": max_abs(dodeca_cycle_error) == 0,
        "antipode_reverses_dodecahedron_orientation": max_abs(orientation_error) == 0,
        "q6_image_is_2_cycle": max_abs(q_cycle_error) == 0,
        "q6_d2_d3_zero_exact": chain_identity_error == 0,
        "q6_image_bounds_in_3_chains": max_abs(fill_error) == 0,
    }
    if not all(checks.values()):
        raise AssertionError({
            "checks": checks,
            "face_error": str(max_abs(face_error)),
            "equiv_error": str(max_abs(equiv_error)),
            "orientation_error": str(max_abs(orientation_error)),
            "qcycle_error": str(max_abs(q_cycle_error)),
            "fill_error": str(max_abs(fill_error)),
        })

    return {
        "status": "pass",
        "source": "T146 polar-dual dodecahedral cell complex",
        "target": "full cubical Q6 complex through dimensions 0..3",
        "chain_dimensions": {
            "dodecahedron": [20, 30, 12],
            "Q6": [64, 192, 240, 160],
        },
        "ranks": {
            "rank_d2_Q6": rank_d2,
            "rank_d3_Q6": rank_d3,
            "rank_fundamental_cycle_system": rank_fund,
        },
        "dodecahedron_fundamental_cycle": [str(v) for v in z],
        "image_cycle_support": image_support,
        "image_cycle_nonzero": bool(image_support),
        "q6_three_chain_filler_support": filler_support,
        "max_denominator_C2": max(denominators, default=1),
        "max_denominator_filler": max(filler_denominators, default=1),
        "exact_residuals": {
            "C2_boundary": str(max_abs(face_error)),
            "C2_antipodal_equivariance": str(max_abs(equiv_error)),
            "dodecahedron_cycle_closure": str(max_abs(dodeca_cycle_error)),
            "antipodal_orientation": str(max_abs(orientation_error)),
            "Q6_image_cycle": str(max_abs(q_cycle_error)),
            "Q6_d2_d3": str(chain_identity_error),
            "Q6_three_chain_fill": str(max_abs(fill_error)),
        },
        "checks": checks,
        "interpretation": (
            "The deterministic rational antipodally equivariant T146 chain "
            "extension sends the dodecahedral fundamental 2-cycle to zero "
            "already in the Q6 2-chain group. Hence this particular chain map "
            "does not detect or transport the RP2 orientation class into a "
            "nonzero Q6 2-cycle; no nontrivial 3-cell filling is needed. "
            "This is a negative result about the chosen extension, not a "
            "no-go theorem for every possible chain map or a physical charge."
        ),
        "scope": (
            "Deterministic rational solution with free variables zero followed "
            "by antipodal averaging. It is not a canonical embedding, chain "
            "equivalence, or derivation of 1/120."
        ),
    }


if __name__ == "__main__":
    print(json.dumps(run_audit(), indent=2))

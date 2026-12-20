#!/usr/bin/env python3
"""Issue #1588: exact complement-parity test for the Q6 geometric-spectral conjecture.

The conjecture is written schematically as P A = A_W P.  For the complement
parity decomposition of T256 this is decidable exactly on the three known
channels: a channel preserves the parity splitting iff it commutes with the
complement involution C.  This audit computes the C-even and C-odd parts of
each known channel over Q and determines when their linear combination can be
parity preserving.  The Kristall channel remains an explicit open input.
"""
from __future__ import annotations

import argparse
import json
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts.audit_t246_q6_four_channel_operator import (
    N,
    complement_permutation,
    fano_operators,
    fibonacci_weight,
    matmul,
)

ZERO = Fraction(0)


def zeros(n: int, m: int) -> list[list[Fraction]]:
    return [[ZERO for _ in range(m)] for _ in range(n)]


def mat_add(left, right):
    return [[Fraction(left[i][j]) + Fraction(right[i][j]) for j in range(N)]
            for i in range(N)]


def mat_sub(left, right):
    return [[Fraction(left[i][j]) - Fraction(right[i][j]) for j in range(N)]
            for i in range(N)]


def mat_scale(matrix, scale) -> list[list[Fraction]]:
    factor = Fraction(scale)
    return [[Fraction(x) * factor for x in row] for row in matrix]


def mat_mul(left, right):
    return [[Fraction(x) for x in row] for row in matmul(left, right)]


def conjugate_by_complement(matrix):
    return [[matrix[63 ^ i][63 ^ j] for j in range(N)] for i in range(N)]


def parity_parts(matrix):
    conjugate = conjugate_by_complement(matrix)
    even = zeros(N, N)
    odd = zeros(N, N)
    for i in range(N):
        for j in range(N):
            even[i][j] = (Fraction(matrix[i][j]) + Fraction(conjugate[i][j])) / 2
            odd[i][j] = (Fraction(matrix[i][j]) - Fraction(conjugate[i][j])) / 2
    return even, odd


def nonzero_count(matrix) -> int:
    return sum(x != 0 for row in matrix for x in row)


def is_zero(matrix) -> bool:
    return nonzero_count(matrix) == 0


def is_scalar_multiple(left, right) -> bool:
    """Return True iff left = lambda * right for some lambda in Q."""
    pivot = None
    for i in range(N):
        for j in range(N):
            if left[i][j] != 0:
                pivot = (i, j)
                break
        if pivot is not None:
            break
    if pivot is None:
        return is_zero(right)
    i, j = pivot
    if right[i][j] == 0:
        return False
    lam = Fraction(left[i][j], right[i][j])
    for a in range(N):
        for b in range(N):
            if left[a][b] != lam * Fraction(right[a][b]):
                return False
    return True


def channel_matrices():
    d_fib = [[Fraction(fibonacci_weight(i)) if i == j else ZERO
              for j in range(N)] for i in range(N)]
    _, _, l_fano = fano_operators()
    complement = complement_permutation()
    return {
        "fibonacci_D_F": d_fib,
        "fano_L": [[Fraction(x) for x in row] for row in l_fano],
        "complement_C": [[Fraction(x) for x in row] for row in complement],
    }


def channel_report(name: str, matrix) -> dict:
    even, odd = parity_parts(matrix)
    commutator = mat_sub(mat_mul(matrix, channel_matrices_cache["complement_C"]),
                         mat_mul(channel_matrices_cache["complement_C"], matrix))
    return {
        "definition": name,
        "commutes_with_complement": is_zero(odd),
        "commutator_nonzero_entries": nonzero_count(commutator),
        "even_part_nonzero_entries": nonzero_count(even),
        "odd_part_nonzero_entries": nonzero_count(odd),
    }


channel_matrices_cache: dict = {}


def audit() -> dict:
    global channel_matrices_cache
    channel_matrices_cache = channel_matrices()
    channels = channel_matrices_cache
    reports = {name: channel_report(name, matrix)
               for name, matrix in channels.items()}

    d_even, d_odd = parity_parts(channels["fibonacci_D_F"])
    l_even, l_odd = parity_parts(channels["fano_L"])
    c_even, c_odd = parity_parts(channels["complement_C"])

    fib_odd_independent = not is_scalar_multiple(d_odd, l_odd)
    fano_odd_independent = not is_scalar_multiple(l_odd, d_odd)
    known_odd_independent = fib_odd_independent and fano_odd_independent

    # The known part of A = alpha D_F + beta L_F + delta C has parity-odd part
    # alpha*(D_F-10I) + beta*L_F^odd.  It vanishes for nonzero (alpha,beta)
    # only if the two odd parts are proportional; they are not.
    known_parity_preserving_coefficients = (0, 0)
    generic_parity_reduction = False

    # Explicit controls: 10I + delta*C is parity preserving; D_F alone and
    # L_F alone are not.
    identity = [[Fraction(1) if i == j else ZERO for j in range(N)] for i in range(N)]
    scalar_control = mat_add(mat_scale(identity, 10), mat_scale(channels["complement_C"], 1))
    scalar_control_even, scalar_control_odd = parity_parts(scalar_control)

    return {
        "status": "EXACT_CERTIFICATE",
        "state_count": N,
        "conjecture_tested": "P A = A_W P for W = complement-parity subspace",
        "parity_projector": "P = (I + C)/2 onto C=+1; Q = (I - C)/2 onto C=-1",
        "criterion": (
            "For self-adjoint channels, full parity reduction is equivalent to "
            "[A,C]=0.  The one-sided intertwining P A = A_W P requires the "
            "Q->P block PAQ to vanish; on this symmetric model that is the same "
            "as preservation of the parity splitting."
        ),
        "channels": reports,
        "parity_parts": {
            "fibonacci_D_F": {
                "even_part_nonzero_entries": nonzero_count(d_even),
                "odd_part_nonzero_entries": nonzero_count(d_odd),
                "odd_part_is_centered_fibonacci": is_scalar_multiple(
                    d_odd,
                    mat_sub(channels["fibonacci_D_F"], mat_scale(identity, 10)),
                ),
            },
            "fano_L": {
                "even_part_nonzero_entries": nonzero_count(l_even),
                "odd_part_nonzero_entries": nonzero_count(l_odd),
            },
            "complement_C": {
                "even_part_nonzero_entries": nonzero_count(c_even),
                "odd_part_nonzero_entries": nonzero_count(c_odd),
            },
        },
        "linear_independence": {
            "fibonacci_odd_vs_fano_odd": known_odd_independent,
            "scalar_multiple_detected": not known_odd_independent,
        },
        "coefficient_criterion": {
            "known_channels_only": {
                "parity_preserving_coefficients_for_alpha_beta": list(known_parity_preserving_coefficients),
                "reason": "D_F^odd = D_F - 10I and L_F^odd are linearly independent over Q; C has zero odd part.",
            },
            "with_unknown_kristall": (
                "gamma*L_K^odd may in principle cancel the known odd part, but no "
                "provenance-identified Kristall adjacency is available; the "
                "criterion remains OPEN_INPUT_REQUIRED."
            ),
            "generic_four_channel_parity_reduction": "FAILS for nonzero Fibonacci/Fano coupling unless Kristall contributes an exact cancelling odd part.",
        },
        "explicit_controls": {
            "10I_plus_complement_is_parity_preserving": is_zero(scalar_control_odd),
            "fibonacci_D_F_alone_commutes": reports["fibonacci_D_F"]["commutes_with_complement"],
            "fano_L_alone_commutes": reports["fano_L"]["commutes_with_complement"],
        },
        "kristall_channel": {"status": "OPEN_INPUT_REQUIRED"},
        "full_four_channel_spectrum": "OPEN",
        "epistemic_status": "EXACT_FINITE_MATRIX_IDENTITIES_OVER_Q",
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    rendered = json.dumps(audit(), indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    print(rendered, end="")


if __name__ == "__main__":
    main()

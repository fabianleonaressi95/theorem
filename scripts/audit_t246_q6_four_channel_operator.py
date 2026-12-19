#!/usr/bin/env python3
"""T246: four-channel operator audit on the 64 states of Q6.

The four channels are kept distinct:
  (1) Fibonacci: weighted six-bit potential and T245 admissible-word mask;
  (2) Fano: canonical line-fibre incidence on the 49 mixed states;
  (3) Kristall: externally supplied, provenance-identified 64x64 graph;
  (4) complement: the bitwise antipodal involution.

The recovered Krist-All package currently does not supply a reproducible
64-state adjacency matrix. This audit does not invent one. The ordinary Q6
cube graph is provided only as a labelled control, never as a Kristall
substitute.
"""
from __future__ import annotations

import argparse
import json
from fractions import Fraction
from itertools import product
from pathlib import Path
from typing import Sequence

N = 64
FIBONACCI_WEIGHTS = (1, 1, 2, 3, 5, 8)
COMPLEMENT_MASK = 63


def state_word(state: int) -> str:
    return format(state, "06b")


def fibonacci_weight(state: int) -> int:
    return sum(w * int(bit) for w, bit in zip(
        FIBONACCI_WEIGHTS, state_word(state)
    ))


def admissible_fibonacci_words() -> tuple[str, ...]:
    return tuple(
        format(s, "06b") for s in range(N)
        if "00" not in format(s, "06b")
    )


def reverse_word(word: str) -> str:
    return word[::-1]


def fano_lines() -> tuple[tuple[int, int, int], ...]:
    lines = {
        tuple(sorted((u, v, u ^ v)))
        for u in range(1, 8)
        for v in range(u + 1, 8)
    }
    return tuple(sorted(lines))


def state_index(u: int, v: int) -> int:
    if not (0 <= u < 8 and 0 <= v < 8):
        raise ValueError("u and v must be three-bit integers")
    return 8 * u + v


def fano_incidence_matrix() -> list[list[int]]:
    """7x64 incidence: each off-diagonal mixed state maps to its unique line."""
    lines = fano_lines()
    line_index = {line: i for i, line in enumerate(lines)}
    incidence = [[0] * N for _ in range(7)]
    for u in range(1, 8):
        for v in range(1, 8):
            if u != v:
                line = tuple(sorted((u, v, u ^ v)))
                incidence[line_index[line]][state_index(u, v)] = 1
    return incidence


def transpose(matrix: Sequence[Sequence[int]]) -> list[list[int]]:
    return [list(row) for row in zip(*matrix)]


def matmul(left, right) -> list[list[int]]:
    if not left or not right or len(left[0]) != len(right):
        raise ValueError("incompatible matrix dimensions")
    rt = transpose(right)
    return [[sum(a * b for a, b in zip(row, col)) for col in rt]
            for row in left]


def diagonal(values: Sequence[int]) -> list[list[int]]:
    return [[values[i] if i == j else 0 for j in range(len(values))]
            for i in range(len(values))]


def fano_operators():
    incidence = fano_incidence_matrix()
    gram = matmul(transpose(incidence), incidence)
    adjacency = [
        [gram[i][j] if i != j else 0 for j in range(N)]
        for i in range(N)
    ]
    degrees = [sum(row) for row in adjacency]
    laplacian = [
        [(degrees[i] if i == j else 0) - adjacency[i][j]
         for j in range(N)]
        for i in range(N)
    ]
    return incidence, adjacency, laplacian


def complement_permutation() -> list[list[int]]:
    matrix = [[0] * N for _ in range(N)]
    for state in range(N):
        matrix[state][COMPLEMENT_MASK ^ state] = 1
    return matrix


def conjugate_by_complement(matrix):
    return [
        [matrix[COMPLEMENT_MASK ^ i][COMPLEMENT_MASK ^ j]
         for j in range(N)]
        for i in range(N)
    ]


def nonzero_difference_count(left, right) -> int:
    return sum(left[i][j] != right[i][j]
               for i in range(N) for j in range(N))


def q6_cube_control_adjacency() -> list[list[int]]:
    """Ordinary 6-cube graph, for control only; it is NOT Kristall."""
    adjacency = [[0] * N for _ in range(N)]
    for state in range(N):
        for bit in range(6):
            adjacency[state][state ^ (1 << bit)] = 1
    return adjacency


def validate_kristall_adjacency(adjacency: Sequence[Sequence[int]]) -> None:
    """Validate an explicitly supplied simple undirected 64-vertex graph."""
    if len(adjacency) != N or any(len(row) != N for row in adjacency):
        raise ValueError("Kristall adjacency must be exactly 64x64")
    for i in range(N):
        if adjacency[i][i] != 0:
            raise ValueError("Kristall adjacency must have zero diagonal")
        for j in range(N):
            value = adjacency[i][j]
            if value not in (0, 1):
                raise ValueError("Kristall adjacency must be unweighted 0/1")
            if value != adjacency[j][i]:
                raise ValueError("Kristall adjacency must be symmetric")


def graph_laplacian(adjacency: Sequence[Sequence[int]]) -> list[list[int]]:
    validate_kristall_adjacency(adjacency)
    degrees = [sum(row) for row in adjacency]
    return [
        [(degrees[i] if i == j else 0) - adjacency[i][j]
         for j in range(N)]
        for i in range(N)
    ]


def assemble_operator(adjacency_kristall, alpha=1, beta=1,
                      gamma=1, delta=1):
    """P=alpha D_F + beta L_Fano + gamma L_K + delta C, over Q."""
    validate_kristall_adjacency(adjacency_kristall)
    coefficients = tuple(
        x if isinstance(x, Fraction) else Fraction(x)
        for x in (alpha, beta, gamma, delta)
    )
    d_fib = diagonal([fibonacci_weight(s) for s in range(N)])
    _, _, l_fano = fano_operators()
    degrees = [sum(row) for row in adjacency_kristall]
    l_kristall = [
        [(degrees[i] if i == j else 0) - adjacency_kristall[i][j]
         for j in range(N)]
        for i in range(N)
    ]
    complement = complement_permutation()
    terms = (d_fib, l_fano, l_kristall, complement)
    return [
        [sum(coefficients[k] * terms[k][i][j] for k in range(4))
         for j in range(N)]
        for i in range(N)
    ]


def audit() -> dict:
    words = admissible_fibonacci_words()
    fixed_reversal = [w for w in words if reverse_word(w) == w]
    if len(words) != 21 or len(fixed_reversal) != 3:
        raise AssertionError("T245 Fibonacci composition code regression")

    weights = [fibonacci_weight(s) for s in range(N)]
    if (min(weights), max(weights), sum(weights)) != (0, 20, 640):
        raise AssertionError("Fibonacci potential regression")
    for state in range(N):
        if fibonacci_weight(COMPLEMENT_MASK ^ state) != 20 - weights[state]:
            raise AssertionError("Fibonacci complement duality failed")

    incidence, adjacency, laplacian = fano_operators()
    line_sizes = [sum(row) for row in incidence]
    active_states = sum(
        any(incidence[line][s] for line in range(7)) for s in range(N)
    )
    degrees = [sum(row) for row in adjacency]
    if line_sizes != [6] * 7 or active_states != 42:
        raise AssertionError("Fano line-fibre incidence regression")
    if sorted(degrees) != [0] * 22 + [5] * 42:
        raise AssertionError("Fano graph is not 7 disjoint K6 blocks")
    if sum(map(sum, adjacency)) // 2 != 105:
        raise AssertionError("Fano line-fibre edge count must be 7*15")

    complement = complement_permutation()
    for i in range(N):
        target = COMPLEMENT_MASK ^ i
        if sum(complement[i][k] * complement[k][target]
               for k in range(N)) != 1:
            raise AssertionError("Complement operator is not an involution")

    fano_mismatch = nonzero_difference_count(
        conjugate_by_complement(laplacian), laplacian
    )
    cube = q6_cube_control_adjacency()
    cube_edges = sum(map(sum, cube)) // 2
    if cube_edges != 192:
        raise AssertionError("Q6 cube control must have 192 edges")
    cube_laplacian = graph_laplacian(cube)
    if nonzero_difference_count(
        conjugate_by_complement(cube_laplacian), cube_laplacian
    ) != 0:
        raise AssertionError("Q6 cube control should commute with complement")

    return {
        "status": "PASS_KNOWN_CHANNELS",
        "state_space": "F_2^6",
        "state_count": N,
        "state_encoding": "state=8*u+v; u,v in {0,...,7}",
        "fibonacci": {
            "weights": list(FIBONACCI_WEIGHTS),
            "potential_min": min(weights),
            "potential_max": max(weights),
            "potential_trace": sum(weights),
            "potential_rank": 63,
            "T245_admissible_hexagrams": len(words),
            "T245_reversal_fixed_words": fixed_reversal,
            "T245_reversal_orbits": (len(words) + len(fixed_reversal)) // 2,
            "complement_identity": "W_F(63-s)=20-W_F(s)",
        },
        "fano": {
            "mixed_sector_size": 49,
            "diagonal_pairs_without_line": 7,
            "off_diagonal_pairs_with_unique_line": 42,
            "line_count": 7,
            "ordered_pairs_per_line": line_sizes,
            "incidence_matrix_shape": [7, 64],
            "incidence_matrix_rank_over_Q": 7,
            "same_line_graph": "7 disjoint copies of K6 plus 22 isolated states",
            "same_line_graph_edges": 105,
            "laplacian_spectrum": {"0": 29, "6": 35},
            "complement_conjugation_mismatch_entries": fano_mismatch,
        },
        "complement": {
            "operator": "C|s> = |63-s>",
            "involution": True,
            "eigenvalue_multiplicities": {"+1": 32, "-1": 32},
        },
        "kristall": {
            "status": "OPEN_INPUT_REQUIRED",
            "required_input": "provenance-identified unweighted 64x64 adjacency matrix",
            "repository_recovery_status": (
                "Recovered Krist-All package lacks the 64-state generator, "
                "equivalence relation, and K matrix."
            ),
            "q6_cube_control_edges": cube_edges,
            "q6_cube_control_is_kristall": False,
        },
        "full_operator": {
            "status": "NOT_ASSEMBLED",
            "formula": "P=alpha*D_F + beta*L_Fano + gamma*L_Kristall + delta*C",
            "reason": "L_Kristall is intentionally not fabricated.",
        },
        "epistemic_scope": {
            "fibonacci_fano_complement": "EXACT_FINITE_COMBINATORICS",
            "kristall_operator": "OPEN",
            "full_coupled_spectrum": "OPEN",
        },
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = audit()
    rendered = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
    print(rendered, end="")


if __name__ == "__main__":
    main()

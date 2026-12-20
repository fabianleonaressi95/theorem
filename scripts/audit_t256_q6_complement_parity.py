#!/usr/bin/env python3
"""T256: exact complement-parity decomposition of the known Q6 channels."""
from __future__ import annotations
import json
import sys
from fractions import Fraction
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts.audit_t246_q6_four_channel_operator import (
    N, complement_permutation, fano_operators, fibonacci_weight
)

def zero_matrix(n, m):
    return [[0 for _ in range(m)] for _ in range(n)]

def transpose(matrix):
    return [list(row) for row in zip(*matrix)]

def conjugate_by_complement(matrix):
    return [[matrix[63 ^ i][63 ^ j] for j in range(N)] for i in range(N)]

def complement_pairs():
    return tuple((s, 63 ^ s) for s in range(N) if s < (63 ^ s))

def parity_blocks(matrix):
    """Exact 32x32 blocks in the orthogonal +/- complement basis."""
    pairs = complement_pairs()
    pp, pm, mp, mm = (zero_matrix(32, 32) for _ in range(4))
    for i, (s, cs) in enumerate(pairs):
        for j, (t, ct) in enumerate(pairs):
            pp[i][j] = Fraction(matrix[s][t] + matrix[s][ct] + matrix[cs][t] + matrix[cs][ct], 2)
            pm[i][j] = Fraction(matrix[s][t] - matrix[s][ct] + matrix[cs][t] - matrix[cs][ct], 2)
            mp[i][j] = Fraction(matrix[s][t] + matrix[s][ct] - matrix[cs][t] - matrix[cs][ct], 2)
            mm[i][j] = Fraction(matrix[s][t] - matrix[s][ct] - matrix[cs][t] + matrix[cs][ct], 2)
    return pp, pm, mp, mm

def nonzero_count(matrix):
    return sum(value != 0 for row in matrix for value in row)

def matrix_difference_count(left, right):
    return sum(left[i][j] != right[i][j] for i in range(N) for j in range(N))

def audit():
    if len(complement_pairs()) != 32:
        raise AssertionError("complement must have 32 two-element orbits")
    centered_f = [[(fibonacci_weight(i) - 10) if i == j else 0 for j in range(N)] for i in range(N)]
    fano_laplacian = fano_operators()[2]
    complement = complement_permutation()
    conjugated_f = conjugate_by_complement(centered_f)
    conjugated_l = conjugate_by_complement(fano_laplacian)
    if conjugated_f != [[-x for x in row] for row in centered_f]:
        raise AssertionError("centered Fibonacci potential must be complement-odd")
    if conjugate_by_complement(complement) != complement:
        raise AssertionError("complement permutation must commute with itself")
    f_blocks = parity_blocks(centered_f)
    l_blocks = parity_blocks(fano_laplacian)
    c_blocks = parity_blocks(complement)
    f_counts = [nonzero_count(block) for block in f_blocks]
    l_counts = [nonzero_count(block) for block in l_blocks]
    c_counts = [nonzero_count(block) for block in c_blocks]
    if f_counts != [0, 30, 30, 0]:
        raise AssertionError(f"unexpected centered Fibonacci blocks: {f_counts}")
    if c_counts != [32, 0, 0, 32]:
        raise AssertionError(f"unexpected complement blocks: {c_counts}")
    if l_counts != [195, 156, 156, 171]:
        raise AssertionError(f"unexpected Fano parity blocks: {l_counts}")
    if l_blocks[1] != transpose(l_blocks[2]):
        raise AssertionError("Fano off-diagonal parity blocks must be transposes")
    return {
        "status": "PASS_EXACT_COMPLEMENT_PARITY_AUDIT",
        "state_count": N,
        "complement_eigenspaces": {"plus_dimension": 32, "minus_dimension": 32},
        "basis": "e_s +/- e_(63-s), s < 63-s; Gram normalization 1/2",
        "fibonacci_centered_channel": {
            "definition": "D_F - 10 I",
            "conjugation": "C (D_F - 10 I) C = -(D_F - 10 I)",
            "parity_block_nonzero_counts": {"plus_plus": f_counts[0], "plus_minus": f_counts[1], "minus_plus": f_counts[2], "minus_minus": f_counts[3]},
            "status": "EXACT_COMPLEMENT_ODD",
        },
        "fano_channel": {
            "definition": "T246 same-line-fibre graph Laplacian L_F",
            "complement_conjugation_mismatch_entries": matrix_difference_count(fano_laplacian, conjugated_l),
            "parity_block_nonzero_counts": {"plus_plus": l_counts[0], "plus_minus": l_counts[1], "minus_plus": l_counts[2], "minus_minus": l_counts[3]},
            "off_diagonal_blocks_are_transposes": True,
            "status": "EXACT_MIXES_COMPLEMENT_PARITIES",
        },
        "complement_channel": {
            "definition": "C|s> = |63-s>",
            "parity_block_nonzero_counts": {"plus_plus": c_counts[0], "plus_minus": c_counts[1], "minus_plus": c_counts[2], "minus_minus": c_counts[3]},
            "status": "EXACT_PARITY_DIAGONAL",
        },
        "kristall_channel": {"status": "OPEN_INPUT_REQUIRED", "note": "No Kristall operator is inferred from the Q6 cube control."},
        "full_four_channel_spectrum": "OPEN",
        "epistemic_status": "EXACT_FINITE_MATRIX_IDENTITIES",
    }

def main():
    import argparse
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

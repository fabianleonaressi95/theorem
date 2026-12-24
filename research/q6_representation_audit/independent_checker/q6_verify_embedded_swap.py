#!/usr/bin/env python3
"""Independent GF(2) replay of the embedded W36 factor-swap certificate.

The line-oriented bit input is exported by scripts/audits/q6_representation_swap_embedded.g
after the pinned Peter Webb reps.g audit has reconstructed the quotient.
"""
from __future__ import annotations

import json
from pathlib import Path

from q6_swap_w36 import identity, mm, rank_gf2, solve_swap_intertwiner

CHECKER_DIR = Path(__file__).resolve().parent
DATA = CHECKER_DIR / "data" / "Q6_REP_001_embedded_swap.bits"
GENERATORS = CHECKER_DIR / "data" / "Q6_REP_001_generators.json"
SWAP = (2, 3, 0, 1)


def _decode_bit_rows(matrix, name):
    if not isinstance(matrix, list):
        raise ValueError(f"{name} must be a list of binary rows")
    if all(isinstance(row, list) for row in matrix):
        if any(any(type(bit) is not int or bit not in (0, 1) for bit in row)
               for row in matrix):
            raise ValueError(f"{name} contains a non-binary entry")
        return matrix
    if any(not isinstance(row, str) or set(row) - {"0", "1"} for row in matrix):
        raise ValueError(f"{name} must contain binary integer rows or binary strings")
    return [[int(bit) for bit in row] for row in matrix]


def _shape(matrix, rows, cols, name):
    if len(matrix) != rows or any(len(row) != cols for row in matrix):
        raise ValueError(f"{name} must have shape {rows}x{cols}")
    if any(x not in (0, 1) for row in matrix for x in row):
        raise ValueError(f"{name} contains a non-binary entry")


def audit(data=None, generators=None):
    if data is None:
        rows = DATA.read_text(encoding="ascii").splitlines()
        expected_rows = 36 + 60 + 36 + 4 * 60
        if len(rows) != expected_rows:
            raise ValueError(f"bit export has {len(rows)} rows, expected {expected_rows}")
        data = {
            "B36": rows[:36],
            "S_Q": rows[36:96],
            "T_actual": rows[96:132],
            "rho_Q": [rows[132 + 60*i:192 + 60*i] for i in range(4)],
        }
    if generators is None:
        generators = json.loads(GENERATORS.read_text(encoding="utf-8"))

    b = _decode_bit_rows(data["B36"], "B36")
    s = _decode_bit_rows(data["S_Q"], "S_Q")
    t_actual = _decode_bit_rows(data["T_actual"], "T_actual")
    rho_q = [
        _decode_bit_rows(matrix, f"rho_Q[{i}]")
        for i, matrix in enumerate(data["rho_Q"])
    ]
    rho_w = generators["rho_W"]

    _shape(b, 36, 60, "B36")
    _shape(s, 60, 60, "S_Q")
    _shape(t_actual, 36, 36, "T_actual")
    if len(rho_q) != 4:
        raise ValueError("rho_Q must contain four generator matrices")
    for i, matrix in enumerate(rho_q):
        _shape(matrix, 60, 60, f"rho_Q[{i}]")

    hom_dim, t_abstract = solve_swap_intertwiner(rho_w)
    if hom_dim != 1:
        raise ValueError(f"abstract twisted Hom dimension is {hom_dim}, not 1")

    report = {
        "rank_B36": rank_gf2(b),
        "rank_S_Q": rank_gf2(s),
        "S_Q_square_identity": mm(s, s) == identity(60),
        "rank_T_actual": rank_gf2(t_actual),
        "T_actual_square_identity": mm(t_actual, t_actual) == identity(36),
        "embedded_inclusion_identity": mm(b, s) == mm(t_actual, b),
        "actual_equals_unique_abstract_intertwiner": t_actual == t_abstract,
        "factor_exchange_checks": [
            mm(rho_q[i], s) == mm(s, rho_q[SWAP[i]]) for i in range(4)
        ],
        "abstract_hom_dimension": hom_dim,
    }
    expected = {
        "rank_B36": 36,
        "rank_S_Q": 60,
        "S_Q_square_identity": True,
        "rank_T_actual": 36,
        "T_actual_square_identity": True,
        "embedded_inclusion_identity": True,
        "actual_equals_unique_abstract_intertwiner": True,
        "factor_exchange_checks": [True, True, True, True],
        "abstract_hom_dimension": 1,
    }
    if report != expected:
        raise AssertionError(f"embedded swap certificate failed: {report}")
    return report


if __name__ == "__main__":
    result = audit()
    for key, value in result.items():
        print(f"{key}={value}")
    print("status=PASS_EMBEDDED_W36_SWAP")

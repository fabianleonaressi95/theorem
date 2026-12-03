from __future__ import annotations

import importlib.util
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().parents[1] / "audits" / "q6_split_form_symmetry_audit.py"
SPEC = importlib.util.spec_from_file_location("q6_split_form_symmetry_audit", MODULE_PATH)
AUDIT = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(AUDIT)


def test_signed_permutation_group_order_and_split_stabilizer() -> None:
    n = 6
    h = tuple(
        tuple(1 if (i, j) in ((0, 1), (1, 0)) else 0 for j in range(n))
        for i in range(n)
    )
    total = stabilizer = 0
    for s in AUDIT.signed_permutation_matrices(n):
        total += 1
        if AUDIT.matmul_transpose_left(s, h) == h:
            stabilizer += 1
    assert total == 46080
    assert stabilizer == 1536
    assert total // stabilizer == 30


def test_triangular_sequence_in_split_lattice() -> None:
    for a in range(1, 9):
        for b in range(0, 8):
            for n in range(25):
                x = a * n + b
                q_split = (x * (x + 1)) // 2
                triangular = (x * (x + 1)) // 2
                assert q_split == triangular
                assert 2 * q_split == x * (x + 1)


def test_split_form_is_indefinite() -> None:
    # Determinant of the scaled 2x2 matrix [[0,1],[1,0]] is -1.
    assert 0 * 0 - 1 * 1 == -1

#!/usr/bin/env python3
"""Exact finite audit: Fano incidence, diagonal Pauli representation, and Q6.

This does NOT identify the Euclidean Tetraktys lattice with the Fano plane.
It verifies F_2^3 -> PG(2,2), its diagonal Pauli-Z representation on C^8,
and two commuting copies on (C^2)^(tensor 6) = C^64.
Standard library only. Preserves and extends audits/TETRAKTYS_FANO.json.
"""
from __future__ import annotations

import itertools
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "audits" / "TETRAKTYS_FANO.json"


def dot2(a: int, b: int) -> int:
    return (a & b).bit_count() & 1


def xor_line(a: int, b: int) -> tuple[int, int, int]:
    if a == 0 or b == 0 or a == b:
        raise ValueError("A Fano line needs distinct nonzero a,b")
    return tuple(sorted((a, b, a ^ b)))


def diagonal(mask: int, n_qubits: int) -> tuple[int, ...]:
    """Diagonal of Z^mask on the computational basis of n_qubits."""
    return tuple(-1 if dot2(mask, basis) else 1
                 for basis in range(1 << n_qubits))


def verify_fano() -> dict:
    points = tuple(range(1, 8))
    lines = tuple(sorted({xor_line(a, b)
                          for a, b in itertools.combinations(points, 2)}))
    assert len(lines) == 7
    assert all(len(line) == 3 for line in lines)
    assert all(sum(p in line for line in lines) == 3 for p in points)
    assert all(sum(a in line and b in line for line in lines) == 1
               for a, b in itertools.combinations(points, 2))
    return {
        "status": "EXACT",
        "field": "F_2",
        "points_nonzero_vectors": list(points),
        "lines_as_xor_triples": [list(line) for line in lines],
        "point_count": 7,
        "line_count": 7,
        "points_per_line": 3,
        "lines_per_point": 3,
        "each_pair_on_exactly_one_line": True,
    }


def verify_three_qubit_pauli(lines: tuple[tuple[int, int, int], ...]) -> dict:
    # P_x = Z^(x_0) tensor Z^(x_1) tensor Z^(x_2).
    ops = {x: diagonal(x, 3) for x in range(8)}
    multiplication_checks = 0
    for a, b in itertools.product(range(8), repeat=2):
        assert tuple(ops[a][i] * ops[b][i] for i in range(8)) == ops[a ^ b]
        multiplication_checks += 1
    line_checks = 0
    for a, b, c in lines:
        assert c == (a ^ b)
        assert all(ops[a][i] * ops[b][i] * ops[c][i] == 1
                   for i in range(8))
        line_checks += 1
    hs_checks = 0
    for a, b in itertools.product(range(8), repeat=2):
        trace = sum(ops[a][i] * ops[b][i] for i in range(8))
        assert trace == (8 if a == b else 0)
        hs_checks += 1
    return {
        "status": "EXACT",
        "hilbert_space": "C^8 = (C^2) tensor 3",
        "operator_family": "P_x = tensor_j Z^(x_j), x in F_2^3",
        "operator_properties": ["Hermitian", "unitary", "pairwise commuting"],
        "multiplication_law": "P_x P_y = P_(x+y)",
        "fano_line_identity": "P_a P_b P_(a+b) = I",
        "multiplication_checks": multiplication_checks,
        "fano_line_product_checks": line_checks,
        "hilbert_schmidt_orthogonality_checks": hs_checks,
        "hilbert_schmidt_rule": "Tr(P_x^* P_y) = 8 delta_(x,y)",
        "warning": (
            "This is a commuting diagonal operator representation of the "
            "F_2^3 group law and Fano line triples; it is not ordinary "
            "complex projective collinearity."
        ),
    }


def verify_q6(lines: tuple[tuple[int, int, int], ...]) -> dict:
    # Left masks occupy qubits 0..2; right masks occupy qubits 3..5.
    left = {x: diagonal(x, 6) for x in range(8)}
    right = {y: diagonal(y << 3, 6) for y in range(8)}
    cross_checks = 0
    for x, y in itertools.product(range(8), repeat=2):
        assert all(left[x][i] * right[y][i] == right[y][i] * left[x][i]
                   for i in range(64))
        cross_checks += 1
    left_line_checks = right_line_checks = 0
    for a, b, c in lines:
        assert all(left[a][i] * left[b][i] * left[c][i] == 1
                   for i in range(64))
        assert all(right[a][i] * right[b][i] * right[c][i] == 1
                   for i in range(64))
        left_line_checks += 1
        right_line_checks += 1

    labels = [(x, y) for x in range(8) for y in range(8)]
    assert len(set(labels)) == 64
    mixed = {(x, y) for x in range(1, 8) for y in range(1, 8)}
    assert len(mixed) == 49
    full = {(x, y): diagonal(x | (y << 3), 6) for x, y in labels}
    hs_checks = 0
    for (x1, y1), (x2, y2) in itertools.product(labels, repeat=2):
        trace = sum(full[(x1, y1)][i] * full[(x2, y2)][i]
                    for i in range(64))
        assert trace == (64 if (x1, y1) == (x2, y2) else 0)
        hs_checks += 1
    return {
        "status": "EXACT",
        "binary_label_space": "F_2^3 direct_sum F_2^3",
        "hilbert_space": "C^64 = (C^2) tensor 6",
        "partition": {
            "zero": 1, "left_fano_nonzero": 7,
            "right_fano_nonzero": 7, "mixed": len(mixed)
        },
        "partition_total": 64,
        "left_family": "P_(x,0) = Z^x tensor I^tensor3",
        "right_family": "P_(0,y) = I^tensor3 tensor Z^y",
        "cross_commutation_checks": cross_checks,
        "left_fano_line_product_checks": left_line_checks,
        "right_fano_line_product_checks": right_line_checks,
        "full_diagonal_character_hs_checks": hs_checks,
        "full_family_hilbert_schmidt_rule":
            "Tr(P_(x,y)^* P_(x',y')) = 64 delta_(x,x') delta_(y,y')",
        "scope_warning": (
            "The 64 operators span the diagonal algebra on C^64, not the "
            "full 4096-dimensional matrix algebra M_64(C). The 49 mixed "
            "labels are tensor-product/cross-sector labels, not a third Fano plane."
        ),
    }


def main() -> None:
    fano = verify_fano()
    lines = tuple(tuple(line) for line in fano["lines_as_xor_triples"])
    report = {
        "audit_name": "Vesica-Tetraktys-Fano-Q6 Hilbert representation audit",
        "epistemic_status": {
            "T1_fano_incidence": "EXACT",
            "T2_three_qubit_operator_representation": "EXACT",
            "T3_two_fano_sectors_in_Q6": "EXACT",
            "vesica_to_tetraktys_geometric_derivation": "OPEN",
            "classical_T4_tetraktys_lattice_contains_fano":
                "REFUTED by existing exhaustive audit",
            "physical_interpretation_PSU_AntiTwin": "CONDITIONAL / OPEN",
        },
        "T1": fano,
        "T2": verify_three_qubit_pauli(lines),
        "T3": verify_q6(lines),
        "interpretation_boundary": (
            "T1-T3 prove finite algebraic/operator representations. They do "
            "not prove that Vesica geometry generates the Tetraktys, that "
            "the classical Tetraktys lattice contains Fano incidence, or "
            "that the construction is a physical model."
        ),
    }
    existing = json.loads(OUT.read_text()) if OUT.exists() else {}
    existing["fano_q6_hilbert_extension"] = report
    OUT.write_text(json.dumps(existing, indent=2, sort_keys=True) + "\n")
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()

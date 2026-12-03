#!/usr/bin/env python3
"""Exact modular certificate for a C4-equivariant 64-state toy system.

Run from any working directory:
    python research/audits/audit_human_design_c4_state_space.py

The construction uses the checked-in integer incidence matrix M, the King Wen
bit convention in the neighbouring audit, the C4 Reynolds average of Q6
adjacency, and a positive C4-invariant diagonal orbit-rate D.

A full-rank observability matrix modulo p=101 is a certificate that the
corresponding integer observability matrix has full column rank over Q.
This is a finite-dimensional mathematical control model, not an AFC model.
"""
from __future__ import annotations

import csv
import runpy
from pathlib import Path

from sympy import Matrix
from sympy.polys.matrices import DomainMatrix
from sympy.polys.domains import QQ

P = 101
ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "research" / "data" / "HUMAN_DESIGN_GATE_SIGN_INCIDENCE_EIGHTHS_DEG.csv"
SOURCE_AUDIT = Path(__file__).with_name("audit_human_design_ravemandala_q6.py")


def matmul_mod(a: list[list[int]], b: list[list[int]], p: int) -> list[list[int]]:
    bt = list(zip(*b))
    return [[sum(x * y for x, y in zip(row, col)) % p for col in bt] for row in a]


def matmul_int(a: list[list[int]], b: list[list[int]]) -> list[list[int]]:
    bt = list(zip(*b))
    return [[sum(x * y for x, y in zip(row, col)) for col in bt] for row in a]


def exact_rank_over_q(rows: list[list[int]]) -> int:
    """Exact rational rank, using the pinned SymPy audit dependency."""
    return DomainMatrix.from_Matrix(Matrix(rows)).convert_to(QQ).rank()


def exact_observability_rank(m: list[list[int]], h: list[list[int]], blocks: int) -> int:
    """Exact rank over Q of the stacked rows M, MH, ..., MH^(blocks-1)."""
    current = [row[:] for row in m]
    stacked: list[list[int]] = []
    for _ in range(blocks):
        stacked.extend(current)
        current = matmul_int(current, h)
    return exact_rank_over_q(stacked)


def modular_observability_profile(m: list[list[int]], h: list[list[int]], p: int) -> list[int]:
    """Incremental row rank of [M; MH; ...; MH^63] over GF(p)."""
    basis: dict[int, list[int]] = {}
    current = [[x % p for x in row] for row in m]
    profile: list[int] = []

    for _power in range(64):
        for source in current:
            v = source[:]
            for pivot in sorted(basis):
                if v[pivot]:
                    factor = v[pivot]
                    pivot_row = basis[pivot]
                    v = [(x - factor * y) % p for x, y in zip(v, pivot_row)]
            pivot = next((i for i, value in enumerate(v) if value), None)
            if pivot is None:
                continue
            inverse = pow(v[pivot], -1, p)
            v = [(value * inverse) % p for value in v]
            for old_pivot, old_row in list(basis.items()):
                if old_row[pivot]:
                    factor = old_row[pivot]
                    basis[old_pivot] = [
                        (x - factor * y) % p for x, y in zip(old_row, v)
                    ]
            basis[pivot] = v

        profile.append(len(basis))
        if len(basis) == 64:
            break
        current = matmul_mod(current, h, p)

    return profile


def main() -> None:
    audit = runpy.run_path(str(SOURCE_AUDIT))
    gate_order = audit["GATE_ORDER"]
    king_wen_bits = audit["KING_WEN_BITS"]

    with DATA.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        gate_columns = reader.fieldnames[1:]
        rows = list(reader)
    assert len(gate_columns) == 64 and len(rows) == 12

    # M is stored in eighth-degree units; keep it integer.
    m = [[int(row[g]) for g in gate_columns] for row in rows]
    assert all(sum(row) == 240 for row in m)
    assert all(sum(m[s][i] for s in range(12)) == 45 for i in range(64))

    # Q6 adjacency in Gate-position order, with the source audit's encoding.
    words = [int(king_wen_bits[g - 1], 2) for g in gate_order]
    a = [[0] * 64 for _ in range(64)]
    for i in range(64):
        for j in range(64):
            if i != j and (words[i] ^ words[j]).bit_count() == 1:
                a[i][j] = 1

    # S = sum_{k=0}^3 P^{-k} A P^k, where P shifts Gate slots by +16.
    s = [[0] * 64 for _ in range(64)]
    for i in range(64):
        for j in range(64):
            s[i][j] = sum(a[(i - 16*k) % 64][(j - 16*k) % 64] for k in range(4))
            assert s[i][j] % 2 == 0

    # L_C4 = 6I - S/4. The integer matrix below is 4050*L_C4.
    l_scaled = [
        [(24300 if i == j else 0) - 2025 * (s[i][j] // 2) for j in range(64)]
        for i in range(64)
    ]

    # K=M^T M. D has 16 positive rates, repeated on each C4 orbit.
    k = [
        [sum(m[r][i] * m[r][j] for r in range(12)) for j in range(64)]
        for i in range(64)
    ]
    orbit_rates = list(range(1, 17))
    d_scaled = [
        [4050 * orbit_rates[i % 16] if i == j else 0 for j in range(64)]
        for i in range(64)
    ]

    # H = K/2025 + L_C4 + D. H_scaled=4050*H is integer.
    h = [
        [2 * k[i][j] + l_scaled[i][j] + d_scaled[i][j] for j in range(64)]
        for i in range(64)
    ]

    # Check C4 invariance of the generator and incidence intertwining.
    assert all(h[(i + 16) % 64][(j + 16) % 64] == h[i][j]
               for i in range(64) for j in range(64))
    assert all(m[(r + 3) % 12][(i + 16) % 64] == m[r][i]
               for r in range(12) for i in range(64))

    profile = modular_observability_profile(m, h, P)
    assert profile == [12, 24, 36, 48, 60, 64], profile

    # A two-valued positive orbit-rate witness: eight rates are 2, eight are 1.
    # Verified: cumulative profile reaches 64. The previously listed
    # (1,2,2,1,2,2,1,2,1,2,2,1,1,2,1,2) pattern only reaches rank 63 mod 101
    # and is NOT a certificate; do not reuse it.
    binary_rates = [1, 2, 2, 2, 1, 2, 2, 1, 2, 1, 1, 1, 1, 2, 2, 1]
    assert binary_rates.count(1) == 8 and binary_rates.count(2) == 8
    d_binary = [
        [4050 * binary_rates[i % 16] if i == j else 0 for j in range(64)]
        for i in range(64)
    ]
    h_binary = [
        [2 * k[i][j] + l_scaled[i][j] + d_binary[i][j] for j in range(64)]
        for i in range(64)
    ]
    binary_profile = modular_observability_profile(m, h_binary, P)
    assert binary_profile == [12, 24, 36, 48, 60, 64], binary_profile

    # Unaugmented baseline D=0: the GF(101) profile stabilizes at rank 34.
    # This proves rational rank >= 34, but not the matching rational upper bound.
    # but a modular rank alone does not establish the matching rational upper bound.
    h_zero = [
        [2 * k[i][j] + l_scaled[i][j] for j in range(64)]
        for i in range(64)
    ]
    zero_profile = modular_observability_profile(m, h_zero, P)
    assert zero_profile[:4] == [12, 23, 30, 34]
    assert set(zero_profile[4:]) == {34}

    # Exact QQ certificate: adding M*H^4 does not increase the rank beyond 34.
    # The span of M,...,M*H^3 is therefore H-invariant, so no later power adds rank.
    baseline_rank_through_h3 = exact_observability_rank(m, h_zero, blocks=4)
    baseline_rank_through_h4 = exact_observability_rank(m, h_zero, blocks=5)
    assert baseline_rank_through_h3 == 34, baseline_rank_through_h3
    assert baseline_rank_through_h4 == 34, baseline_rank_through_h4

    # Uniform D is only a scalar shift of H; it gives the same rank profile.
    d_uniform = [
        [4050 if i == j else 0 for j in range(64)]
        for i in range(64)
    ]
    h_uniform = [
        [2 * k[i][j] + l_scaled[i][j] + d_uniform[i][j] for j in range(64)]
        for i in range(64)
    ]
    uniform_profile = modular_observability_profile(m, h_uniform, P)
    assert uniform_profile == zero_profile, (uniform_profile, zero_profile)

    print({
        "state_dimension": 64,
        "output_dimension": 12,
        "input_dimension": 12,
        "C4_invariant": True,
        "orbit_rates": orbit_rates,
        "binary_two_value_rates": binary_rates,
        "binary_observability_rank_profile_GF101": binary_profile,
        "uniform_rate_observability_rank_profile_GF101": uniform_profile,
        "unaugmented_D0_rank_profile_GF101": zero_profile,
        "uniform_equals_D0_profile_GF101": uniform_profile == zero_profile,
        "baseline_rational_observability_rank": baseline_rank_through_h4,
        "baseline_unobservable_dimension": 64 - baseline_rank_through_h4,
        "baseline_krylov_closure_certified": baseline_rank_through_h3 == baseline_rank_through_h4,
        "modulus": P,
        "observability_rank_profile_GF101": profile,
        "rational_observability_rank": 64,
        "rational_controllability_rank_for_B_equals_M_transpose": 64,
        "certificate": (
            "full column rank modulo 101 of the integer observability matrix "
            "implies full column rank over Q"
        ),
        "status": "exact finite-dimensional toy model; no physical calibration",
    })


if __name__ == "__main__":
    main()

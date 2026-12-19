#!/usr/bin/env python3
"""Exact twisted Hodge-Laplacian audit for the Möbius sign cover.

The base is the 12-edge cycle. A real rank-one local system has transport
+1 on eleven edges and -1 on the closing edge, hence holonomy -1. Its
connected double cover is C24 -> C12. The deck-even and deck-odd sectors
of the ordinary C24 graph Laplacian are respectively the periodic and
anti-periodic (twisted) C12 Laplacians.

This is an exact finite graph-Hodge calculation, not yet a Hodge theory
calculation on the full order complex B_6^circ or a Kerr model.
"""
from __future__ import annotations

import json
from math import cos, pi

N = 12
COVER_N = 24


def _trim(poly):
    while len(poly) > 1 and poly[-1] == 0:
        poly.pop()
    return poly


def _poly_add(a, b):
    out = [0] * max(len(a), len(b))
    for i, value in enumerate(a):
        out[i] += value
    for i, value in enumerate(b):
        out[i] += value
    return _trim(out)


def _poly_neg(a):
    return [-value for value in a]


def _poly_mul_by_linear(poly, constant, x_coefficient):
    out = [0] * (len(poly) + 1)
    for i, value in enumerate(poly):
        out[i] += constant * value
        out[i + 1] += x_coefficient * value
    return _trim(out)


def _charpoly_integer_matrix(matrix):
    """det(x I - matrix), coefficients in ascending powers of x.

    Subset dynamic programming evaluates the Leibniz determinant in
    O(n 2^n) polynomial operations; no floating-point eigensolver is used.
    """
    n = len(matrix)
    entries = []
    for i in range(n):
        row = []
        for j in range(n):
            value = -matrix[i][j]
            row.append([value, 1] if i == j else [value])
        entries.append(row)

    dp = {0: [1]}
    for i in range(n):
        next_dp = {}
        for mask, partial in dp.items():
            for j in range(n):
                if (mask >> j) & 1:
                    continue
                inversions = (mask >> (j + 1)).bit_count()
                entry = entries[i][j]
                term = _poly_mul_by_linear(
                    partial, entry[0], entry[1] if len(entry) > 1 else 0
                )
                if inversions % 2:
                    term = _poly_neg(term)
                new_mask = mask | (1 << j)
                next_dp[new_mask] = _poly_add(
                    next_dp.get(new_mask, [0]), term
                )
        dp = next_dp
    return dp[(1 << n) - 1]


def _matmul(a, b):
    return [
        [sum(a[i][k] * b[k][j] for k in range(len(b)))
         for j in range(len(b[0]))]
        for i in range(len(a))
    ]


def _transpose(matrix):
    return [list(row) for row in zip(*matrix)]


def _twisted_incidence():
    """D: C^0(C12; L) -> C^1(C12; L), with total holonomy -1."""
    d = [[0] * N for _ in range(N)]
    for edge in range(N):
        d[edge][edge] = -1
        d[edge][(edge + 1) % N] = 1 if edge < N - 1 else -1
    return d


def _sector_laplacian(deck_sign):
    """C24 Laplacian restricted to deck eigenvalue +1 or -1.

    A vector in the sector obeys x_(j+12) = deck_sign*x_j.
    The boundary coupling on the 12-vertex fundamental domain is
    therefore -deck_sign.
    """
    matrix = [[0] * N for _ in range(N)]
    for i in range(N):
        matrix[i][i] = 2
        matrix[i][(i - 1) % N] -= 1
        matrix[i][(i + 1) % N] -= 1
    if deck_sign == -1:
        matrix[0][N - 1] = 1
        matrix[N - 1][0] = 1
    return matrix


def _chebyshev_cycle_polynomials(n):
    """Return 2*T_n(1-x/2) in Z[x], ascending coefficient order."""
    previous = [2]
    current = [2, -1]
    if n == 0:
        return previous
    if n == 1:
        return current
    for _ in range(1, n):
        next_poly = _poly_add(
            _poly_mul_by_linear(current, 2, -1),
            _poly_neg(previous),
        )
        previous, current = current, next_poly
    return current


def _expected_sector_polynomials():
    qn = _chebyshev_cycle_polynomials(N)
    periodic = qn[:]
    periodic[0] -= 2
    twisted = qn[:]
    twisted[0] += 2
    return _trim(periodic), _trim(twisted)


def _cycle_laplacian(n):
    matrix = [[0] * n for _ in range(n)]
    for i in range(n):
        matrix[i][i] = 2
        matrix[i][(i - 1) % n] -= 1
        matrix[i][(i + 1) % n] -= 1
    return matrix


def audit():
    d = _twisted_incidence()
    d_star = _transpose(d)
    delta_0 = _matmul(d_star, d)
    delta_1 = _matmul(d, d_star)
    assert delta_0 == delta_1

    periodic = _sector_laplacian(+1)
    twisted = _sector_laplacian(-1)
    assert twisted == delta_0

    expected_periodic, expected_twisted = _expected_sector_polynomials()
    char_periodic = _charpoly_integer_matrix(periodic)
    char_twisted = _charpoly_integer_matrix(twisted)
    assert char_periodic == expected_periodic
    assert char_twisted == expected_twisted

    cover_laplacian = _cycle_laplacian(COVER_N)
    deck_permutation = tuple((j + N) % COVER_N for j in range(COVER_N))
    assert len(set(deck_permutation)) == COVER_N
    for j in range(COVER_N):
        assert deck_permutation[deck_permutation[j]] == j

    # Verify both invariant-subspace restrictions using b_i=e_i+s*e_(i+12).
    for sign, restricted in ((+1, periodic), (-1, twisted)):
        basis = [[0] * N for _ in range(COVER_N)]
        for i in range(N):
            basis[i][i] = 1
            basis[i + N][i] = sign
        image = _matmul(cover_laplacian, basis)
        for row in range(COVER_N):
            for col in range(N):
                expected = sum(
                    basis[row][k] * restricted[k][col] for k in range(N)
                )
                assert image[row][col] == expected

    # det(Delta_0)=4, so twisted cohomology vanishes in degrees 0 and 1.
    assert char_twisted[0] == 4
    assert char_twisted[-1] == 1

    periodic_numeric = [
        round(2 - 2 * cos(2 * pi * k / N), 12) for k in range(N)
    ]
    twisted_numeric = [
        round(2 - 2 * cos((2 * k + 1) * pi / N), 12)
        for k in range(N)
    ]

    return {
        "status": "EXACT_CERTIFICATE",
        "base_cycle": {"vertices": N, "edges": N, "local_system_holonomy": -1},
        "cover": {
            "graph": "C24 -> C12",
            "degree": 2,
            "deck_exchange": "j -> j+12 (mod 24)",
            "deck_sector_dimensions": {"even": 12, "odd": 12},
        },
        "twisted_cochain_complex": {
            "differential": "D[i,i]=-1; D[i,i+1]=+1 except closing edge -1",
            "delta_0_equals_DstarD": True,
            "delta_1_equals_DDstar": True,
            "H0_dimension": 0,
            "H1_dimension": 0,
            "det_delta_0": 4,
        },
        "sector_spectra": {
            "deck_even_periodic": {
                "characteristic_polynomial_coefficients_ascending": char_periodic,
                "root_description": "2-2*cos(2*pi*k/12), k=0,...,11",
                "numeric_eigenvalues": periodic_numeric,
            },
            "deck_odd_twisted": {
                "characteristic_polynomial_coefficients_ascending": char_twisted,
                "root_description": "2-2*cos((2*k+1)*pi/12), k=0,...,11",
                "numeric_eigenvalues": twisted_numeric,
            },
        },
        "exact_polynomial_checks": {
            "periodic_matches_2T12(1-x/2)-2": True,
            "twisted_matches_2T12(1-x/2)+2": True,
            "twisted_sector_has_zero_mode": False,
        },
        "scope": {
            "finite_graph_twisted_hodge_laplacian": "EXACT_CERTIFICATE",
            "extension_to_full_B6_order_complex": "OPEN",
            "higher_cochain_deck_sector_decomposition": "OPEN",
            "mass_weighted_or_anisotropic_weitzenboeck_operator": "OPEN",
            "continuum_mobiuson_operator_identification": "OPEN",
            "frolov_thorne_or_kerr_spectral_identification": "OPEN",
        },
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=2, sort_keys=True))

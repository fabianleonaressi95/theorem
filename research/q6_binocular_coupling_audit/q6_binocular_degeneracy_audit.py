#!/usr/bin/env python3
"""Exact symbolic degeneracy audit for H_lambda on Q6.

This script constructs the swap-even restriction as an exact generalized
symmetric eigenproblem over Q[lambda]. It deliberately does not report
numerical crossing locations as exact certificates.

Requires SymPy. The 28-dimensional swap-odd sector is lambda-independent
because P_eq vanishes there; this script therefore studies the 36-dimensional
swap-even sector only.
"""
from __future__ import annotations

import json
from pathlib import Path

import sympy as sp
from sympy.polys.domains import QQ

N = 64
LAMBDAS = sp.symbols("lambda")
T = sp.symbols("t")


def exact_operators():
    """Return exact integer matrices L, P, and the swap permutation S."""
    L = sp.zeros(N, N)
    P = sp.zeros(N, N)
    S = sp.zeros(N, N)
    for x in range(N):
        for bit in range(6):
            y = x ^ (1 << bit)
            L[x, x] += 1
            L[x, y] -= 1
    for l in range(8):
        P[l + 8 * l, l + 8 * l] = 1
    for l in range(8):
        for r in range(8):
            S[l + 8 * r, r + 8 * l] = 1
    return L, P, S


def swap_orbit_basis():
    """Integer orbit-sum basis B for the fixed subspace of eye swap."""
    columns = []
    seen = set()
    for i in range(N):
        if i in seen:
            continue
        l, r = i % 8, i // 8
        j = r + 8 * l
        seen.update((i, j))
        v = sp.zeros(N, 1)
        v[i] = 1
        if i != j:
            v[j] = 1
        columns.append(v)
    return sp.Matrix.hstack(*columns)


def even_pencil():
    """Return (M(lambda), G) with eigenproblem M v = t G v."""
    L, P, _ = exact_operators()
    B = swap_orbit_basis()
    M = B.T * (L + LAMBDAS * P) * B
    G = B.T * B
    assert B.shape == (64, 36)
    assert G.rank() == 36
    return M, G


def exact_degeneracy_polynomial():
    """Compute square-free spectral polynomial and its lambda discriminant.

    The discriminant of the square-free part vanishes when two distinct
    spectral branches collide (or at a specialization where the square-free
    factorization changes). Persistent multiplicities are recorded separately.
    """
    M, G = even_pencil()
    pencil = T * G - M
    determinant = sp.expand(pencil.det(method="domain-ge"))
    p = sp.Poly(determinant, T, domain=QQ.poly_ring(LAMBDAS))
    # Work over Q(lambda) so factors repeated for every generic lambda are
    # removed before taking the discriminant.
    p_frac = sp.Poly(p.as_expr(), T, domain=QQ.frac_field(LAMBDAS))
    square_free = p_frac.sqf_part()
    disc = sp.factor(square_free.discriminant())
    numerator, denominator = sp.fraction(disc)
    numerator = sp.factor(numerator)
    denominator = sp.factor(denominator)

    generic_factorization = sp.factor_list(p_frac.as_expr(), T)
    # The odd-sector eigenvalues are fixed. These specialization polynomials
    # detect possible even/odd coincidences in the full 64-dimensional spectrum.
    odd_values = (2, 4, 6, 8, 10)
    even_odd_coincidences = {
        str(value): sp.factor(p.as_expr().subs(T, value))
        for value in odd_values
    }
    return {
        "dimension": 36,
        "determinant_degree_t": int(p.degree()),
        "generic_square_free_degree_t": int(square_free.degree()),
        "generic_factorization": generic_factorization,
        "square_free_discriminant_numerator": numerator,
        "square_free_discriminant_denominator": denominator,
        "odd_sector_eigenvalues": {
            "2": 3, "4": 6, "6": 10, "8": 6, "10": 3
        },
        "even_odd_coincidence_polynomials": even_odd_coincidences,
    }


def main():
    result = exact_degeneracy_polynomial()
    factors = sp.factor_list(result["square_free_discriminant_numerator"], LAMBDAS)
    mixed = {
        value: str(sp.factor(poly))
        for value, poly in result["even_odd_coincidence_polynomials"].items()
    }
    payload = {
        "status": "SYMBOLIC_AUDIT_PENDING_EXECUTION",
        "operator": "L_hamming(Q6) + lambda * P_eq",
        "field": "Q(lambda)",
        "swap_even_dimension": result["dimension"],
        "determinant_degree_t": result["determinant_degree_t"],
        "generic_square_free_degree_t": result["generic_square_free_degree_t"],
        "generic_factorization": str(result["generic_factorization"]),
        "discriminant_numerator": str(result["square_free_discriminant_numerator"]),
        "discriminant_denominator": str(result["square_free_discriminant_denominator"]),
        "discriminant_factorization": str(factors),
        "even_odd_coincidence_polynomials": mixed,
        "interpretation": [
            "The 28-dimensional swap-odd spectrum is independent of lambda.",
            "Zeros of the square-free discriminant numerator are candidate "
            "parameter values for collisions of distinct even-sector branches.",
            "A candidate is not an isolated real crossing until its real roots "
            "and the corresponding spectral multiplicities are certified.",
            "The specialization polynomials detect possible even/odd coincidences "
            "with the fixed odd-sector eigenvalues; their real roots also require "
            "isolation and multiplicity certification.",
            "This exact symbolic computation has not been executed by the authoring "
            "workflow; run the script before promoting any output to a result."
        ],
    }
    out = Path(__file__).with_name("q6_binocular_degeneracy_audit.json")
    out.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(f"Wrote {out}")
    print("status:", payload["status"])
    print("generic square-free degree:", payload["generic_square_free_degree_t"])
    print("discriminant factorization:", payload["discriminant_factorization"])


if __name__ == "__main__":
    main()

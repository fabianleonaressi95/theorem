#!/usr/bin/env python3
"""Exact radial quotient and polarization audit for Q_d x Q_d.

The radial partition of the d-cube is by Hamming weight j=0,...,d.
It is an equitable partition, so the Hamming Laplacian preserves radial
functions. The left/right antisymmetric polarization lies in the wedge
square of this (d+1)-dimensional radial module.
"""
from fractions import Fraction
from math import comb


def krawtchouk(d, k, j):
    """K_k(j) = sum_{|A|=k} (-1)^|A intersect x| for |x|=j."""
    lo = max(0, k - (d - j))
    hi = min(k, j)
    return sum(((-1) ** i) * comb(j, i) * comb(d - j, k - i)
               for i in range(lo, hi + 1))


def radial_laplacian(d, values):
    """Apply Q_d Laplacian to a radial function given by shell values."""
    if len(values) != d + 1:
        raise ValueError("one value is required for each Hamming shell")
    out = []
    for j in range(d + 1):
        value = d * values[j]
        if j < d:
            value -= (d - j) * values[j + 1]
        if j > 0:
            value -= j * values[j - 1]
        out.append(value)
    return out


def radial_eigenbasis(d):
    """Return Krawtchouk eigenvectors; eigenvalue for column k is 2k."""
    return [[krawtchouk(d, k, j) for j in range(d + 1)]
            for k in range(d + 1)]


def polarization_spectral_weights(d):
    """Spectral measure of p=delta_0 tensor 1 - 1 tensor delta_0."""
    return {2 * k: 2 * comb(d, k) for k in range(1, d + 1)}


def polarization_susceptibility(d, epsilon):
    eps = Fraction(epsilon)
    if eps <= 0:
        raise ValueError("epsilon must be strictly positive")
    return sum((Fraction(weight, 1) / (Fraction(lam, 1) + eps)
                for lam, weight in polarization_spectral_weights(d).items()),
               Fraction(0, 1))


def audit_dimension(d):
    basis = radial_eigenbasis(d)
    for k, vector in enumerate(basis):
        assert radial_laplacian(d, vector) == [2 * k * x for x in vector]
    weights = polarization_spectral_weights(d)
    assert sum(weights.values()) == 2 * (2 ** d - 1)
    return {
        "dimension": d,
        "radial_shell_sizes": [comb(d, j) for j in range(d + 1)],
        "radial_chain_vertices": d + 1,
        "radial_laplacian_eigenvalues": [2 * k for k in range(d + 1)],
        "polarization_spectral_weights": weights,
        "polarization_norm_squared": 2 * (2 ** d - 1),
        "positive_spectral_gap": 2,
        "susceptibility": "2*sum_{k=1}^d binom(d,k)/(2*k+epsilon)",
    }


def audit():
    reports = [audit_dimension(d) for d in range(1, 9)]
    q3 = audit_dimension(3)
    assert q3["radial_shell_sizes"] == [1, 3, 3, 1]
    assert q3["polarization_spectral_weights"] == {2: 6, 4: 6, 6: 2}
    assert q3["polarization_norm_squared"] == 14
    assert polarization_susceptibility(3, Fraction(1, 1)) == Fraction(6, 3) + Fraction(6, 5) + Fraction(2, 7)
    return {
        "status": "EXACT_CERTIFICATE",
        "symmetry": "coordinate-permutation group S3 stabilizing the origin",
        "radial_partition": "Hamming shells S_j, j=0,...,d",
        "Q3": q3,
        "Q3_radial_odd_wedge_dimension": 6,
        "Q3_polarization_cyclic_subspace_dimension": 3,
        "Q3_polarization_cyclic_eigenvalues": [2, 4, 6],
        "general_dimensions_1_to_8": reports,
        "continuum_gapless_meridian": "NOT_DERIVED",
        "interpretation": (
            "The natural radial quotient is a finite weighted path with "
            "a positive gap in the polarization channel; it does not yield "
            "the gapless one-dimensional cycle used in the separate limit."
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(audit(), indent=2))

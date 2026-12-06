#!/usr/bin/env python3
"""Möbius-zeta heat operator on the repository's Q6 square 2-skeleton.

Uses the exact integer incidence matrices from src.rgs_q6_equivariant_cochains.
Numerical spectral functional calculus is performed with NumPy/SciPy.
The finite complex is C0 -> C1 -> C2, with no C3 term in this model.
"""
from __future__ import annotations

from collections import Counter
import json
import math

import numpy as np
from scipy.special import zeta as riemann_zeta
from scipy.linalg import expm

from src.rgs_q6_equivariant_cochains import build_q6_cochain_complex


EXPECTED = {
    0: {0: 1, 2: 6, 4: 15, 6: 20, 8: 15, 10: 6, 12: 1},
    1: {2: 6, 4: 30, 6: 60, 8: 60, 10: 30, 12: 6},
    2: {0: 111, 4: 15, 6: 40, 8: 45, 10: 24, 12: 5},
}


def mobius_sieve(n: int) -> np.ndarray:
    """Return mu(0),...,mu(n) by an integer sieve."""
    if n < 1:
        raise ValueError("n must be >= 1")
    mu = np.ones(n + 1, dtype=np.int8)
    mu[0] = 0
    prime = np.ones(n + 1, dtype=bool)
    prime[:2] = False
    for p in range(2, math.isqrt(n) + 1):
        if prime[p]:
            prime[p * p:n + 1:p] = False
    for p in range(2, n + 1):
        if prime[p]:
            mu[p:n + 1:p] *= -1
            if p * p <= n:
                mu[p * p:n + 1:p * p] = 0
    return mu



def scale_translation_mobius_multiplier(exponent: float, cutoff: int = 10000) -> float:
    """Truncated multiplier of sum mu(m)/m V_m on x**exponent.

    V_m f(x)=f(x/m), so V_m(x**z)=m**(-z) x**z.
    This is deliberately distinct from root dilation f(x**(1/m)).
    """
    if exponent <= 0 or cutoff < 1:
        raise ValueError("exponent must be positive and cutoff >= 1")
    mu = mobius_sieve(cutoff)[1:].astype(np.float64)
    n = np.arange(1, cutoff + 1, dtype=np.float64)
    return float(np.sum(mu / n ** (1.0 + exponent)))


def root_dilation_character_ratio(x: float, exponent: float, m: int = 2) -> float:
    """Ratio f(x**(1/m))/f(x) for f(x)=x**exponent; x-dependent."""
    if x <= 0 or exponent == 0 or m < 2:
        raise ValueError("x must be positive, exponent nonzero, and m >= 2")
    return float(x ** (exponent / m - exponent))




def continuous_scale_heat_operator(laplacian: np.ndarray, scale: float) -> np.ndarray:
    """Canonical R_+ scale representation H_r = exp(-(log r) Delta)."""
    if scale <= 0:
        raise ValueError("scale must be positive")
    return expm(-math.log(scale) * laplacian)



def q6_laplacians():
    """Return the three standard-inner-product Hodge Laplacians."""
    q6 = build_q6_cochain_complex()
    D0 = q6["D0"].astype(np.float64)
    D1 = q6["D1"].astype(np.float64)
    L0 = D0.T @ D0
    L1 = D0 @ D0.T + D1.T @ D1
    # Top degree of the stored square 2-skeleton: no D2 is supplied.
    L2 = D1 @ D1.T
    return q6, D0, D1, (L0, L1, L2)


def _symmetric_eigensystem(matrix):
    w, V = np.linalg.eigh((matrix + matrix.T) / 2.0)
    w[np.abs(w) < 1e-9] = 0.0
    return w, V


def _zeta_multiplier(eigenvalues):
    values = np.zeros_like(eigenvalues, dtype=np.float64)
    positive = eigenvalues > 0.5
    values[positive] = 1.0 / riemann_zeta(1.0 + eigenvalues[positive], 1.0)
    return values


def _spectrum_counts(eigenvalues):
    rounded = np.rint(eigenvalues).astype(int)
    if np.max(np.abs(eigenvalues - rounded)) > 1e-8:
        raise AssertionError("Q6 Hodge spectrum is not integral to tolerance")
    return dict(sorted(Counter(rounded.tolist()).items()))


def audit_q6_mobius_zeta_heat(cutoff: int = 1000) -> dict:
    """Build G_k, check chain-map residuals and Möbius heat truncation.

    For each positive eigenvalue lambda, the scalar tail obeys
        |sum_{n>cutoff} mu(n) n^(-1-lambda)|
        <= cutoff^(-lambda) / lambda.
    This follows from |mu(n)| <= 1 and the integral test.
    """
    if cutoff < 10:
        raise ValueError("cutoff must be >= 10")

    q6, D0, D1, laplacians = q6_laplacians()
    eigensystems = [_symmetric_eigensystem(L) for L in laplacians]
    spectra = [_spectrum_counts(w) for w, _ in eigensystems]
    if spectra != [EXPECTED[k] for k in range(3)]:
        raise AssertionError(f"unexpected Q6 spectra: {spectra}")

    multipliers = [_zeta_multiplier(w) for w, _ in eigensystems]
    G = [
        (V * g[np.newaxis, :]) @ V.T
        for (w, V), g in zip(eigensystems, multipliers)
    ]

    d1d0_exact = int(np.max(np.abs(q6["D1"].astype(np.int64)
                                      @ q6["D0"].astype(np.int64))))
    chain0 = float(np.linalg.norm(D0 @ G[0] - G[1] @ D0, ord=2))
    chain1 = float(np.linalg.norm(D1 @ G[1] - G[2] @ D1, ord=2))

    mu = mobius_sieve(cutoff)
    n = np.arange(1, cutoff + 1, dtype=np.float64)
    heat_errors = []
    tail_bounds = []
    multiplier_table = {}
    for degree, (w, _) in enumerate(eigensystems):
        positive = w > 0.5
        lam = w[positive]
        # mu[1:] and n[:] both correspond to n = 1,...,cutoff.
        partial = (mu[1:, None].astype(np.float64)
                   / n[:, None] ** (1.0 + lam[None, :])).sum(axis=0)
        exact = multipliers[degree][positive]
        errors = np.abs(partial - exact)
        bounds = cutoff ** (-lam) / lam
        heat_errors.append(float(np.max(errors)) if errors.size else 0.0)
        tail_bounds.append(float(np.max(bounds)) if bounds.size else 0.0)
        for value in sorted(set(np.rint(lam).astype(int).tolist())):
            multiplier_table[str(value)] = float(
                1.0 / riemann_zeta(1.0 + value, 1.0)
            )

    return {
        "audit": "Q6_MOBIUS_ZETA_HEAT_2_SKELETON",
        "dimensions": [64, 192, 240],
        "d1_d0_max_abs_exact_integer": d1d0_exact,
        "spectrum_by_degree": [
            {str(k): v for k, v in spectrum.items()} for spectrum in spectra
        ],
        "harmonic_kernel_dimensions": [
            int(spectrum.get(0, 0)) for spectrum in spectra
        ],
        "zeta_multipliers_1_over_zeta_1_plus_lambda": multiplier_table,
        "scale_translation_bridge": {
            "definition": "V_m f(x)=f(x/m); V_m x^lambda=m^(-lambda)x^lambda",
            "continuous_scale_semigroup": "H_r=exp(-(log r) Delta), H_r H_s=H_(rs)",
            "mobius_multiplier_formula": "sum_{m>=1} mu(m)/m^(1+lambda)=1/zeta(1+lambda), lambda>0",
            "cutoff_10000_max_abs_error_on_q6_positive_spectrum": max(
                abs(scale_translation_mobius_multiplier(float(lam), 10000)
                    - 1.0 / riemann_zeta(1.0 + float(lam), 1.0))
                for lam in (2, 4, 6, 8, 10, 12)
            ),
            "root_dilation_is_distinct": True,
        },
        "chain_map_operator_norm_residuals": {
            "D0_G0_minus_G1_D0": chain0,
            "D1_G1_minus_G2_D1": chain1,
        },
        "mobius_heat_series": {
            "cutoff": cutoff,
            "max_abs_error_by_degree": heat_errors,
            "max_integral_tail_bound_by_degree": tail_bounds,
            "all_errors_below_bound_plus_1e-10": bool(all(
                err <= bound + 1e-10
                for err, bound in zip(heat_errors, tail_bounds)
            )),
        },
        "epistemic_status": {
            "exact_input": [
                "integer Q6 D0 and D1 incidence matrices",
                "D1 D0 = 0 over the integers",
                "degree-wise integer spectra listed in EXPECTED are independently checked numerically against the incidence matrices",
            ],
            "numerically_checked_when_run": [
                "spectral functional-calculus chain-map residuals",
                "Möbius heat partial sums against reciprocal-zeta multipliers",
            ],
            "model_scope": [
                "stored Q6 square 2-skeleton C0 -> C1 -> C2",
                "standard Euclidean cochain inner products",
                "no C3 incidence matrix is supplied to this model",
                "degree-2 harmonic dimension 111 belongs to this truncated 2-skeleton; it is not the cohomology of the fully filled six-cube",
            ],
            "not_claimed": [
                "a canonical identification of Q6 incidence with real scale dilation",
                "a prime-counting formula from the Q6 operator",
                "a physical coupling or fine-structure prediction",
            ],
        },
    }


if __name__ == "__main__":
    print(json.dumps(audit_q6_mobius_zeta_heat(), indent=2))

#!/usr/bin/env python3
"""Exact divisor-poset inversion coefficients for the Q6 scale semigroup.

The scalar Dirichlet kernels a(n)=1/n and b(n)=mu(n)/n are inverse
under divisor convolution. If H_n=n^{-Delta} is a multiplicative
representation, the operator-valued kernels a(n)H_n and b(n)H_n are
therefore inverse as well. The arithmetic Mobius function remains
external input; this module does not claim that Q6 discovers primes.
"""
from __future__ import annotations

from fractions import Fraction
from math import isqrt

def mobius_sieve(n: int) -> list[int]:
    """Exact Mobius values mu(1),...,mu(n)."""
    if n < 1:
        raise ValueError("n must be >= 1")
    mu = [1] * (n + 1)
    prime = [True] * (n + 1)
    prime[0] = False
    prime[1] = False
    for p in range(2, isqrt(n) + 1):
        if prime[p]:
            for multiple in range(p * p, n + 1, p):
                prime[multiple] = False
    for p in range(2, n + 1):
        if prime[p]:
            for multiple in range(p, n + 1, p):
                mu[multiple] *= -1
            for multiple in range(p * p, n + 1, p * p):
                mu[multiple] = 0
    return mu[1:]

def weighted_divisor_convolution(n: int) -> Fraction:
    """(a*b)(n), a(d)=1/d and b(d)=mu(d)/d, exactly."""
    if n < 1:
        raise ValueError("n must be >= 1")
    mu = mobius_sieve(n)
    total = Fraction(0, 1)
    for d in range(1, n + 1):
        if n % d == 0:
            total += Fraction(1, d) * Fraction(mu[n // d - 1], n // d)
    return total

def audit_divisor_incidence_inversion(cutoff: int = 256) -> dict:
    """Verify the finite coefficient identities exactly with Fractions."""
    if cutoff < 1:
        raise ValueError("cutoff must be >= 1")
    coefficients = [weighted_divisor_convolution(n) for n in range(1, cutoff + 1)]
    expected = [Fraction(1, 1)] + [Fraction(0, 1)] * (cutoff - 1)
    return {
        "audit": "Q6_DIVISOR_INCIDENCE_MOBIUS_INVERSION",
        "cutoff": cutoff,
        "coefficient_identity_exact": coefficients == expected,
        "nonzero_coefficients": {str(i + 1): str(value) for i, value in enumerate(coefficients) if value},
        "kernel_definitions": {
            "forward": "A_n = n^(-1) H_n",
            "inverse": "B_n = mu(n) n^(-1) H_n",
            "representation": "H_d H_e = H_(de), H_1 = I",
        },
        "operator_convolution_identity": "sum_{d|n} A_d B_(n/d) = n^(-1) H_n sum_{q|n} mu(q) = delta_(n,1) I",
        "epistemic_status": {
            "exact": ["scalar divisor-convolution coefficients, checked with rational arithmetic", "operator-valued inverse follows algebraically from H_d H_e = H_(de)"],
            "external_arithmetic_input": ["the divisibility poset on positive integers", "the classical Mobius function mu", "the integer-scale labels n"],
            "not_claimed": ["Q6 incidence matrices generate or determine prime numbers", "the finite Q6 automorphism group encodes all integer scales", "a prime-counting formula follows from this inversion"],
        },
    }

if __name__ == "__main__":
    import json
    print(json.dumps(audit_divisor_incidence_inversion(), indent=2))

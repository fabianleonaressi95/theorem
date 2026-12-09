#!/usr/bin/env python3
"""Exact rational Gram audit for Liouvillian deformations of Ramanujan sums."""
from __future__ import annotations
from fractions import Fraction
from math import gcd

Q_MAX = 12
Q6_POSITIVE_SPECTRUM = (2, 4, 6, 8, 10, 12)

def mobius(n: int) -> int:
    if n < 1:
        raise ValueError("n must be positive")
    if n == 1:
        return 1
    x, p, parity = n, 2, 0
    while p * p <= x:
        if x % p == 0:
            x //= p
            parity += 1
            if x % p == 0:
                return 0
            while x % p == 0:
                x //= p
        p += 1
    if x > 1:
        parity += 1
    return -1 if parity % 2 else 1

def divisors(n: int) -> tuple[int, ...]:
    if n < 1:
        raise ValueError("n must be positive")
    return tuple(d for d in range(1, n + 1) if n % d == 0)

def liouvillian_ramanujan_coefficient(q: int, d: int, lam: int) -> Fraction:
    if q < 1 or d < 1 or q % d or lam < 0:
        raise ValueError("require q>=1, d|q, and integer lambda>=0")
    return Fraction(mobius(q // d), 1) * Fraction(d, 1) ** (1 - lam)

def liouvillian_ramanujan_mean(q: int, lam: int) -> Fraction:
    return sum((liouvillian_ramanujan_coefficient(q, d, lam) / d
                for d in divisors(q)), Fraction(0, 1))

def liouvillian_ramanujan_gram(r: int, s: int, lam: int) -> Fraction:
    return sum((
        liouvillian_ramanujan_coefficient(r, d, lam)
        * liouvillian_ramanujan_coefficient(s, e, lam)
        / ((d * e) // gcd(d, e))
        for d in divisors(r) for e in divisors(s)
    ), Fraction(0, 1))

def centered_gram(r: int, s: int, lam: int) -> Fraction:
    return (liouvillian_ramanujan_gram(r, s, lam)
            - liouvillian_ramanujan_mean(r, lam)
            * liouvillian_ramanujan_mean(s, lam))

def euler_phi(n: int) -> int:
    return sum(1 for k in range(1, n + 1) if gcd(k, n) == 1)

def _max_off_diagonal(matrix: list[list[Fraction]]) -> dict:
    qmax = len(matrix)
    candidates = [(abs(matrix[i][j]), i + 1, j + 1, matrix[i][j])
                  for i in range(qmax) for j in range(qmax) if i != j]
    magnitude, r, s, value = max(candidates)
    return {"magnitude": str(magnitude), "indices": [r, s],
            "signed_value": str(value)}

def audit_liouvillian_ramanujan_gram(q_max: int = Q_MAX) -> dict:
    if q_max < 4:
        raise ValueError("q_max must be at least 4 for the q=2,q=4 witness")
    by_lambda = {}
    for lam in (0,) + Q6_POSITIVE_SPECTRUM:
        raw = [[liouvillian_ramanujan_gram(r, s, lam)
                for s in range(1, q_max + 1)]
               for r in range(1, q_max + 1)]
        centered = [[centered_gram(r, s, lam)
                     for s in range(1, q_max + 1)]
                    for r in range(1, q_max + 1)]
        classical_identity = None
        if lam == 0:
            classical_identity = all(
                raw[r - 1][s - 1] == (euler_phi(r) if r == s else 0)
                for r in range(1, q_max + 1)
                for s in range(1, q_max + 1))
        t = Fraction(2, 1) ** (1 - lam)
        witness = centered_gram(2, 4, lam)
        by_lambda[str(lam)] = {
            "mean_q2": str(liouvillian_ramanujan_mean(2, lam)),
            "mean_q4": str(liouvillian_ramanujan_mean(4, lam)),
            "raw_gram_q2_q4": str(liouvillian_ramanujan_gram(2, 4, lam)),
            "centered_gram_q2_q4": str(witness),
            "closed_form_centered_gram_q2_q4": str(t * t * (t - 2) / 8),
            "centered_witness_nonzero": witness != 0,
            "raw_gram_max_off_diagonal": _max_off_diagonal(raw),
            "centered_gram_max_off_diagonal": _max_off_diagonal(centered),
            "classical_ramanujan_orthogonality_exact": classical_identity,
        }
    return {
        "audit": "Q6_LIOUVILLIAN_RAMANUJAN_EXACT_GRAM",
        "q_range": [1, q_max],
        "q6_positive_hodge_eigenvalues": list(Q6_POSITIVE_SPECTRUM),
        "definition": "c_q^(lambda)(n)=sum_{d|q,d|n} mu(q/d) d^(1-lambda)",
        "mean_formula": "M(c_q^(lambda))=sum_{d|q} mu(q/d)d^(-lambda)",
        "gram_formula": "M(c_r^(lambda)c_s^(lambda))=sum_{d|r,e|s} mu(r/d)mu(s/e)d^(1-lambda)e^(1-lambda)/lcm(d,e)",
        "exact_periodic_mean_method": "M(1_{d|n}1_{e|n})=1/lcm(d,e)",
        "results_by_eigenvalue": by_lambda,
        "theorem_witness": {
            "pair": [2, 4], "t": "2^(1-lambda)",
            "identity": "centered Gram(2,4)=t^2(t-2)/8",
            "consequence": "zero at lambda=0 and strictly negative for every lambda>0",
        },
        "epistemic_status": {
            "exact": [
                "all reported means and Gram entries use Fraction arithmetic",
                "classical Ramanujan Gram identity holds for all tested pairs at lambda=0",
                "centered q=2,q=4 Gram entry is nonzero for every positive integer lambda",
            ],
            "scope": [
                "q truncated to 1..q_max",
                "lambda values are positive eigenvalues of the stored Q6 square 2-skeleton",
                "this arithmetic deformation is indexed by Hodge eigenvalues; Q6 is not claimed to generate mu",
            ],
            "not_claimed": [
                "orthogonality of the deformed family",
                "a canonical weighted inner product restoring orthogonality",
                "a prime-counting theorem or physical prediction",
            ],
        },
    }

if __name__ == "__main__":
    import json
    print(json.dumps(audit_liouvillian_ramanujan_gram(), indent=2))

"""Finite-volume radial operator on Fibonacci concentric spherical crowns.

Three-dimensional spherical model; the finite radii are Fibonacci multiples.
The golden ratio enters only as the limit of successive radius ratios.
This is a mathematical benchmark, not Pellis's identified physical operator.
"""
from __future__ import annotations
import argparse
import json
import math
from typing import Any

PI = math.pi
PHI = (1.0 + math.sqrt(5.0)) / 2.0


def fibonacci_radii(count: int, scale: float = 1.0) -> list[float]:
    """Boundaries [0, a, 2a, 3a, 5a, ...] for count crowns."""
    if count < 1:
        raise ValueError("count must be at least one")
    if not math.isfinite(scale) or scale <= 0:
        raise ValueError("scale must be finite and positive")
    fib = [1, 2]
    while len(fib) < count:
        fib.append(fib[-1] + fib[-2])
    return [0.0] + [scale * value for value in fib[:count]]


def build_operator(count: int, scale: float = 1.0) -> dict[str, Any]:
    """Build K u = lambda M u with zero-flux endpoint conditions.

    Unknowns lie at arithmetic crown midpoints. M contains exact spherical
    crown volumes. Between midpoint spheres rho_i < rho_(i+1), the 3D radial
    harmonic conductance is 4*pi/(1/rho_i - 1/rho_(i+1)).
    """
    radii = fibonacci_radii(count, scale)
    centers = [(radii[i] + radii[i + 1]) / 2.0 for i in range(count)]
    volumes = [
        (4.0 * PI / 3.0) * (radii[i + 1] ** 3 - radii[i] ** 3)
        for i in range(count)
    ]
    conductances = [
        4.0 * PI / (1.0 / centers[i] - 1.0 / centers[i + 1])
        for i in range(count - 1)
    ]
    stiffness = [[0.0 for _ in range(count)] for _ in range(count)]
    for i, c in enumerate(conductances):
        stiffness[i][i] += c
        stiffness[i + 1][i + 1] += c
        stiffness[i][i + 1] -= c
        stiffness[i + 1][i] -= c
    return {
        "radii": radii, "centers": centers, "volumes": volumes,
        "conductances": conductances, "stiffness": stiffness,
    }


def _jacobi_eigenvalues(matrix: list[list[float]]) -> list[float]:
    """Eigenvalues of a real symmetric matrix using Jacobi rotations."""
    a = [row[:] for row in matrix]
    n = len(a)
    if n == 1:
        return [a[0][0]]
    for _ in range(100 * n * n):
        p, q, largest = 0, 1, 0.0
        for i in range(n):
            for j in range(i + 1, n):
                if abs(a[i][j]) > largest:
                    p, q, largest = i, j, abs(a[i][j])
        if largest < 1e-13:
            break
        apq = a[p][q]
        tau = (a[q][q] - a[p][p]) / (2.0 * apq)
        t = 1.0 if tau == 0.0 else math.copysign(1.0, tau) / (
            abs(tau) + math.sqrt(1.0 + tau * tau)
        )
        c, s = 1.0 / math.sqrt(1.0 + t * t), 0.0
        s = t * c
        a[p][p] -= t * apq
        a[q][q] += t * apq
        a[p][q] = a[q][p] = 0.0
        for k in range(n):
            if k in (p, q):
                continue
            akp, akq = a[k][p], a[k][q]
            a[k][p] = a[p][k] = c * akp - s * akq
            a[k][q] = a[q][k] = s * akp + c * akq
    else:
        raise ArithmeticError("Jacobi eigensolver did not converge")
    return sorted(a[i][i] for i in range(n))


def generalized_eigenvalues(operator: dict[str, Any]) -> list[float]:
    """Mass-scale the generalized problem to a symmetric standard problem."""
    k, volumes = operator["stiffness"], operator["volumes"]
    n = len(volumes)
    scaled = [
        [k[i][j] / math.sqrt(volumes[i] * volumes[j]) for j in range(n)]
        for i in range(n)
    ]
    return _jacobi_eigenvalues(scaled)


def audit(count: int = 8, scale: float = 1.0) -> dict[str, Any]:
    op = build_operator(count, scale)
    fib = [int(round(r / scale)) for r in op["radii"][1:]]
    return {
        "status": "EXACT_GEOMETRY_AND_OPERATOR; NUMERIC_FINITE_SPECTRUM",
        "dimension": 3,
        "count": count,
        "scale": scale,
        "fibonacci_radii": fib,
        "boundaries": op["radii"],
        "crown_thicknesses": [
            op["radii"][i + 1] - op["radii"][i] for i in range(count)
        ],
        "midpoint_radii": op["centers"],
        "crown_volumes": op["volumes"],
        "radial_conductances": op["conductances"],
        "generalized_eigenvalues": generalized_eigenvalues(op),
        "successive_radius_ratios": [
            fib[i + 1] / fib[i] for i in range(len(fib) - 1)
        ],
        "golden_ratio": PHI,
        "limiting_statement": "F_(n+1)/F_n tends to phi; finite ratios are not all phi.",
        "boundary_condition": "zero radial flux at both ends; constant mode has eigenvalue zero",
        "physical_resonance": "OPEN; no physical GSR operator or calibration is inferred",
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--count", type=int, default=8)
    parser.add_argument("--scale", type=float, default=1.0)
    parser.add_argument("--output", type=str)
    args = parser.parse_args()
    rendered = json.dumps(audit(args.count, args.scale), indent=2) + "\n"
    if args.output:
        with open(args.output, "w", encoding="utf-8") as handle:
            handle.write(rendered)
    print(rendered, end="")


if __name__ == "__main__":
    main()

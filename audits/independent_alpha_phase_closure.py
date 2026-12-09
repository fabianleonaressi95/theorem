"""Independent numerical audit of the two-sphere phase-closure reconstruction.

This module deliberately separates:
- the tree-level closure equation, which is independently reproducible;
- the angular-measure choice, which is a modeling assumption;
- higher-order corrections reported in the earlier reconstruction, which are
  transcribed but NOT re-derived here.
No CODATA value is used as an input to the root solver.
"""
from __future__ import annotations

import math


def overlap_ratio(s: float) -> float:
    """Ratio V_sphere / V_lens for the normalized separation s."""
    return 16.0 / ((4.0 + s) * (2.0 - s) ** 2)


def closure_residual(alpha: float, k: float) -> float:
    """Tree-level closure residual for s = 1 - k*alpha."""
    if not (0.0 < alpha < 1.0):
        raise ValueError("alpha must lie in (0, 1)")
    s = 1.0 - k * alpha
    return overlap_ratio(s) - math.pi * math.sqrt(1.0 - alpha * alpha)


def solve_tree_alpha(k: float, lo: float = 1e-4, hi: float = 0.05,
                     tol: float = 1e-15) -> float:
    """Bisection solution of the tree-level closure equation."""
    if k <= 0:
        raise ValueError("k must be positive")
    flo = closure_residual(lo, k)
    fhi = closure_residual(hi, k)
    if flo == 0:
        return lo
    if fhi == 0:
        return hi
    if flo * fhi > 0:
        raise ValueError("root is not bracketed by lo and hi")
    while hi - lo > tol:
        mid = (lo + hi) / 2.0
        fm = closure_residual(mid, k)
        if fm == 0:
            return mid
        if flo * fm <= 0:
            hi, fhi = mid, fm
        else:
            lo, flo = mid, fm
    return (lo + hi) / 2.0


def angular_coefficients() -> dict[str, float]:
    """Two competing angular prescriptions for the first-order coefficient.

    Uniform theta measure dtheta/pi gives k=sqrt(2).
    Isotropic spherical-normal measure (1/2)sin(theta)dtheta gives
    k=pi^2/(4sqrt(2)).
    """
    return {
        "uniform_theta": math.sqrt(2.0),
        "isotropic_sphere": math.pi**2 / (4.0 * math.sqrt(2.0)),
    }


def tree_audit() -> dict[str, float]:
    """Return independently computed inverse-alpha roots for both measures."""
    return {
        name: 1.0 / solve_tree_alpha(k)
        for name, k in angular_coefficients().items()
    }


def reported_corrections(alpha: float) -> tuple[float, float, float, float]:
    """Transcription of the earlier Novais correction ansatz.

    These terms are preserved for provenance only. Their derivation, signs,
    insertion into s, and order-by-order roots require source-level audit.
    """
    d1 = math.sqrt(2.0) * alpha
    d2 = -(math.pi - 1.0) * (alpha / math.pi) ** 2
    c = 0.5 * (1.0 - 1.0 / (math.e * math.pi))
    d3 = -c * (alpha / math.pi) ** 3
    d4 = +c * (alpha / math.pi) ** 4
    return d1, d2, d3, d4


if __name__ == "__main__":
    import json
    print(json.dumps(tree_audit(), indent=2, sort_keys=True))

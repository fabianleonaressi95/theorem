#!/usr/bin/env python3
"""Deterministic 1D Plackett reduction for the five 4D Gaussian face bases.

The orthant probability has an exact one-dimensional integral representation.
scipy.quad values are NUMERIC diagnostics only, not interval enclosures.
"""
from __future__ import annotations
import argparse, csv, itertools, json, math
from pathlib import Path
from typing import Any
import numpy as np
from scipy.integrate import quad


def orthant4_plackett(correlation: np.ndarray, epsabs: float = 2e-13,
                       epsrel: float = 2e-13) -> tuple[float, float]:
    """P(X_i>0 for all i) by Plackett's identity along R(t)=I+t(R-I)."""
    r = np.asarray(correlation, dtype=float)
    if r.shape != (4, 4) or not np.allclose(r, r.T, atol=1e-13):
        raise ValueError("correlation must be a symmetric 4x4 matrix")
    if not np.allclose(np.diag(r), 1.0, atol=1e-13):
        raise ValueError("correlation matrix must have unit diagonal")
    if np.linalg.eigvalsh(r).min() <= 0:
        raise ValueError("correlation matrix must be positive definite")
    pairs = list(itertools.combinations(range(4), 2))

    def integrand(t: float) -> float:
        rt = np.eye(4) + t * (r - np.eye(4))
        total = 0.0
        for i, j in pairs:
            delta = r[i, j]
            if delta == 0.0:
                continue
            rest = [k for k in range(4) if k not in (i, j)]
            pair = rt[np.ix_([i, j], [i, j])]
            cross = rt[np.ix_(rest, [i, j])]
            cond = rt[np.ix_(rest, rest)] - cross @ np.linalg.solve(pair, cross.T)
            rho_cond = cond[0, 1] / math.sqrt(cond[0, 0] * cond[1, 1])
            rho_pair = rt[i, j]
            density_at_zero = 1.0 / (2.0 * math.pi * math.sqrt(1.0 - rho_pair*rho_pair))
            conditional_orthant = 0.25 + math.asin(max(-1.0, min(1.0, rho_cond))) / (2.0 * math.pi)
            total += delta * density_at_zero * conditional_orthant
        return total

    value, error = quad(integrand, 0.0, 1.0, epsabs=epsabs, epsrel=epsrel, limit=300)
    return 1.0 / 16.0 + value, error


def precision_matrix() -> np.ndarray:
    return np.array([[min(i, j) - i*j/6.0 for j in range(1, 6)]
                     for i in range(1, 6)], dtype=float)


def compute() -> tuple[list[dict[str, Any]], dict[str, Any]]:
    c5 = precision_matrix()
    rows = []
    for subset in itertools.combinations(range(5), 4):
        c = c5[np.ix_(subset, subset)]
        cov = np.linalg.inv(c)
        sd = np.sqrt(np.diag(cov))
        corr = cov / np.outer(sd, sd)
        prob, err = orthant4_plackett(corr)
        prefactor = (2.0*math.pi)**2 / math.sqrt(float(np.linalg.det(c)))
        rows.append({
            "subset_1_based": ",".join(str(i+1) for i in subset),
            "dimension": 4,
            "orthant_probability": prob,
            "orthant_quadrature_error_estimate": err,
            "base_integral": prefactor*prob,
            "base_integral_quadrature_error_estimate": prefactor*err,
            "status": "NUMERIC_1D_PLACKETT",
        })
    summary = {
        "method": "Plackett path R(t)=I+t(R-I), reducing 4D orthant probability to a 1D integral",
        "face_count": len(rows),
        "quadrature": "scipy.integrate.quad",
        "interval_certified": False,
        "status": "EXACT_1D_REPRESENTATION_NUMERIC_QUADRATURE",
        "reflection_symmetry": "i -> 6-i",
        "distinct_symmetry_representatives": 3,
    }
    return rows, summary


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--json", type=Path, default=Path("data/q6_ahk_d5_face_base_integrals_plackett.json"))
    parser.add_argument("--csv", type=Path, default=Path("data/q6_ahk_d5_face_base_integrals_plackett.csv"))
    args = parser.parse_args()
    rows, summary = compute()
    args.json.parent.mkdir(parents=True, exist_ok=True)
    args.csv.parent.mkdir(parents=True, exist_ok=True)
    args.json.write_text(json.dumps({"summary": summary, "faces": rows}, indent=2, sort_keys=True)+"\n")
    with args.csv.open("w", newline="") as f:
        w=csv.DictWriter(f, fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()

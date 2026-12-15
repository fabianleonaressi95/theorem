"""Reproducible ten-shell golden GSR / classical Green–Kubo kernel.

Scalar-monopole harmonic-bath model. Physical parameters are explicit inputs.
"""
from __future__ import annotations
import argparse
import json
import math
from typing import Iterable

import numpy as np
from scipy.integrate import quad, quad_vec

PHI = (1.0 + math.sqrt(5.0)) / 2.0
N_SHELLS = 10


def shell_geometry(R0: float = 1.0, n_shells: int = N_SHELLS):
    if R0 <= 0 or n_shells < 1:
        raise ValueError("R0 and n_shells must be positive")
    n = np.arange(n_shells, dtype=float)
    outer = R0 * PHI ** (-n)
    inner = outer / PHI
    thickness = outer - inner
    p = math.pi / thickness
    return outer, inner, thickness, p


def form_factor(k: float, R0: float = 1.0, n_shells: int = N_SHELLS):
    """Analytic F_n(k), including stable limits at k=0 and k=p_n."""
    if k < 0:
        raise ValueError("k must be nonnegative")
    outer, inner, d, p = shell_geometry(R0, n_shells)
    pref = np.sqrt(8.0 * math.pi / d)
    out = np.empty(n_shells, dtype=float)
    for n in range(n_shells):
        scale = max(1.0, p[n], k)
        if k <= 1e-7 * scale:
            out[n] = pref[n] * (outer[n] + inner[n]) / p[n]
        elif abs(k - p[n]) <= 1e-7 * scale:
            out[n] = pref[n] * d[n] * math.cos(p[n] * inner[n]) / (2.0 * p[n])
        else:
            out[n] = (pref[n] * p[n]
                      * (math.sin(k * outer[n]) + math.sin(k * inner[n]))
                      / (k * (p[n] ** 2 - k ** 2)))
    return out


def form_factor_quad(k: float, R0: float = 1.0, n_shells: int = N_SHELLS):
    """Independent direct radial quadrature for validation."""
    outer, inner, d, p = shell_geometry(R0, n_shells)
    result = np.empty(n_shells, dtype=float)
    for n in range(n_shells):
        def integrand(r):
            if k == 0.0:
                return r * math.sin(p[n] * (r - inner[n]))
            return (math.sin(p[n] * (r - inner[n]))
                    * math.sin(k * r) / k)
        integral = quad(integrand, inner[n], outer[n],
                        epsabs=1e-12, epsrel=1e-12)[0]
        result[n] = math.sqrt(8.0 * math.pi / d[n]) * integral
    return result


def spectral_density(nu: float, R0: float, c: float,
                     gamma: float, cutoff: float,
                     n_shells: int = N_SHELLS):
    """J_nm(nu)=gamma*nu*exp(-nu/cutoff)*F_n*F_m."""
    if nu < 0 or c <= 0 or cutoff <= 0 or gamma < 0:
        raise ValueError("Require nu>=0, c>0, cutoff>0, gamma>=0")
    f = form_factor(nu / c, R0, n_shells)
    return gamma * nu * math.exp(-nu / cutoff) * np.outer(f, f)


def memory_kernel(t: float, R0: float, c: float, gamma: float,
                  cutoff: float, n_shells: int = N_SHELLS,
                  epsabs: float = 1e-9, epsrel: float = 1e-8):
    """Compute Gamma_nm(t) by vector-valued quadrature on [0,infinity)."""
    if t < 0:
        raise ValueError("t must be nonnegative for the even equilibrium kernel")
    if c <= 0 or cutoff <= 0 or gamma < 0:
        raise ValueError("Require c>0, cutoff>0, gamma>=0")

    def integrand(nu):
        f = form_factor(nu / c, R0, n_shells)
        return math.exp(-nu / cutoff) * math.cos(nu * t) * np.outer(f, f)

    value, _error = quad_vec(integrand, 0.0, np.inf,
                             epsabs=epsabs, epsrel=epsrel)
    return (2.0 * gamma / math.pi) * value


def kernel_grid(times: Iterable[float], **parameters):
    return np.stack([memory_kernel(float(t), **parameters) for t in times])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--R0", type=float, default=1.0,
                        help="outer radius scale (1 is dimensionless benchmark)")
    parser.add_argument("--c", type=float, default=1.0,
                        help="field propagation speed (1 is dimensionless benchmark)")
    parser.add_argument("--gamma", type=float, default=1.0,
                        help="bath coupling (1 is dimensionless benchmark)")
    parser.add_argument("--cutoff", type=float, default=1.0,
                        help="Ohmic exponential cutoff (1 is dimensionless benchmark)")
    parser.add_argument("--time", type=float, default=0.0)
    parser.add_argument("--shells", type=int, default=N_SHELLS)
    args = parser.parse_args()
    outer, inner, thickness, p = shell_geometry(args.R0, args.shells)
    G = memory_kernel(args.time, args.R0, args.c, args.gamma,
                      args.cutoff, args.shells)
    print(json.dumps({
        "status": "dimensionless benchmark unless inputs are physically calibrated",
        "phi": PHI, "outer_radii": outer.tolist(),
        "inner_radii": inner.tolist(), "thicknesses": thickness.tolist(),
        "radial_wavenumbers": p.tolist(), "Gamma_t": G.tolist(),
        "Gamma_symmetric": bool(np.allclose(G, G.T)),
        "parameters": vars(args),
    }, indent=2))


if __name__ == "__main__":
    main()

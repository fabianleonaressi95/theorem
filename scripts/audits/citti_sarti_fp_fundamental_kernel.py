#!/usr/bin/env python3
"""Finite-difference fundamental-solution audit for the Citti-Sarti V1 operator.

Solves the forward Kolmogorov equation associated with
    FP = X1 + X2^2,
    X1 = cos(theta) d_x + sin(theta) d_y,
    X2 = d_theta,
using upwind spatial advection and centered periodic angular diffusion.

This is a finite-time transition density on a bounded computational box,
not an exact closed-form Green function. The box is large enough for the
reported finite-time experiment; mass/positivity and resolution diagnostics
are reported explicitly.
"""
from __future__ import annotations

import argparse
import json
import numpy as np


def solve_kernel(nx: int = 25, ny: int = 25, ntheta: int = 24,
                 dt: float = 0.002, steps: int = 60,
                 half_width: float = 2.0) -> dict:
    x = np.linspace(-half_width, half_width, nx)
    y = np.linspace(-half_width, half_width, ny)
    theta = np.arange(ntheta) * (2.0 * np.pi / ntheta)
    dx, dy = x[1]-x[0], y[1]-y[0]
    dtheta = 2.0*np.pi/ntheta
    X, Y, TH = np.meshgrid(x, y, theta, indexing="ij")
    c, s = np.cos(TH), np.sin(TH)

    # Narrow normalized discrete approximation to a delta at (0,0,0).
    sigma_xy = 1.15 * min(dx, dy)
    angular_distance = np.minimum(theta, 2*np.pi-theta)
    p = np.exp(-(X**2+Y**2)/(2*sigma_xy**2)
               - angular_distance[None,None,:]**2/(2*(1.15*dtheta)**2))
    p /= p.sum() * dx * dy * dtheta

    for _ in range(steps):
        # Conservative first-order upwind flux divergence in x and y.
        fx = c * p
        fy = s * p
        dfx = np.where(c >= 0,
                       (fx - np.roll(fx, 1, axis=0))/dx,
                       (np.roll(fx, -1, axis=0) - fx)/dx)
        dfy = np.where(s >= 0,
                       (fy - np.roll(fy, 1, axis=1))/dy,
                       (np.roll(fy, -1, axis=1) - fy)/dy)
        # Periodic angular diffusion.
        d2theta = (np.roll(p, -1, axis=2) - 2*p
                   + np.roll(p, 1, axis=2)) / dtheta**2
        p = p + dt * (-dfx - dfy + d2theta)

    mass = float(p.sum() * dx * dy * dtheta)
    return {
        "density": p,
        "x": x, "y": y, "theta": theta,
        "mass": mass,
        "minimum_density": float(p.min()),
        "maximum_density": float(p.max()),
        "time": dt*steps,
        "grid": [nx, ny, ntheta],
        "spacing": [float(dx), float(dy), float(dtheta)],
        "boundary_mass_fraction": float(
            (p[0,:,:].sum()+p[-1,:,:].sum()+p[:,0,:].sum()+p[:,-1,:].sum())
            / max(p.sum(), 1e-300)),
    }


def audit() -> dict:
    coarse = solve_kernel(21, 21, 20, dt=0.0015, steps=60)
    fine = solve_kernel(29, 29, 28, dt=0.001, steps=90)
    # Compare low-order moments, which are less sensitive than pointwise
    # densities to different grid spacings and delta regularizations.
    def moments(sol):
        p = sol["density"]
        x, y, th = sol["x"], sol["y"], sol["theta"]
        dx, dy, dth = sol["spacing"]
        w = p*dx*dy*dth
        xx, yy, tt = np.meshgrid(x, y, th, indexing="ij")
        return np.array([w.sum(), (w*xx).sum(), (w*yy).sum(),
                         (w*np.cos(tt)).sum(), (w*np.sin(tt)).sum(),
                         (w*(xx**2+yy**2)).sum()])
    mc, mf = moments(coarse), moments(fine)
    return {
        "operator": "FP = X1 + X2^2",
        "interpretation": "finite-time transition density; not exact Green function",
        "coarse": {k:v for k,v in coarse.items() if k != "density"},
        "fine": {k:v for k,v in fine.items() if k != "density"},
        "coarse_moments": mc.tolist(),
        "fine_moments": mf.tolist(),
        "moment_difference_l2": float(np.linalg.norm(mc-mf)),
        "positivity": bool(coarse["minimum_density"] >= -1e-12
                           and fine["minimum_density"] >= -1e-12),
        "mass_error_max": float(max(abs(coarse["mass"]-1),
                                    abs(fine["mass"]-1))),
        "boundary_fraction_max": float(max(coarse["boundary_mass_fraction"],
                                           fine["boundary_mass_fraction"])),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args()
    result = audit()
    print(json.dumps(result, indent=2) if args.json else result)


if __name__ == "__main__":
    main()

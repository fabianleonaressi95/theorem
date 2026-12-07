#!/usr/bin/env python3
"""Throat-flux audit for the PSU hourglass field.

Question: does the PSU vector field carry a Dirac-quantized flux
through surfaces enclosing the equatorial throat (the candidate
monopole/gauge-transition locus)?

Method: Monte-Carlo flux of V = V^c+V^r + frame-dragging through
  - spheres |x|=R centred at origin
  - equatorial discs z=0, radius R
  - lateral cylinder rho=rho0, |z|<=H/2
for several sizes and lattice seeds.

Expected honest outcome: flux is CONTINUOUS and geometry-dependent,
not quantized in units of 2 pi -- the model field is not a compact
gauge field and the throat carries no topological charge.  This
certifies what is missing for the Dirac-monopole interpretation:
a transition function chi on the equatorial overlap with
int F = 2 pi n, or PSU sources arranged to produce it.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from scripts.psu_hourglass_vector_field import (
    psu_lattice, sector_fields, frame_dragging)


def make_field(n_lobe=32, seed=7, Omega0=1.5):
    lat = psu_lattice(n_per_lobe=n_lobe, seed=seed)

    def V(x):
        x = np.atleast_2d(x)
        return (sector_fields(x, lat, strength=0.05, screen=0.8,
                              chunk=512)[0]
                + frame_dragging(x, Omega0=Omega0, r0=0.35,
                                 width=0.3))
    return V


def flux_sphere(V, R, n=6000, rng=None):
    rng = rng or np.random.default_rng(0)
    z = 1 - 2 * rng.random(n)
    ph = rng.random(n) * 2 * np.pi
    rr = np.sqrt(1 - z * z)
    pts = np.stack([R * rr * np.cos(ph), R * rr * np.sin(ph),
                    R * z], axis=1)
    Vv = V(pts)
    return float(np.mean(np.sum(Vv * pts / R, axis=1))
                 * 4 * np.pi * R * R)


def flux_disc(V, z0, R, n=6000, rng=None):
    rng = rng or np.random.default_rng(0)
    rr = R * np.sqrt(rng.random(n))
    ph = rng.random(n) * 2 * np.pi
    pts = np.stack([rr * np.cos(ph), rr * np.sin(ph),
                    np.full(n, z0)], axis=1)
    return float(np.mean(V(pts)[:, 2]) * np.pi * R * R)


def flux_cylinder(V, rho0, H, n=6000, rng=None):
    rng = rng or np.random.default_rng(0)
    z = (rng.random(n) - 0.5) * H
    ph = rng.random(n) * 2 * np.pi
    pts = np.stack([rho0 * np.cos(ph), rho0 * np.sin(ph), z],
                   axis=1)
    Vv = V(pts)
    return float(np.mean(Vv[:, 0] * np.cos(ph) + Vv[:, 1] * np.sin(ph))
                 * 2 * np.pi * rho0 * H)


def run(n_lobe=32, seed=7):
    V = make_field(n_lobe=n_lobe, seed=seed)
    rng = np.random.default_rng(12345)
    out = {"n_lobe": n_lobe, "seed": seed, "two_pi": 2 * np.pi,
           "sphere_flux": {}, "disc_flux_z0": {},
           "cylinder_flux": {}}
    for R in (0.3, 0.5, 0.8, 1.2, 2.0):
        out["sphere_flux"][str(R)] = flux_sphere(V, R, rng=rng)
    for R in (0.5, 1.0, 2.0, 3.0):
        out["disc_flux_z0"][str(R)] = flux_disc(V, 0.0, R, rng=rng)
    out["cylinder_flux"]["rho0.5_H1.5"] = flux_cylinder(V, 0.5, 1.5,
                                                     rng=rng)
    vals = list(out["sphere_flux"].values())
    out["flux_is_quantized_2pi"] = bool(
        all(abs(abs(v) / (2 * np.pi) - round(abs(v) / (2 * np.pi)))
            < 0.05 for v in vals if abs(v) > 0.2))
    out["verdict"] = (
        "flux continuous and geometry-dependent; no Dirac quantization"
        if not out["flux_is_quantized_2pi"] else
        "flux approximately quantized -- investigate")
    return out


if __name__ == "__main__":
    import json
    print(json.dumps(run(), indent=2))

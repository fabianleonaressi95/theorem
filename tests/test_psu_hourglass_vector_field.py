#!/usr/bin/env python3
"""Sanity tests for the PSU hourglass vector-field model.

These are MODEL tests: they certify that the ansatz is internally
consistent (symmetries, sector bookkeeping, finite fields), not that
the field is physically correct.
"""
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from scripts.psu_hourglass_vector_field import (
    hourglass_radius, psu_lattice, psu_field, sector_fields,
    frame_dragging, fibonacci_sphere,
)


def test_hourglass_symmetry():
    z = np.linspace(-1, 1, 21)
    r = hourglass_radius(z, r_e=0.35, r_p=1.0, L=1.0, p=2.0)
    assert np.allclose(r, hourglass_radius(-z, r_e=0.35, r_p=1.0,
                                           L=1.0, p=2.0))
    # equator is the minimum
    assert r[np.argmin(np.abs(z))] <= r.min() + 1e-12


def test_lattice_bookkeeping():
    lat = psu_lattice(n_per_lobe=32, seed=0)
    assert len(lat["X"]) == 64
    assert lat["sector"].sum() == 0          # 32 PSU + 32 Anti-Twin
    assert np.allclose(np.linalg.norm(lat["D"], axis=1), 1.0)
    # northern lobe has z>0, southern z<0
    assert np.all(lat["X"][lat["sector"] > 0, 2] > 0)
    assert np.all(lat["X"][lat["sector"] < 0, 2] < 0)


def test_sector_decomposition():
    lat = psu_lattice(n_per_lobe=16, seed=2)
    x = np.array([[0.0, 0.0, 0.0], [0.5, 0.2, 0.7]])
    Vp, Vm, Vc, Vr = sector_fields(x, lat, strength=0.01, screen=0.8)
    # g^+ = Vc + Vr, g^- = Vc - Vr  must reconstruct Vp, Vm
    assert np.allclose(Vc + Vr, Vp, atol=1e-12)
    assert np.allclose(Vc - Vr, Vm, atol=1e-12)


def test_frame_dragging_axisymmetry():
    Om_pts = frame_dragging(np.array([[1.0, 0.0, 0.0],
                                      [0.0, 1.0, 0.0]]),
                            Omega0=2.0, r0=0.35, width=0.3)
    # same radius -> same magnitude, azimuthal direction
    n1 = np.linalg.norm(Om_pts[0]); n2 = np.linalg.norm(Om_pts[1])
    assert abs(n1 - n2) < 1e-12
    assert abs(Om_pts[0][2]) < 1e-15 and abs(Om_pts[1][2]) < 1e-15


def test_field_finite_on_surface():
    lat = psu_lattice(n_per_lobe=16, seed=3)
    X = np.array([[1.0, 0.0, 0.2], [0.0, 1.0, -0.4]])
    V = psu_field(X, lat, strength=0.01, screen=0.8)
    assert np.all(np.isfinite(V))
    assert np.all(np.linalg.norm(V, axis=1) < 1e6)


def test_fibonacci_sphere_uniform():
    P = fibonacci_sphere(256)
    assert P.shape == (256, 3)
    assert np.allclose(np.linalg.norm(P, axis=1), 1.0, atol=1e-12)

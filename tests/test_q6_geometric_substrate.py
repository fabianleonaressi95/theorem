from __future__ import annotations

import numpy as np
import pytest

from src.q6_geometric_substrate import (
    audit_q6_geometric_substrate,
    build_q6_geometric_substrate,
    gauge_transform_q6,
    q6_maxwell_operator_on_substrate,
    q6_substrate_energy,
    substrate_constitutive_weights,
    substrate_force,
)


def test_geometry_derived_scalar_mass_and_stiffness():
    d = build_q6_geometric_substrate()
    assert d["M0"].shape == (64, 64)
    assert d["K0"].shape == (64, 64)
    assert np.array_equal(d["M0"], np.eye(64))
    assert np.array_equal(d["K0"], d["K0"].T)
    ev = np.linalg.eigvalsh(d["K0"])
    assert ev[0] > -1e-10
    assert np.sum(ev < 1e-9) == 1
    assert np.linalg.matrix_rank(d["D0"].astype(float)) == 63
    assert np.allclose(d["K0"] @ np.ones(64), 0.0, atol=1e-12)


def test_face_average_and_positive_constitutive_weights():
    d = build_q6_geometric_substrate()
    assert d["P2"].shape == (240, 64)
    assert np.allclose(d["P2"].sum(axis=1), 1.0)
    phi = np.linspace(-0.2, 0.2, 64)
    z = substrate_constitutive_weights(phi, d["P2"], 0.7)
    assert z.shape == (240,)
    assert np.all(z > 0.0)
    with pytest.raises(ValueError):
        substrate_constitutive_weights(np.zeros(63), d["P2"], 0.1)


def test_coupled_maxwell_operator_is_symmetric_psd_and_gauge_null():
    d = build_q6_geometric_substrate()
    rng = np.random.default_rng(20261204)
    phi = rng.normal(size=64)
    K = q6_maxwell_operator_on_substrate(phi, d, coupling=0.4)
    assert K.shape == (192, 192)
    assert np.allclose(K, K.T, atol=1e-12)
    assert np.linalg.eigvalsh(K)[0] > -1e-9
    assert np.allclose(K @ d["D0"], 0.0, atol=1e-10)


def test_full_coupled_energy_is_gauge_invariant_for_fixed_substrate():
    d = build_q6_geometric_substrate()
    rng = np.random.default_rng(17)
    phi = rng.normal(scale=0.1, size=64)
    A = rng.normal(size=192)
    lam = rng.normal(size=64)
    Ag = gauge_transform_q6(A, lam, d["D0"])
    e0 = q6_substrate_energy(phi, A, d, coupling=0.3)
    e1 = q6_substrate_energy(phi, Ag, d, coupling=0.3)
    assert np.allclose(e0["flux"], e1["flux"], atol=1e-12)
    assert e0["total"] == pytest.approx(e1["total"], rel=1e-10, abs=1e-10)


def test_reciprocal_substrate_force_matches_finite_difference():
    d = build_q6_geometric_substrate()
    rng = np.random.default_rng(23)
    phi = rng.normal(scale=0.1, size=64)
    A = rng.normal(size=192)
    g = 0.25
    analytic = substrate_force(phi, A, d, g)
    direction = rng.normal(size=64)
    eps = 1e-6
    up = q6_substrate_energy(phi + eps*direction, A, d, g)["total"]
    um = q6_substrate_energy(phi - eps*direction, A, d, g)["total"]
    fd = (up-um)/(2*eps)
    assert fd == pytest.approx(float(analytic @ direction), rel=2e-6, abs=2e-7)


def test_zero_coupling_decouples_scalar_and_maxwell_sectors():
    d = build_q6_geometric_substrate()
    phi = np.linspace(-0.3, 0.3, 64)
    A = np.linspace(0.1, 1.0, 192)
    e0 = q6_substrate_energy(phi, A, d, coupling=0.0)
    e1 = q6_substrate_energy(phi, A, d, coupling=0.8)
    assert np.allclose(e0["face_weights"], 1.0)
    assert e0["electromagnetic"] != pytest.approx(e1["electromagnetic"])


def test_deterministic_audit_passes():
    report = audit_q6_geometric_substrate()
    assert report["all_checks_passed"], report["checks"]

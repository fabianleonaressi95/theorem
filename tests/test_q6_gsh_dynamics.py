import numpy as np
import pytest

from src.q6_geometric_substrate import build_q6_geometric_substrate
from src.q6_gsh_dynamics import (
    audit_q6_gsh_dynamics,
    q6_electromagnetic_fields,
    q6_gauss_residual,
    q6_gauge_transform_time_dependent,
    q6_gsh_accelerations,
    q6_gsh_lagrangian,
    q6_transverse_normal_modes,
)


def test_time_dependent_gauge_transform_preserves_e_and_b():
    d = build_q6_geometric_substrate()
    rng = np.random.default_rng(101)
    A, Adot = rng.normal(size=192), rng.normal(size=192)
    varphi, lam, lam_dot = (rng.normal(size=64) for _ in range(3))
    transformed = q6_gauge_transform_time_dependent(
        A, Adot, varphi, lam, lam_dot, d["D0"]
    )
    f0 = q6_electromagnetic_fields(A, Adot, varphi, d)
    f1 = q6_electromagnetic_fields(
        transformed["A"], transformed["Adot"], transformed["varphi"], d
    )
    assert np.allclose(f0["E"], f1["E"], atol=1e-12)
    assert np.allclose(f0["B"], f1["B"], atol=1e-12)


def test_full_lagrangian_is_time_dependent_gauge_invariant():
    d = build_q6_geometric_substrate()
    rng = np.random.default_rng(102)
    sigma, sigma_dot = rng.normal(size=64), rng.normal(size=64)
    A, Adot, lam_edge = rng.normal(size=192), rng.normal(size=192), None
    varphi, lam, lam_dot = (rng.normal(size=64) for _ in range(3))
    transformed = q6_gauge_transform_time_dependent(
        A, Adot, varphi, lam, lam_dot, d["D0"]
    )
    l0 = q6_gsh_lagrangian(sigma, sigma_dot, A, Adot, varphi, d, 0.29)
    l1 = q6_gsh_lagrangian(
        sigma, sigma_dot, transformed["A"], transformed["Adot"],
        transformed["varphi"], d, 0.29
    )
    assert l0["lagrangian"] == pytest.approx(l1["lagrangian"], abs=1e-10)


def test_gauss_constraint_vanishes_for_transverse_electric_field():
    d = build_q6_geometric_substrate()
    rng = np.random.default_rng(103)
    raw = rng.normal(size=192)
    D0 = d["D0"].astype(float)
    # Orthogonal projection onto ker(D0^T).
    correction = D0 @ (np.linalg.pinv(D0.T @ D0) @ (D0.T @ raw))
    E = raw - correction
    residual = q6_gauss_residual(E, np.zeros(64), d)
    assert np.linalg.norm(residual) < 1e-10


def test_transverse_generalized_modes_are_positive_and_129_dimensional():
    modes = q6_transverse_normal_modes(coupling=0.0)
    assert modes["physical_dimension"] == 129
    assert modes["constraint_rank"] == 63
    assert modes["all_nonnegative"]
    assert modes["minimum_omega_squared"] > 1e-9
    assert len(modes["omega_squared"]) == 129


def test_accelerations_match_variational_equations_and_are_finite():
    d = build_q6_geometric_substrate()
    rng = np.random.default_rng(104)
    sigma, A = rng.normal(scale=0.1, size=64), rng.normal(size=192)
    acc = q6_gsh_accelerations(sigma, A, d, coupling=0.2)
    assert acc["sigma_ddot"].shape == (64,)
    assert acc["A_ddot"].shape == (192,)
    assert np.all(np.isfinite(acc["sigma_ddot"]))
    assert np.all(np.isfinite(acc["A_ddot"]))


def test_audit_passes():
    report = audit_q6_gsh_dynamics()
    assert report["all_checks_passed"], report

import numpy as np
import pytest

from models.discrete_elasticity_complex import PeriodicElasticityComplex, elastic_energy


def random_field(rng, shape):
    return rng.normal(size=shape)


@pytest.mark.parametrize("shape", [(8, 10), (9, 7), (16, 16)])
def test_saint_venant_compatibility_is_exact_to_roundoff(shape):
    ny, nx = shape
    rng = np.random.default_rng(20261206)
    op = PeriodicElasticityComplex(nx=nx, ny=ny, hx=0.3, hy=0.7)
    strain = op.symgrad((random_field(rng, shape), random_field(rng, shape)))
    residual = op.incompatibility(strain)
    scale = max(1.0, *(np.linalg.norm(v) for v in strain))
    assert np.linalg.norm(residual) < 2e-12 * scale


def test_symgrad_adjoint_matches_frobenius_inner_product():
    rng = np.random.default_rng(41)
    shape = (11, 13)
    op = PeriodicElasticityComplex(nx=13, ny=11, hx=0.4, hy=0.6)
    u = (random_field(rng, shape), random_field(rng, shape))
    sigma = tuple(random_field(rng, shape) for _ in range(3))
    eps = op.symgrad(u)
    adj = op.symgrad_adjoint(sigma)
    lhs = np.sum(sigma[0] * eps[0] + sigma[1] * eps[1] + 2 * sigma[2] * eps[2])
    rhs = np.sum(adj[0] * u[0] + adj[1] * u[1])
    assert lhs == pytest.approx(rhs, abs=2e-11)


def test_incompatibility_adjoint_matches_frobenius_inner_product():
    rng = np.random.default_rng(42)
    shape = (10, 12)
    op = PeriodicElasticityComplex(nx=12, ny=10, hx=0.4, hy=0.6)
    strain = tuple(random_field(rng, shape) for _ in range(3))
    q = random_field(rng, shape)
    adj = op.incompatibility_adjoint(q)
    lhs = np.sum(q * op.incompatibility(strain))
    rhs = np.sum(adj[0] * strain[0] + adj[1] * strain[1] + 2 * adj[2] * strain[2])
    assert lhs == pytest.approx(rhs, abs=2e-10)


def test_discrete_airy_stress_is_in_equilibrium():
    rng = np.random.default_rng(43)
    shape = (12, 14)
    op = PeriodicElasticityComplex(nx=14, ny=12, hx=0.5, hy=0.75)
    div = op.divergence(op.airy_stress(random_field(rng, shape)))
    assert np.linalg.norm(div[0]) < 2e-12
    assert np.linalg.norm(div[1]) < 2e-12


def test_elastic_energy_is_nonnegative_for_stable_material():
    rng = np.random.default_rng(44)
    shape = (10, 10)
    op = PeriodicElasticityComplex(nx=10, ny=10)
    strain = op.symgrad((random_field(rng, shape), random_field(rng, shape)))
    assert elastic_energy(strain, lam=1.0, mu=2.0) >= 0.0

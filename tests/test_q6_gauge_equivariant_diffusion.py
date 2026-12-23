import numpy as np
import pytest

from src.q6_sheaf_gauge import gauge_transform_cochain, gauge_transform_sheaf
from src.q6_sheaf_vision import Q6BinocularSheaf, q6_edges, rot
from src.q6_gauge_equivariant_diffusion import q6_gauge_equivariant_diffusion_layer


def _curved_sheaf():
    rng = np.random.default_rng(35601)
    return Q6BinocularSheaf({
        (u, v): rot(float(rng.uniform(-1.1, 1.1)))
        for u, v, _axis in q6_edges()
    })


def _orthogonal_vertex_gauges():
    rng = np.random.default_rng(35602)
    return {v: rot(float(rng.uniform(-np.pi, np.pi))) for v in range(64)}


def test_nonlinear_diffusion_layer_is_gauge_equivariant():
    sheaf = _curved_sheaf()
    gauges = _orthogonal_vertex_gauges()
    transformed_sheaf = gauge_transform_sheaf(sheaf, gauges)
    rng = np.random.default_rng(35603)
    x = rng.normal(size=(64, 2))
    masses = np.linspace(0.7, 2.1, 64)

    params = dict(
        self_weight=0.8,
        diffusion_weight=0.17,
        gate_scale=0.6,
        gate_bias=-0.2,
        masses=masses,
    )
    old_output = q6_gauge_equivariant_diffusion_layer(x, sheaf, **params)
    x_prime = gauge_transform_cochain(x, gauges)
    new_output = q6_gauge_equivariant_diffusion_layer(
        x_prime, transformed_sheaf, **params
    )
    expected = gauge_transform_cochain(old_output, gauges)
    assert np.allclose(new_output, expected, atol=2e-12, rtol=2e-12)


def test_layer_is_finite_on_zero_and_rejects_anisotropic_masses():
    sheaf = Q6BinocularSheaf.flat()
    zero = np.zeros((64, 2))
    output = q6_gauge_equivariant_diffusion_layer(zero, sheaf)
    assert np.array_equal(output, zero)

    with pytest.raises(ValueError):
        q6_gauge_equivariant_diffusion_layer(
            zero, sheaf, masses=np.ones((64, 2))
        )
    with pytest.raises(ValueError):
        q6_gauge_equivariant_diffusion_layer(
            zero, sheaf, masses=np.zeros(64)
        )

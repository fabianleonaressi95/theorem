import numpy as np

from research.simulations.q6_vesica_sphere_flight import (
    Ball, MIXED, PSU, ANTI_TWIN, q6_sector_indices, q6_skew_generator,
    normalized_vesica_weight, simulate, vesica_chord,
)


def test_canonical_vesica_is_sqrt_three_radius():
    radius = 0.11
    assert np.isclose(vesica_chord(radius, radius), np.sqrt(3) * radius)
    assert np.isclose(normalized_vesica_weight(radius, radius), 1.0)


def test_vesica_limits_and_disjoint_case():
    radius = 2.0
    assert np.isclose(vesica_chord(radius, 0.0), 2 * radius)
    assert np.isclose(vesica_chord(radius, 2 * radius), 0.0)
    assert np.isclose(vesica_chord(radius, 2.1 * radius), 0.0)


def test_q6_partition_is_1_7_7_49_and_disjoint():
    sectors = q6_sector_indices()
    assert [len(s) for s in sectors] == [1, 7, 7, 49]
    joined = np.concatenate(sectors)
    assert len(np.unique(joined)) == 64
    assert set(joined) == set(range(64))
    assert len(PSU) == 7 and len(ANTI_TWIN) == 7 and len(MIXED) == 49


def test_q6_generator_is_skew_and_has_192_edges():
    K = q6_skew_generator()
    assert K.shape == (64, 64)
    assert np.allclose(K.T, -K)
    assert np.count_nonzero(np.triu(K, 1)) == 192


def test_ballistic_limit_and_q6_norm_conservation():
    # Disable drag and Magnus to recover the exact constant-acceleration limit.
    ball = Ball(drag_coefficient=0.0, magnus_coefficient=0.0)
    result = simulate(duration=0.2, sample_rate=100.0,
                      initial_velocity=(10.0, 0.0, 5.0), ball=ball)
    t = result["time_s"]
    z_expected = 5.0 * t - 0.5 * 9.80665 * t**2
    assert np.allclose(result["position_m"][:, 2], z_expected, atol=1e-8)
    norms = np.sum(result["q6_amplitudes"]**2, axis=1)
    assert np.allclose(norms, 1.0, atol=2e-8)
    assert result["q6_amplitudes"].shape == (len(t), 64)

import math
import pytest

from scripts.audit_probabilistic_causality_gravitons import (
    empirical_moments, run_benchmark, thermal_variance
)


def test_published_thermal_variance_formula():
    assert thermal_variance(2.0, 0.5, 3.0) == pytest.approx(4.0)


def test_variance_linear_in_temperature_and_time():
    base = thermal_variance(1.0, 0.25, 4.0)
    assert thermal_variance(1.0, 0.5, 4.0) == pytest.approx(2 * base)
    assert thermal_variance(1.0, 0.25, 8.0) == pytest.approx(2 * base)


def test_standard_deviation_scales_as_sqrt_time():
    v1 = thermal_variance(1.0, 0.3, 5.0)
    v4 = thermal_variance(1.0, 0.3, 20.0)
    assert math.sqrt(v4) == pytest.approx(2 * math.sqrt(v1))


def test_gaussian_sampling_recovers_target_variance():
    target = thermal_variance(1.0, 0.25, 12.0)
    import random
    rng = random.Random(7)
    values = [rng.gauss(0.0, math.sqrt(target)) for _ in range(100_000)]
    mean, measured = empirical_moments(values)
    assert abs(mean) < 0.02 * math.sqrt(target)
    assert measured == pytest.approx(target, rel=0.025)


@pytest.mark.parametrize("args", [(-1, 1, 1), (1, -1, 1), (1, 1, -1)])
def test_negative_inputs_rejected(args):
    with pytest.raises(ValueError):
        thermal_variance(*args)


def test_end_to_end_benchmark_passes():
    result = run_benchmark(n_samples=100_000, seed=17)
    assert result["status"] == "PASS"
    assert result["relative_variance_error"] <= result["six_sigma_relative_tolerance"]

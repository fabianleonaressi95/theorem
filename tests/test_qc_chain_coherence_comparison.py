import math

import pytest

from scripts.compare_qc_chain_coherence_models import (
    compare_coherence,
    run_comparison,
)


def test_aligned_models_share_the_declared_critical_threshold():
    result = run_comparison(beta=0.1, c_min=0.4,
                            energy_offset=8.05, quadratic_scale=8.0)
    threshold = result["threshold"]
    assert threshold is not None
    assert threshold["energy_critical"] == pytest.approx(result["E_critical"])
    assert threshold["C_exp"] == pytest.approx(0.4)
    assert threshold["C_rat_aligned"] == pytest.approx(0.4)
    assert threshold["difference_aligned"] == pytest.approx(0.0, abs=1e-14)
    assert threshold["delta_critical"] == pytest.approx(0.372979, abs=1e-6)


def test_fixed_gamma_is_reported_as_a_distinct_calibration():
    result = run_comparison(beta=0.1, c_min=0.4, gamma_fixed=0.1)
    threshold = result["threshold"]
    assert threshold["C_rat_fixed_gamma"] != pytest.approx(0.4)
    assert threshold["difference_fixed_gamma"] < 0


@pytest.mark.parametrize("kwargs", [
    {"beta": 0.0},
    {"beta": float("nan")},
    {"c_min": 1.0},
    {"energy_offset": -1.0},
    {"quadratic_scale": 0.0},
    {"samples": 1},
])
def test_comparison_rejects_invalid_parameters(kwargs):
    with pytest.raises(ValueError):
        run_comparison(**kwargs)


def test_coherence_functions_match_definitions():
    c_exp, c_rat = compare_coherence(2.0, 0.1, 0.2)
    assert c_exp == pytest.approx(math.exp(-0.2))
    assert c_rat == pytest.approx(1.0 / 1.4)

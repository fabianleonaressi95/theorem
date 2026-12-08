import numpy as np
import pytest

from src.q6_quasiperiodic_comparison import run_comparison


def test_three_model_comparison_returns_all_channels():
    result = run_comparison(bound=1, window_halfwidth=1.0,
                            coupling=0.1, kmax=2.0, grid_size=3)
    assert result["experiment"] == "Q6_QUASICRYSTAL_THREE_MODEL_COMPARISON"
    assert result["models"]["A_undecorated"]["accepted_points"] > 0
    assert result["models"]["B_Q6_decorated"]["accepted_points"] > 0
    two = result["models"]["C_PSU_AT_two_sheet"]
    assert two["accepted_PSU"] > 0
    assert two["accepted_AntiTwin"] > 0
    assert result["parameters"]["wavevector_count"] == 27
    assert result["diagnostics"]["finite_truncation"] is True


def test_zero_coupling_makes_two_sheets_identical_and_odd_channel_zero():
    result = run_comparison(bound=1, window_halfwidth=1.0,
                            coupling=0.0, kmax=2.0, grid_size=3)
    two = result["models"]["C_PSU_AT_two_sheet"]
    assert two["accepted_PSU"] == two["accepted_AntiTwin"]
    assert two["odd_channel"]["max_nonzero_peak"] == pytest.approx(0.0, abs=1e-12)


def test_parameter_validation():
    with pytest.raises(ValueError, match="bound"):
        run_comparison(bound=0)
    with pytest.raises(ValueError, match="grid_size"):
        run_comparison(grid_size=4)

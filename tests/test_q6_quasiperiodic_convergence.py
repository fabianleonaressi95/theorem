import pytest

from src.q6_quasiperiodic_convergence import run_convergence


def test_cutoff_convergence_report_has_nested_counts_and_common_grid():
    result = run_convergence(bounds=(1, 2), window_halfwidth=1.0,
                             coupling=0.1, kmax=2.0, grid_size=3)
    assert result["parameters"]["same_reciprocal_grid_all_R"] is True
    assert result["diagnostics"]["nested_lattice_cubes"] is True
    assert len(result["results"]) == 2
    assert result["results"][0]["R"] == 1
    assert result["results"][1]["R"] == 2
    assert result["results"][1]["spectral_relative_change_from_previous_R"] is not None


def test_bounds_must_be_strictly_increasing():
    with pytest.raises(ValueError, match="strictly increasing"):
        run_convergence(bounds=(1, 1))

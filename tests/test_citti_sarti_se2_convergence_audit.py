from scripts.audits.citti_sarti_se2_convergence_audit import (
    compare_on_common_grid, sample_to_grid, solve_relative_kernel,
)


def test_common_grid_comparison_of_identical_solution_is_zero():
    sol=solve_relative_kernel(nx=17,ny=17,ntheta=16,half_width=2.5,final_time=.01)
    out=compare_on_common_grid(sol,sol)
    assert out["L1_absolute"] < 1e-12
    assert out["L2_absolute"] < 1e-12
    assert out["moment_L2"] < 1e-12


def test_sampling_is_finite_and_nonnegative_for_computed_density():
    sol=solve_relative_kernel(nx=17,ny=17,ntheta=16,half_width=2.5,final_time=.01)
    import numpy as np
    X,Y,T=np.meshgrid(sol["x"],sol["y"],sol["theta"],indexing="ij")
    values=sample_to_grid(sol,X,Y,T)
    assert np.all(np.isfinite(values))
    assert values.min() >= -1e-12


def test_refinement_comparison_reports_relative_norms():
    sol1=solve_relative_kernel(nx=17,ny=17,ntheta=16,half_width=2.5,final_time=.01)
    sol2=solve_relative_kernel(nx=19,ny=19,ntheta=18,half_width=2.5,final_time=.01)
    out=compare_on_common_grid(sol1,sol2)
    assert out["L1_relative_to_first"] >= 0
    assert out["L2_relative_to_first"] >= 0


def test_disentangled_refinement_has_three_levels_per_axis():
    from scripts.audits.citti_sarti_se2_convergence_audit import run_disentangled_refinement
    out=run_disentangled_refinement()
    for axis in ("spatial","angular","temporal"):
        report=out[axis]
        assert len(report["levels"]) == 3
        assert len(report["adjacent_common_grid_differences"]) == 2
        assert all(d["L1_absolute"] >= 0 and d["L2_absolute"] >= 0
                   for d in report["adjacent_common_grid_differences"])
    assert len(out["resolutions"]["spatial"]) == 3
    assert len(out["resolutions"]["angular"]) == 3
    assert len(out["resolutions"]["temporal"]) == 3


def test_solver_rejects_time_step_above_cfl_limit():
    import pytest
    with pytest.raises(ValueError):
        solve_relative_kernel(nx=17,ny=17,ntheta=16,half_width=2.5,
                              final_time=.01,max_dt=1.0)

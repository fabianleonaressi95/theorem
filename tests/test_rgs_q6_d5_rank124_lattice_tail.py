import math
from src.rgs_q6_d5_rank124_lattice_tail import (
    _log_rank124_shell_bound,
    _log_rank124_coordinate_projection_shell_bound,
    q6_d5_rank124_lattice_tail_bound,
    q6_d5_rank124_coordinate_projection_tail_bound,
    q6_d5_rank124_full_fiber_sum_upper_bound,
)

def test_rank124_lattice_volume_shell_bound_is_finite():
    value = _log_rank124_shell_bound(beta=2.0, shell=500, radius_twice=1000, covolume_lower=10)
    assert math.isfinite(value)

def test_rank124_lattice_tail_has_geometric_remainder():
    # Synthetic geometry tests the formula, not the actual Q6-D5 lattice.
    data = {"radius_twice": 1000, "covolume_lower": 10, "gram_determinant": 100}
    coarse = q6_d5_rank124_lattice_tail_bound(2.0, 500, data)
    tighter = q6_d5_rank124_lattice_tail_bound(2.0, 600, data)
    assert coarse["rank"] == 124
    assert coarse["geometric_ratio"] < 1.0
    assert math.isfinite(coarse["log_upper_bound"])
    assert tighter["log_upper_bound"] < coarse["log_upper_bound"]
    assert coarse["bound_method"].startswith("actual_rank124")



def test_rank124_coordinate_projection_count_and_tail():
    # The projection count is 2^d * C(s+d,d), with the Bessel factorial
    # majorant applied per fibre vector.
    value = _log_rank124_coordinate_projection_shell_bound(
        beta=2.0, shell=500, dimension=124, edge_count=192
    )
    assert math.isfinite(value)
    coarse = q6_d5_rank124_coordinate_projection_tail_bound(2.0, 500)
    tighter = q6_d5_rank124_coordinate_projection_tail_bound(2.0, 600)
    assert coarse["rank"] == 124
    assert coarse["geometric_ratio"] < 1.0
    assert math.isfinite(coarse["log_upper_bound"])
    assert tighter["log_upper_bound"] < coarse["log_upper_bound"]



def test_full_fiber_sum_has_closed_form_projection_upper_bound():
    bound = q6_d5_rank124_full_fiber_sum_upper_bound(
        2.0, 124, {"pivot_columns": list(range(124)), "pivot_minor_determinant": -1}
    )
    assert bound["lower_bound"] == 1.0
    assert bound["upper_bound"] is not None
    assert bound["upper_bound"] > bound["lower_bound"]
    assert bound["projection_rank"] == 124
    assert math.isfinite(bound["log_upper_bound"])

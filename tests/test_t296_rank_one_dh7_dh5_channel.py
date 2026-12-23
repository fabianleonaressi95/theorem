import sympy as sp

from audits.t296_rank_one_dh7_dh5_channel import (
    exact_eigenspace_data,
    intertwiner_dimension_from_eigenspaces,
    rank_one_forced_by_all_maps,
    summarize_common_channel,
)


def test_one_dimensional_endpoint_forces_rank_one():
    assert intertwiner_dimension_from_eigenspaces(1, 72) == 72
    assert rank_one_forced_by_all_maps(1, 72)
    assert intertwiner_dimension_from_eigenspaces(1, 174) == 174
    assert rank_one_forced_by_all_maps(1, 174)


def test_two_nontrivial_endpoints_do_not_force_rank_one():
    assert not rank_one_forced_by_all_maps(2, 3)


def test_exact_eigenspace_nullity():
    a = sp.diag(1, 2, 3)
    data = exact_eigenspace_data(a, sp.Integer(1))
    assert data["eigenspace_dimension"] == 1
    assert data["diagonalizable_over_sympy_field"] is True


def test_synthetic_common_channel_summary():
    a = sp.diag(1, 2, 3)
    b = sp.diag(*([1] * 4 + [5, 6]))
    result = summarize_common_channel(a, b)
    assert result["intertwiner_dimension_at_eigenvalue"] == 4
    assert result["all_intertwiners_rank_at_most_one"] is True
    assert result["conditional_on_diagonalizability"] is True

from scripts.q6_ahk_degree5_spline_basis import (
    degree_five_orbit_data,
    degree_five_monomial_count,
)


def test_degree_five_braid_fan_basis_counts():
    data = degree_five_orbit_data()
    assert len(data) == 126
    assert len(set(data)) == 126
    assert degree_five_monomial_count() == 19502


def test_orbit_partition_count():
    data = degree_five_orbit_data()
    assert sum(
        __import__("math").factorial(6)
        // __import__("math").prod(__import__("math").factorial(x) for x in blocks)
        for _, blocks in data
    ) == 19502

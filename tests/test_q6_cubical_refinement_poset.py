from audits.q6_cubical_refinement_poset import (
    arithmetic_mobius_for_comparison, grid_refines, incidence_mobius_table,
    q6_cell_count, subdivision_composition_is_exact, subdivision_is_chain_map,
    audit_q6_cubical_refinement_poset,
)

def test_level_one_matches_q6_square_two_skeleton():
    assert [q6_cell_count(1, k) for k in range(3)] == [64, 192, 240]

def test_level_two_counts():
    assert [q6_cell_count(2, k) for k in range(3)] == [729, 2916, 4860]

def test_grid_containment_is_divisibility():
    for n in range(1, 16):
        for m in range(1, 16):
            assert grid_refines(n, m) == (m % n == 0)

def test_subdivision_is_exact_chain_map():
    assert subdivision_is_chain_map(1, 2)
    assert subdivision_is_chain_map(1, 3)

def test_subdivision_composition():
    assert subdivision_composition_is_exact(1, 2, 3)
    assert subdivision_composition_is_exact(1, 3, 2)
    assert subdivision_composition_is_exact(2, 2, 3)

def test_incidence_mobius_recovered_without_factorization():
    # The inverse recurrence includes the diagonal interval endpoint n.
    table = incidence_mobius_table(32)
    assert table[(1, 1)] == 1
    assert table[(1, 2)] == -1
    assert table[(1, 4)] == 0
    assert table[(1, 6)] == 1
    assert table[(2, 6)] == -1
    assert table[(3, 6)] == -1
    assert all(v == arithmetic_mobius_for_comparison(m // n)
               for (n, m), v in table.items())

def test_full_audit():
    report = audit_q6_cubical_refinement_poset(24)
    assert report["incidence_mobius"]["agrees_with_arithmetic_mu_of_scale_ratio"]
    assert report["chain_map_checks"] == {"1_to_2": True, "1_to_3": True}
    assert report["composition_checks"]["1_to_2_to_6"]
    assert report["composition_checks"]["2_to_4_to_12"]

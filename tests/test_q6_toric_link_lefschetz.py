from src.q6_toric_link_lefschetz import cross_polytope_link_lefschetz


def test_cross_polytope_toric_links_satisfy_exact_hard_lefschetz_and_hr():
    expected_h = {
        0: (1, 1),
        1: (1, 2, 1),
        2: (1, 3, 3, 1),
        3: (1, 4, 6, 4, 1),
        4: (1, 5, 10, 10, 5, 1),
        5: (1, 6, 15, 20, 15, 6, 1),
    }
    for sphere_dimension, h_vector in expected_h.items():
        result = cross_polytope_link_lefschetz(sphere_dimension + 1)
        assert result["sphere_dimension"] == sphere_dimension
        assert result["h_vector"] == h_vector
        assert result["hard_lefschetz_pass"] is True
        assert result["hodge_riemann_pass"] is True
        for record in result["maps"]:
            assert record["hl_full_rank"] is True
            assert record["hr_signed_form_positive_definite"] is True
            assert record["source_dimension"] == record["target_dimension"]

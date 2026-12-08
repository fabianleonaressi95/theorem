from src.q6_barycentric_link_lefschetz import (
    barycentric_link_artinian_data,
    certify_barycentric_link_lefschetz,
)


def test_actual_barycentric_artinian_quotients_have_expected_hilbert_vectors():
    expected = {
        0: (1, 1),
        1: (1, 2, 1),
        2: (1, 5, 5, 1),
        3: (1, 12, 22, 12, 1),
    }
    for dimension, hilbert in expected.items():
        result = barycentric_link_artinian_data(dimension)
        assert result["hilbert_vector"] == hilbert
        assert result["exact_field"] == "Q"
        assert result["hodge_riemann_tested"] is False


def test_actual_barycentric_hard_lefschetz_maps_are_exactly_full_rank_through_d3():
    expected_ranks = {
        0: (1,),
        1: (1, 2),
        2: (1, 5),
        3: (1, 12, 22),
    }
    for dimension, expected in expected_ranks.items():
        result = barycentric_link_artinian_data(dimension)
        assert tuple(item["rank"] for item in result["hl_maps"]) == expected
        assert all(item["full_rank"] for item in result["hl_maps"])
        assert result["hard_lefschetz_pass"] is True


def test_report_keeps_d4_d5_and_hodge_riemann_open():
    report = certify_barycentric_link_lefschetz()
    assert report["dimensions_computed"] == (0, 1, 2, 3)
    assert report["dimensions_not_computed"] == (4, 5)
    assert report["all_hard_lefschetz_pass"] is True
    assert report["hodge_riemann_tested"] is False

"""Regression tests for the finite Q6 chiral-grading candidate audit."""

import pytest

from scripts.audit_q6_chiral_grading_candidates import run


@pytest.fixture(scope="module")
def report():
    return run()


def test_signed_aut_edge_action_is_a_genuine_exact_representation(report):
    assert report["edge_dimension"] == 192
    assert report["all_group_relations_exact_integer"]
    assert report["group_relation_count"] == 51 + 30


def test_signed_generators_preserve_hodge_eigenspaces_numerically(report):
    for item in report["generator_reports"]:
        assert item["hodge_commutator_norm"] < 1e-8
        assert item["mass_isometry_norm"] < 1e-8
        assert all(r["leakage_norm"] < 1e-8 for r in item["restrictions"])


def test_central_antipode_is_not_a_three_plus_three_chirality(report):
    anti = report["central_antipode"]
    assert anti["matches_T173_signed_antipode_helper_exactly"]
    assert anti["scalar_on_every_full_hodge_eigenspace"]
    assert anti["12_over_7_dimension"] == 6
    assert anti["12_over_7_minus_multiplicity"] == 6
    assert anti["12_over_7_plus_multiplicity"] == 0
    assert not anti["12_over_7_has_3_plus_3_split"]


def test_triple_flip_products_give_ten_unoriented_three_plus_three_candidates(report):
    assert report["triple_flip_candidate_count"] == 20
    assert report["unoriented_3plus3_splitting_count"] == 10
    for item in report["triple_flip_3plus3_candidates"]:
        assert item["exact_involution"]
        assert item["preserves_all_11_hodge_eigenspaces"]
        assert item["12_over_7_plus_multiplicity"] == 3
        assert item["12_over_7_minus_multiplicity"] == 3

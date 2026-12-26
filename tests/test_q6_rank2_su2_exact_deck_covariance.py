from audits.q6_rank2_su2_exact_deck_covariance import audit


def test_exact_rank_two_su2_deck_covariance():
    result = audit()
    assert result["oriented_link_checks"] == 384
    assert result["SU2_unitarity_and_determinant"] == "EXACT_PASS"
    assert result["edge_reversal"] == "EXACT_PASS"
    assert result["deck_covariance_A_i(v+j)=R A_i(v) R^-1"] == "EXACT_PASS"
    assert result["non_abelian_generators"] == "EXACT_PASS"

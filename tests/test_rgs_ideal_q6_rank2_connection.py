from audits.rgs_ideal_q6_rank2_connection import audit


def test_rank_two_q6_deck_covariance_and_intertwiner():
    result = audit()
    assert result["status"] == "PASS"
    assert result["dimensions"] == {
        "Q6_rank2": 128,
        "two_sheet_rank2": 256,
        "selected_sector": 128,
    }
    assert result["checks"]["link_generators_noncommute"]
    assert result["checks"]["deck_covariance_holds"]
    assert result["checks"]["rank_two_embedding_isometric"]
    assert result["checks"]["rank_two_operator_intertwining"]
    assert result["checks"]["broken_edge_detects_obstruction"]

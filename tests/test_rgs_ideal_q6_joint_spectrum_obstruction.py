from audits.rgs_ideal_q6_joint_spectrum_obstruction import audit


def test_no_naive_joint_laplacian_involution_intertwiner():
    result = audit()
    assert result["status"] == "PASS"
    assert result["six_state_orbit"]["orbit_is_Q6_graph_invariant"] is False
    assert result["six_state_orbit"]["orbit_pairwise_hamming_distance_one_edges"] == 0
    assert result["joint_spectra_equal"] is False
    assert result["checks"]["no_unitary_intertwines_both_laplacian_and_involution"]

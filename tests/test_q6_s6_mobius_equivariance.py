from scripts.audits.q6_s6_mobius_equivariance import audit


def test_s6_q6_mobius_and_permutohedron_exact_audit():
    result = audit()
    assert result["status"] == "PASS_EXACT_FINITE_AUDIT"
    assert result["q6_vertices"] == 64
    assert result["coordinate_permutations"] == 720
    assert result["boolean_lattice_intervals"] == 729
    assert result["permutation_interval_checks"] == 729 * 720
    assert result["complement_equivariance_checks"] == 64 * 720
    assert result["mobius_convolution_checks"] == 729
    assert result["permutohedron_maximal_chambers"] == 720

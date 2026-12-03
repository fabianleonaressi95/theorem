from audits.q6_quaternionic_clifford_dirac import (
    clifford_audit,
    q6_quaternion_audit,
)


def test_quaternion_relations_and_laplacian_obstruction():
    result = q6_quaternion_audit()
    assert result["quaternion_relations"] == "PASS"
    assert result["commutator_ranks_full_64"] == [32, 64, 64]
    assert result["anticommutator_ranks_full_64"] == [64, 64, 64]
    assert result["unsigned_supports_preserve_face_adjacency"] is True


def test_clifford_dirac_and_chiral_spectrum():
    result = clifford_audit()
    assert result["clifford_relations"] == "PASS"
    assert result["chirality_square_and_anticommutation"] == "PASS"
    assert result["spectrum_dimension"] == 512
    assert [row[2] for row in result["positive_negative_multiplicities"]] == [
        24, 60, 80, 60, 24, 4
    ]

from audits.q6_quaternionic_sp1_connection import (
    eye,
    left_matrix,
    link_quaternions,
    matmul,
    plaquette_holonomy,
    right_matrix,
    run_audit,
    scale,
)


def test_right_sp1_links_commute_with_left_quaternionic_structure():
    left_generators = (
        left_matrix((1, 1)),
        left_matrix((1, 2)),
        left_matrix((1, 3)),
    )
    for q in link_quaternions():
        right = right_matrix(q)
        for left in left_generators:
            assert matmul(right, left) == matmul(left, right)


def test_exact_q6_square_holonomies():
    result = run_audit()
    assert result["edge_links_in_Sp1"] == "PASS"
    assert result["left_quaternionic_structure_parallel"] == "PASS"
    assert result["plaquette_count"] == 240
    assert result["nontrivial_plaquettes"] == 16
    assert result["identity_plaquettes"] == 224
    assert result["nontrivial_holonomy"] == "−I4"
    assert result["nontrivial_coordinate_plane"] == "12"


def test_coordinate_plane_commutator_values():
    q = link_quaternions()
    minus_identity = scale(-1, eye(4))
    for r in range(6):
        for s in range(r + 1, 6):
            hol = plaquette_holonomy(q[r], q[s])
            if (r, s) == (0, 1):
                assert hol == minus_identity
            else:
                assert hol == eye(4)

from scripts.audit_psu_q6_holonomy_topology_obstruction import (
    audit,
    gf2_rank,
    regular_c2_6_holonomy_possible,
)


def test_mod_two_rank_obstruction_and_surjective_examples():
    result = audit()
    assert result["angular_throat_b1_mod2"] == 0
    assert result["angular_throat_holonomy_rank"] == 0
    assert result["b1_5_holonomy_rank"] == 5
    assert result["b1_6_holonomy_rank"] == 6
    assert result["b1_7_example_holonomy_rank"] == 6


def test_regular_holonomy_requires_six_independent_image_directions():
    assert not regular_c2_6_holonomy_possible(5, [
        [1, 0, 0, 0, 0, 0],
        [0, 1, 0, 0, 0, 0],
        [0, 0, 1, 0, 0, 0],
        [0, 0, 0, 1, 0, 0],
        [0, 0, 0, 0, 1, 0],
    ])
    assert regular_c2_6_holonomy_possible(6, [
        [1, 0, 0, 0, 0, 0],
        [0, 1, 0, 0, 0, 0],
        [0, 0, 1, 0, 0, 0],
        [0, 0, 0, 1, 0, 0],
        [0, 0, 0, 0, 1, 0],
        [0, 0, 0, 0, 0, 1],
    ])


def test_gf2_rank_rejects_bad_matrix_shapes():
    assert gf2_rank([[1, 1], [1, 0]]) == 2
    try:
        regular_c2_6_holonomy_possible(1, [[1, 0]])
    except ValueError:
        pass
    else:
        raise AssertionError("wrong target dimension must be rejected")

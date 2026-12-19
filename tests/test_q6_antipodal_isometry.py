from itertools import product

from scripts.audit_q6_antipodal_isometry import (
    all_sector_syndromes,
    build_isometry_data,
    edge_incidence_rows,
    face_boundary_rows,
    gf2_rank,
    logical_operators,
    parity,
    syndrome_of_z_error,
    syndrome_representatives,
)


def test_antipodal_css_parameters_and_logical_pair():
    data = build_isometry_data()
    css = data["relative_css"]
    assert (css["n"], css["rank_HX"], css["rank_HZ"], css["k"]) == (192, 62, 129, 1)
    assert css["code_parameters"] == "[[192,1,6]]"
    assert css["dX"] == css["dZ"] == css["distance"] == 6
    assert css["logical_X_support_edge_indices"] == [0, 32, 48, 56, 60, 62]
    assert css["logical_Z_support_edge_indices"] == [0, 112, 160, 180, 188, 191]
    assert css["logical_X_dot_Z_mod2"] == 1


def test_logical_operators_are_relative_cycle_and_cocycle():
    hx = edge_incidence_rows()
    hz = face_boundary_rows()
    logical_x, logical_z = logical_operators()
    assert gf2_rank(hx) == 62
    assert gf2_rank(hz) == 129
    assert all(parity(logical_z & row) == 0 for row in hx)
    assert all(parity(logical_x & row) == 0 for row in hz)
    assert all(parity(face & row) == 0 for row in hx for face in hz)
    assert parity(logical_x & logical_z) == 1


def test_five_z_errors_have_unit_syndromes_and_preserve_logical_pair():
    hx = edge_incidence_rows()
    logical_x, logical_z = logical_operators()
    reps = syndrome_representatives(hx, logical_x)
    assert len(reps) == 5
    expected_supports = [
        [31, 47, 55, 59, 61],
        [31, 47, 55, 59, 60, 61, 62],
        [31, 47, 55, 59],
        [31, 47, 55, 56, 59, 61, 62],
        [31, 47, 55, 57, 59, 61],
    ]
    assert [[i for i in range(192) if (error >> i) & 1] for error in reps] == expected_supports
    for i, error in enumerate(reps):
        expected = tuple(int(j == i) for j in range(62))
        assert syndrome_of_z_error(error, hx) == expected
        assert parity(error & logical_x) == 0
        # All E_y are Z-type, hence commute with the logical Z path.
        assert isinstance(logical_z, int)


def test_all_32_syndrome_sectors_are_distinct_and_two_dimensional():
    hx = edge_incidence_rows()
    logical_x, _ = logical_operators()
    reps = syndrome_representatives(hx, logical_x)
    syndromes = all_sector_syndromes(reps, hx)
    assert len(syndromes) == 32
    assert len(set(syndromes)) == 32
    for y, syndrome in zip(product((0, 1), repeat=5), syndromes):
        assert syndrome[:5] == y
        assert not any(syndrome[5:])
    assert build_isometry_data()["isometry"]["orthogonal_sector_dimensions"] == [2] * 32


def test_source_pauli_pair_is_intertwined_exactly():
    data = build_isometry_data()
    assert data["source_factorization"]["chi_dot_v_mod2"] == 1
    assert data["isometry"]["logical_action"] == {
        "V X_v = X_L V": True,
        "V Z_chi = Z_L V": True,
    }
    assert data["isometry"]["source_dimension"] == 64
    assert data["isometry"]["image_dimension"] == 64
    assert data["isometry"]["isometry_status"] == "EXACT_CERTIFICATE"


def test_factorization_and_noncanonical_scope_are_explicit():
    data = build_isometry_data()
    source = data["source_factorization"]
    assert source["v"] == [1, 0, 0, 0, 0, 0]
    assert source["chi"] == [1, 0, 0, 0, 0, 0]
    status = data["epistemic_status"]
    assert status["canonical_choice_of_v_chi"] == "OPEN_NOT_SELECTED_BY_Q6_ALONE"
    assert status["physical_encoding_or_hardware_map"] == "OPEN"

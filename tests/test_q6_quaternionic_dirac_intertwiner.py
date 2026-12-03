from audits.q6_quaternionic_dirac_intertwiner import (
    quaternion_relations,
    walsh_commutant_obstruction,
    commuting_fibre_extension,
)


def test_quaternionic_fibre_generators():
    li, lj, lk = quaternion_relations()
    assert len(li) == len(lj) == len(lk) == 4


def test_graph_factor_intertwiner_obstruction():
    result = walsh_commutant_obstruction()
    assert result["walsh_basis_orthogonality"] == "PASS"
    assert result["six_bit_flips_joint_spectrum_simple"] is True
    assert result["common_commutant_is_abelian"] is True
    assert result["graph_factor_quaternionic_intertwiner_obstruction"] == "PROVED"


def test_commuting_quaternionic_internal_fibre_extension():
    result = commuting_fibre_extension()
    assert result["quaternionic_fibre_relations"] == "PASS"
    assert result["fibre_action_commutes_with_each_Dirac_summand"] == "PASS"
    assert result["extended_dimension"] == 2048
    assert result["spectrum_multiplicity_factor"] == 4

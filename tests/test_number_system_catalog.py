from scripts.number_system_catalog import STRUCTURES, get_structure, validate_catalog

def test_catalog_is_unique_and_consistent():
    validate_catalog()
    assert len({s.symbol for s in STRUCTURES}) == len(STRUCTURES)

def test_ideals_are_not_numbers_or_fields():
    assert get_structure('Ideals of A').kind == 'ideal_structure'
    assert get_structure('O_K').kind == 'ring'

def test_hypercomplex_associativity_is_distinguished():
    assert get_structure('H').associative is True
    assert get_structure('O').associative is False
    assert get_structure('Sedenions').associative is False

def test_tropical_and_dual_are_not_fields():
    assert get_structure('Tropical').kind == 'semiring'
    assert get_structure('Dual').kind == 'ring'
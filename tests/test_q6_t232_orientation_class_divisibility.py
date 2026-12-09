from audits.q6_t232_orientation_class_divisibility import audit


def test_t230_orientation_class_has_exact_divisibility_two():
    result = audit()
    assert result["orientation_class_divisibility"] == 2
    assert result["primitive_part_coordinate_gcd"] == 1
    assert result["wall_pairing_on_orientation_class"] == -60
    assert result["wall_pairing_on_primitive_part"] == -30


def test_cohomology_and_psu_identification_remain_open():
    result = audit()
    assert result["cohomology_class_divisibility"] == "OPEN"
    assert result["psu_throat_generator_identification"] == "OPEN"

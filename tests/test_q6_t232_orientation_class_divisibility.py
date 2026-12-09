import unittest

from audits.q6_t232_orientation_class_divisibility import audit


class T232OrientationClassDivisibilityTests(unittest.TestCase):
    """Regression checks for the exact Z-lattice divisibility certificate."""
    def test_t230_orientation_class_has_exact_divisibility_two(self):
        result = audit()
        self.assertEqual(result["orientation_class_divisibility"], 2)
        self.assertEqual(result["primitive_part_coordinate_gcd"], 1)
        self.assertEqual(result["wall_pairing_on_orientation_class"], -60)
        self.assertEqual(result["wall_pairing_on_primitive_part"], -30)

    def test_cohomology_and_psu_identification_remain_open(self):
        result = audit()
        self.assertEqual(result["cohomology_class_divisibility"], "OPEN")
        self.assertEqual(result["psu_throat_generator_identification"], "OPEN")


if __name__ == "__main__":
    unittest.main()

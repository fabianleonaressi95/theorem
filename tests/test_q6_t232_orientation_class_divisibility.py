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

    def test_wall_cohomology_class_is_primitive(self):
        result = audit()
        self.assertEqual(len(result["cohomology_dual_coordinates"]), 91)
        self.assertEqual(result["cohomology_class_divisibility"], 1)
        self.assertTrue(result["cohomology_class_is_primitive"])
        self.assertEqual(result["cohomology_primitive_witness_pairing"], 1)
        self.assertEqual(result["orthogonal_kernel_rank"], 90)
        self.assertTrue(result["orthogonal_kernel_is_saturated"])
        self.assertEqual(result["index_of_span_primitive_orientation_and_kernel"], 30)

    def test_psu_generator_identification_remains_open(self):
        result = audit()
        self.assertEqual(result["psu_throat_generator_identification"], "OPEN")


if __name__ == "__main__":
    unittest.main()

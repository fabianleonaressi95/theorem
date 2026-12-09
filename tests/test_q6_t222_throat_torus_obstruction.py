import unittest

from audits.q6_t222_throat_torus_obstruction import run_audit


class T222ThroatTorusObstructionTests(unittest.TestCase):
    def test_all_torus_two_cells_are_in_image_of_each_side(self):
        result = run_audit()
        self.assertTrue(result["qA_contains_full_2_skeleton"])
        self.assertEqual(result["relative_target_C2_dimension"], 0)
        self.assertEqual(result["relative_target_H2_dimension"], 0)

    def test_wall_indicator_does_not_descend(self):
        result = run_audit()
        self.assertEqual(
            result["source_square_partition"],
            {"minus": 75, "plus": 75, "cross": 90},
        )
        self.assertTrue(result["each_orbit_contains_minus_plus_cross"])
        self.assertEqual(result["quotient_2_cells"], 15)
        self.assertEqual(result["squares_per_quotient_cell"], 16)
        self.assertFalse(result["wall_cochain_descends"])


if __name__ == "__main__":
    unittest.main()

import unittest

from audits.q6_spin4_c3x3_restriction import run_audit


class Q6Spin4C3x3RestrictionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = run_audit()

    def test_exact_c3x3_character_multiplicities(self):
        self.assertEqual(self.result["C3_generator_order"], 3)
        self.assertEqual(self.result["C3xC3_order"], 9)
        self.assertEqual(self.result["fixed_points_by_power"], [8, 2, 2])
        self.assertEqual(self.result["complex_character_multiplicities"][(0, 0)], 16)
        self.assertEqual(self.result["complex_character_multiplicities"][(1, 1)], 4)

    def test_four_spin4_fundamental_submodules(self):
        self.assertEqual(self.result["Spin4_H_character_multiplicities_in_Q6"], [4, 4, 4, 4])
        self.assertEqual(self.result["Spin4_H_submodule_multiplicity"], 4)
        self.assertTrue(self.result["restricted_quaternionic_structure_exists"])


if __name__ == "__main__":
    unittest.main()

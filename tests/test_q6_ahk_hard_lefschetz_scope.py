import unittest

from scripts.audits.q6_ahk_hard_lefschetz_scope import audit


class TestQ6AHKHardLefschetzScope(unittest.TestCase):
    def test_fixed_ample_class_and_exact_top_degree(self):
        result = audit()
        self.assertEqual(result["status"], "EXACT_CERTIFICATE")
        self.assertEqual(result["top_degree"], 5)
        self.assertEqual(result["orbit_coordinates"], 126)
        self.assertEqual(result["degree_five_monomials"], 19_502)
        self.assertEqual(result["top_self_intersection"], 155_520)
        self.assertEqual(result["lower_lefschetz_matrices"], "NOT_COMPUTED")
        self.assertEqual(result["ambient_simplicial_S6_transfer"], "OPEN")


if __name__ == "__main__":
    unittest.main()

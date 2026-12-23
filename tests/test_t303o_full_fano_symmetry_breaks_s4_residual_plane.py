import unittest
from scripts.audit_t303o_full_fano_symmetry_breaks_s4_residual_plane import audit

class T303oFullFanoSymmetryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = audit()

    def test_group_orders_and_s4_invariance(self):
        self.assertEqual(self.report["group_orders"],
                         {"GL(3,2)": 168, "S4_line_stabilizer": 24})
        self.assertEqual(self.report["residual_plane"]["invariant_under_all_S4_elements"], 24)

    def test_explicit_full_group_symmetry_breaking(self):
        w = self.report["explicit_symmetry_breaking_witness"]
        self.assertTrue(w["belongs_to_GL3_2"])
        self.assertFalse(w["belongs_to_S4_line_stabilizer"])
        self.assertFalse(w["projector_is_preserved"])

    def test_full_centered_module_irreducibility(self):
        r = self.report["full_group_irreducibility"]
        self.assertTrue(r["two_transitive"])
        self.assertEqual(r["ordered_pair_orbits_on_seven_points"], 2)
        self.assertTrue(r["centered_permutation_module_irreducible_over_R"])

if __name__ == "__main__":
    unittest.main()

import unittest

from audits.q6_stored_symmetry_selector import q6_stored_selector_audit


class TestQ6StoredSymmetrySelector(unittest.TestCase):
    def test_exact_selector_for_stored_antitwin_antipodal_group(self):
        result = q6_stored_selector_audit()
        self.assertEqual(result["status"], "EXACT_FINITE_CERTIFICATE")
        self.assertEqual(result["states_checked"], 64)
        self.assertEqual(result["group_order"], 4)
        self.assertEqual(result["orbit_count"], 16)
        self.assertEqual(result["orbit_size_distribution"], {"4": 16})
        self.assertTrue(result["selector_in_orbit"])
        self.assertTrue(result["orbit_invariant"])
        self.assertTrue(result["idempotent_on_representatives"])

    def test_scope_is_not_overstated(self):
        result = q6_stored_selector_audit()
        self.assertIn("not a selector for E0 or any continuum equivalence relation",
                      result["not_claimed"])
        self.assertIn("not G-equivariant as a map X->X",
                      result["not_claimed"])


if __name__ == "__main__":
    unittest.main()

import unittest

from scripts.audit_t303d_continuous_parity_path_lift import audit


class T303dContinuousPathLiftTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = audit()

    def test_all_six_tetrahedral_cycles_are_present(self):
        r = self.report["results"]
        self.assertEqual(len(r["product_plus"]), 3)
        self.assertEqual(len(r["product_minus"]), 3)

    def test_lifts_are_continuous_and_cycle_products_central(self):
        self.assertEqual(self.report["status"], "PASS")
        s = self.report["summary"]
        self.assertTrue(s["all_cycle_signs_constant_along_sampled_path"])
        self.assertLess(s["max_cycle_product_noncentral_residual"], 1e-7)
        self.assertGreater(s["minimum_adjacent_lift_dot_abs"], 1e-5)

    def test_initial_gauge_is_explicit_not_intrinsic(self):
        e = self.report["epistemic"]
        self.assertEqual(e["initial_sign_independent_of_gauge"], "NOT_CLAIMED")
        self.assertEqual(e["identification_with_Q6_left_right_FANO_channels"], "OPEN")


if __name__ == "__main__":
    unittest.main()

import unittest
import numpy as np
from scripts.audit_t302c_ordered_transport_tribonacci import audit, algebraic_product_audit

class T302COrderedTransportTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit(ds=0.04)

    def test_c3_tensor_c2_is_c6_with_antipodal_exchange(self):
        a = algebraic_product_audit()
        self.assertTrue(a["M_cubed_equals_I3_tensor_S2"])
        self.assertTrue(a["M_sixth_equals_I6"])
        self.assertEqual(a["M_order"], 6)

    def test_no_nonzero_constant_tribonacci_intertwiner(self):
        a = algebraic_product_audit()
        self.assertEqual(a["det_A6_minus_I_exact"], 28)
        self.assertTrue(a["intertwiner_only_zero"])

    def test_panel_increments_are_so3_and_open_path_transport_telescopes(self):
        p = self.result["panel_frame_increment"]
        self.assertTrue(p["all_increments_in_SO3"])
        self.assertLess(p["max_SO3_orthogonality_residual"], 1e-8)
        self.assertLess(p["max_SO3_determinant_residual"], 1e-8)
        self.assertEqual(len(self.result["open_path_endpoint_transport"]), 8)
        self.assertTrue(all(x["transport_product_residual"] < 1e-8
                            for x in self.result["open_path_endpoint_transport"]))

    def test_six_contact_cycle_is_trivial_telescoping_product(self):
        c = self.result["six_phase_contact_cycle"]
        self.assertLess(c["max_cycle_product_residual"], 1e-8)
        self.assertEqual(c["classification"], "EXACT_TELESCOPING_IDENTITY_UP_TO_NUMERICAL_FRAME_ROUNDING")

    def test_c6_has_three_antipodal_pairs(self):
        a = self.result["antipodal_exchange"]
        self.assertEqual(a["pair_count"], 3)
        self.assertTrue(a["complement_is_involution"])

    def test_pi_over_eight_not_claimed_as_q6_holonomy(self):
        p = self.result["pi_over_8_comparison"]
        self.assertFalse(p["is_a_closed_cycle_holonomy_of_six_relative_frames"])

if __name__ == "__main__":
    unittest.main()

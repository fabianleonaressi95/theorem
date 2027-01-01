import unittest

from scripts.audit_q6_majorana_local_spin_transport import run


class Q6MajoranaLocalSpinTransportTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = run()

    def test_spatial_so3_lie_algebra(self):
        self.assertEqual(self.data["so3_bracket_errors"], [False, False, False])
        self.assertEqual(self.data["six_dimensional_bracket_errors"],
                         [False, False, False])

    def test_same_rotation_on_both_majorana_triplets(self):
        self.assertEqual(self.data["spatial_representation"], "R direct_sum R")
        self.assertEqual(self.data["diagonal_two_triplet_errors"],
                         [False, False, False])

    def test_global_spin_lift_descends_to_so3(self):
        self.assertEqual(self.data["2pi_single_triplet_spin_factor_signs"],
                         [-1, -1])
        self.assertEqual(self.data["2pi_total_spinor_sign"], 1)
        self.assertTrue(self.data["su2_central_element_acts_trivially"])
        self.assertTrue(self.data["representation_descends_to_SO3"])

    def test_scope_is_not_overstated(self):
        self.assertFalse(self.data["boost_generators_claimed"])
        self.assertFalse(self.data["spacetime_curvature_computed"])
        self.assertFalse(self.data["css_code_space_preservation_claimed"])


if __name__ == "__main__":
    unittest.main()

import unittest
from scripts.audit_t303g_two_fano_copies import audit

class T303gTwoFanoCopiesTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report=audit()
        cls.e=cls.report["exact"]

    def test_two_disjoint_complete_fano_planes(self):
        self.assertEqual(self.e["Fano_points_per_channel"],7)
        self.assertEqual(self.e["Fano_lines_per_channel"],7)
        self.assertEqual(self.e["tagged_points_total"],14)
        self.assertEqual(self.e["tagged_lines_total"],14)

    def test_independent_product_action(self):
        self.assertEqual(self.e["GL3_2_order_per_channel"],168)
        self.assertEqual(self.e["intrinsic_independent_product_order"],28224)

    def test_shared_normal_matching_reduces_to_diagonal(self):
        self.assertEqual(self.e["cross_channel_normal_matching_stabilizer"],168)
        self.assertEqual(self.e["line_stabilizer_per_channel"],24)
        self.assertEqual(self.e["fixed_chart_independent_product_order"],576)
        self.assertEqual(self.e["fixed_chart_matching_stabilizer"],24)

    def test_exchange_and_epistemic_boundary(self):
        self.assertTrue(self.e["channel_exchange_is_involution"])
        self.assertTrue(self.e["exchange_conjugates_factors"])
        self.assertTrue(self.e["frame_complement_relation_exact"])
        self.assertEqual(self.e["frame_complement_half_turn"],"diag(-1,-1,1)")
        self.assertEqual(self.e["frame_complement_spin_preimage_order"],4)
        self.assertTrue(self.e["two_complements_lift_to_spin_minus_one"])
        self.assertTrue(self.e["four_complements_lift_to_spin_plus_one"])
        self.assertEqual(self.report["epistemic"]["geometric_realization_of_arbitrary_independent_actions_by_continuous_panel_frames"],"OPEN")

if __name__=="__main__":
    unittest.main()

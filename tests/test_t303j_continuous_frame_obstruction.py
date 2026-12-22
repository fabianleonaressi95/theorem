import unittest
from scripts.audit_t303j_continuous_frame_obstruction import audit

class T303jContinuousFrameObstructionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report=audit()

    def test_four_complementary_panel_pairs(self):
        self.assertEqual(len(self.report["complementary_frame_pairs"]),4)

    def test_relative_frames_remain_in_so3_numerically(self):
        self.assertEqual(self.report["status"],"PASS")
        s=self.report["summary"]
        self.assertLess(s["max_relative_frame_SO3_orthogonality_residual"],1e-8)
        self.assertLess(s["max_relative_frame_SO3_determinant_residual"],1e-8)

    def test_finite_fano_group_obstruction_is_explicit(self):
        e=self.report["exact_finite_topology"]
        self.assertEqual(e["GL3_2_order"],168)
        self.assertTrue(e["continuous_map_from_connected_interval_to_GL3_2_is_constant"])

    def test_geometric_intertwiner_is_not_overclaimed(self):
        e=self.report["epistemic"]
        self.assertEqual(e["canonical_Jitterbug_to_GL3_2_intertwiner"],"OPEN")
        self.assertEqual(e["physical_spin_or_actuator_interpretation"],"OPEN")

if __name__=="__main__":
    unittest.main()

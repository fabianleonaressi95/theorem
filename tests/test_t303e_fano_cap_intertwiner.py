import unittest
from scripts.audit_t303e_fano_cap_intertwiner import audit

class T303eFanoCapIntertwinerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = audit()

    def test_frame_normal_selects_fano_cap_and_diagonal_line(self):
        r = self.report["exact"]
        self.assertEqual(self.report["status"], "PASS")
        self.assertEqual(r["Fano_points"], 7)
        self.assertEqual(r["Fano_lines"], 7)
        self.assertEqual(r["normal_sign_bit_parity"], 1)
        self.assertTrue(r["normal_map_is_complement_invariant"])
        self.assertTrue(r["both_parity_tetrahedra_map_bijectively_to_same_normal_cap"])

    def test_tetrahedron_edges_complete_on_diagonal_line(self):
        r = self.report["exact"]
        self.assertEqual(r["cap_vertices_per_parity_tetrahedron"], 4)
        self.assertEqual(r["tetrahedron_edges_per_parity_tetrahedron"], 6)
        self.assertEqual(r["diagonal_line_points"], 3)
        self.assertEqual(r["opposite_edge_pairs_per_diagonal_point"], 2)

    def test_s4_action_is_faithful_and_incidence_preserving(self):
        r = self.report["exact"]
        self.assertEqual(r["parity_preserving_signed_coordinate_group_order"], 24)
        self.assertEqual(r["induced_GL3_2_image_order"], 24)
        self.assertTrue(r["all_24_group_elements_preserve_Fano_incidence"])
        self.assertTrue(r["all_24_squared_group_laws_verified"])

    def test_complement_swaps_channels_and_preserves_normal_point(self):
        self.assertTrue(self.report["exact"]["two_channel_exchange_under_sign_complement"])

    def test_full_q6_group_and_physical_spin_remain_open(self):
        e = self.report["epistemic"]
        self.assertEqual(e["extension_to_full_independent_GL3_2_x_GL3_2_Q6_action"], "OPEN")
        self.assertEqual(e["physical_spinor_or_dynamical_interpretation"], "OPEN")

if __name__ == "__main__":
    unittest.main()

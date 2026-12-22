import unittest
from scripts.audit_t303e_fano_cap_intertwiner import audit

class T303eFanoCapIntertwinerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = audit()

    def test_exact_fano_quadrangle_and_edge_completion(self):
        r = self.report["exact"]
        self.assertEqual(self.report["status"], "PASS")
        self.assertEqual(r["Fano_points"], 7)
        self.assertEqual(r["Fano_lines"], 7)
        self.assertEqual(r["cap_vertices_per_parity_tetrahedron"], 4)
        self.assertEqual(r["tetrahedron_edges_per_parity_tetrahedron"], 6)
        self.assertEqual(r["diagonal_line_points"], 3)
        self.assertEqual(r["opposite_edge_pairs_per_diagonal_point"], 2)

    def test_s4_action_is_faithful_and_incidence_preserving(self):
        r = self.report["exact"]
        self.assertEqual(r["parity_preserving_signed_coordinate_group_order"], 24)
        self.assertEqual(r["induced_GL3_2_image_order"], 24)
        self.assertTrue(r["all_24_group_elements_preserve_Fano_incidence"])
        self.assertTrue(r["both_parity_actions_identical_after_complement_normalization"])

    def test_complement_swaps_channels_without_changing_cap_coordinate(self):
        self.assertTrue(self.report["exact"][
            "complement_exchanges_channels_with_identity_on_cap_coordinates"])

    def test_no_claim_of_full_q6_group_or_physical_spinor(self):
        e = self.report["epistemic"]
        self.assertEqual(e["identification_with_the_full_independent_GL3_2_x_GL3_2_Q6_action"],
                         "PARTIAL_SUBGROUP_ONLY")
        self.assertEqual(e["physical_spinor_or_dynamical_interpretation"], "OPEN")

if __name__ == "__main__":
    unittest.main()

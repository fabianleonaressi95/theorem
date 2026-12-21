import unittest
from scripts.audit_t302_vesica_triphase_jessen_panels import audit, phi_exact_certificate, three_phase_vesica_certificate, vesica_phase_panel_map

class T302VesicaTriphaseJessenPanelsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit(ds=0.03)

    def test_silver_ratio_is_the_half_angle_parameter(self):
        p = phi_exact_certificate()
        self.assertEqual(p["cos_phi_exact"], "-1/3")
        self.assertEqual(p["tan_phi_half_squared"], 2)
        self.assertEqual(p["silver_ratio"], "1+sqrt(2)")
        self.assertEqual(p["silver_ratio_minus_one"], "sqrt(2)=tan(phi/2)")
        self.assertAlmostEqual(p["phi_degrees_numeric"], 109.47122063449069, places=12)

    def test_three_phase_vesica_chord_and_spin_lift(self):
        v = three_phase_vesica_certificate()
        self.assertLess(v["phasor_sum_abs"], 1e-14)
        for d2 in v["pairwise_distance_squared_over_R_squared"]:
            self.assertAlmostEqual(d2, 3.0, places=14)
        self.assertEqual(v["spin_lift"]["q_cubed"], "-1")
        self.assertEqual(v["spin_lift"]["q_sixth"], "+1")

    def test_c6_vesica_phase_cycle_maps_to_six_q3_panels(self):
        p = vesica_phase_panel_map()
        self.assertEqual(len(p["panel_sign_cycle"]), 6)
        self.assertEqual(len(p["two_omitted_antipodal_panels"]), 2)
        self.assertTrue(p["C6_edges_are_Q3_contacts"])
        self.assertTrue(p["C3_phase_vertices_are_pairwise_Hamming_distance_2"])

    def test_jessen_vertex_landmarks_are_not_panel_dihedral(self):
        j = self.result["Jessen_landmarks"]
        self.assertEqual(j["t_one_third"]["tau"], "pi/6")
        self.assertEqual(j["t_two_thirds"]["tau"], "pi/2")
        self.assertEqual(j["completed_Jessen_solid_dihedral_cosine"], 0)
        self.assertEqual(self.result["Stachel_panel_angle_phi"]["cos_phi_exact"], "-1/3")

    def test_relative_panel_matrices_preserve_phi_on_gray_path(self):
        p = self.result["Gray_Jitterbug_panel_matrix_audit"]
        self.assertEqual(p["panel_count"], 8)
        self.assertEqual(p["joint_count"], 12)
        self.assertEqual(p["panel_contact_edges"], 12)
        self.assertLess(p["max_abs_phi_residual"], 1e-8)
        self.assertLess(p["max_relative_SO3_residual"], 1e-8)
        self.assertGreaterEqual(p["path_samples"], 2)

    def test_exact_representative_contact_certificate(self):
        c = self.result["exact_representative_contact_certificate"]
        self.assertEqual(c["normalized_normal_dot"], "-1/3")
        self.assertEqual(c["constraints_Q1=Q2=1_imply"], "A=B=1/2")
        self.assertEqual(c["classification"], "EXACT_ALGEBRAIC_REPRESENTATIVE_PLUS_GROUP_TRANSPORT")

if __name__ == "__main__":
    unittest.main()

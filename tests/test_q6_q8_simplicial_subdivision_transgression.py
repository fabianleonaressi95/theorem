import unittest
from scripts.audit_q6_q8_simplicial_subdivision_transgression import audit

class Q8SimplicialSubdivisionTransgressionTests(unittest.TestCase):
    def test_subdivision_cochain_map_and_b7_pairing(self):
        result = audit()
        self.assertEqual(result["status"], "PASS")
        sub = result["subdivision"]
        self.assertEqual(sub["boundary_chain_map_checks"], 160)
        self.assertEqual(sub["face_cochain_pushforward_checks_all_sections_channels"], 3840)
        self.assertEqual(sub["tetrahedron_d_eta_pushforward_equals_cubical_d_eta"], 2560)
        self.assertEqual(sub["tetrahedron_dB_pushforward_equals_cubical_dB"], 2560)
        self.assertEqual(sub["section_independent_3_defect_pushforward_checks"], 2560)
        self.assertEqual(sub["tetrahedron_d_eta_vs_dB_local_disagreements"], 640)
        bridge = result["B7_T386_7_chain_bridge"]
        self.assertEqual(bridge["section_pairing_checks"], 8)
        self.assertTrue(all(v["pairing_mod2"] == 0
                            for v in bridge["pairing_by_normalized_section"].values()))
        self.assertTrue(bridge["existing_chain_map_audit"]["chain_map"])

if __name__ == "__main__":
    unittest.main()

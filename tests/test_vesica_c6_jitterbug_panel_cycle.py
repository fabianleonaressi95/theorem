import unittest
from scripts.audit_vesica_c6_jitterbug_panel_cycle import VESICA_CYCLE, OMITTED_ANTIPODAL_PAIR, audit

class VesicaJitterbugPanelCycleTests(unittest.TestCase):
    def test_selected_six_panels_form_induced_cycle(self):
        result = audit()
        self.assertEqual(result["status"], "PASS")
        self.assertEqual(result["counts"]["Q3_panel_vertices"], 8)
        self.assertEqual(result["counts"]["selected_panels"], 6)
        self.assertEqual(result["counts"]["induced_edges"], 6)
        self.assertEqual(result["counts"]["selected_panel_degrees"], [2] * 6)
        self.assertTrue(result["checks"]["induced_edges_equal_cycle_edges"])
        self.assertTrue(result["checks"]["actual_panel_contact_graph_is_Q3"])
        self.assertEqual(result["actual_panel_incidence"]["panel_contact_edges"], 12)
        self.assertEqual(result["counts"]["contacts_to_omitted_panels"], 6)
        self.assertEqual(result["T143_to_Q3_quotient"]["distinct_panel_labels"], 2)
        self.assertTrue(result["T143_to_Q3_quotient"]["RGS_involution_xor_7_preserves_panel_fibre"])
        self.assertTrue(result["T143_to_Q3_quotient"]["Q6_complement_xor_63_flips_panel_label"])
        self.assertTrue(result["Q6_section_lift"]["constant_fibre_section_is_edge_preserving"])
        self.assertTrue(result["Q6_section_lift"]["base_antipode_xor_56_intertwined"])
        self.assertFalse(result["Q6_section_lift"]["full_complement_xor_63_intertwined"])

    def test_antipodal_involution_is_preserved(self):
        for i in range(6):
            self.assertEqual(VESICA_CYCLE[(i + 3) % 6], tuple(-x for x in VESICA_CYCLE[i]))
        self.assertEqual(OMITTED_ANTIPODAL_PAIR[1], tuple(-x for x in OMITTED_ANTIPODAL_PAIR[0]))

    def test_all_four_antipodal_deletions_give_a_six_cycle(self):
        self.assertEqual(audit()["counts"]["antipodal_pair_deletions_yielding_C6"], 4)

if __name__ == "__main__":
    unittest.main()

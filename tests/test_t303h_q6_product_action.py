import unittest
from scripts.audit_t303h_q6_product_action import audit

class T303hQ6ProductActionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report=audit()
        cls.e=cls.report["exact"]

    def test_full_q6_action_and_orbits(self):
        self.assertEqual(self.e["Q6_states"],64)
        self.assertEqual(self.e["orbit_sizes"],{
            "origin":1,"left_only":7,"right_only":7,"mixed":49})
        self.assertEqual(self.e["transitivity_reached"],{
            "origin":1,"left_only":7,"right_only":7,"mixed":49})

    def test_independent_fano_product(self):
        self.assertEqual(self.e["GL3_2_order_per_channel"],168)
        self.assertEqual(self.e["independent_product_order"],28224)
        self.assertEqual(self.e["independent_product_pairs_checked"],28224)
        self.assertEqual(self.e["Fano_lines_per_channel"],7)
        self.assertEqual(self.e["Fano_line_preservation_checks"],168)

    def test_exchange_semidirect_relation(self):
        self.assertTrue(self.e["channel_exchange_is_involution"])
        self.assertEqual(self.e["exchange_conjugation_checks"],28224*64)
        self.assertEqual(self.e["semidirect_extension_order"],56448)
        self.assertEqual(self.report["epistemic"][
            "realization_by_continuous_Jitterbug_panel_frames"],"OPEN")

if __name__=="__main__":
    unittest.main()

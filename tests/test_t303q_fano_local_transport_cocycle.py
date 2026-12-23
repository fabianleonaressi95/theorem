import unittest
from scripts.audit_t303q_fano_local_transport_cocycle import audit

class T303qTransportCocycleTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.r=audit()
    def test_single_channel_cocycle(self):
        x=self.r["single_channel_transport"]
        self.assertEqual(x["ordered_line_transitions"],49)
        self.assertEqual(x["triple_cocycle_checks"],343)
        self.assertEqual(x["projector_equivariance_checks"],147)
    def test_two_channel_product_cocycle(self):
        x=self.r["two_channel_transport"]
        self.assertEqual(x["ordered_local_pair_labels"],49)
        self.assertEqual(x["ordered_pair_transitions"],2401)
        self.assertEqual(x["pair_triple_cocycle_checks"],117649)
        self.assertTrue(x["channel_swap_compatibility"])
    def test_gauge_is_projector_invariant(self):
        self.assertIn("projectors are unchanged",self.r["gauge"]["effect"])
if __name__=="__main__": unittest.main()

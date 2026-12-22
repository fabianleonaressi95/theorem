import unittest
from scripts.audit_t303p_seven_local_fano_decompositions import audit

class T303pSevenLocalFanoTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report=audit()

    def test_seven_lines_and_local_splits(self):
        r=self.report["local_decomposition"]
        self.assertEqual(self.report["fano_geometry"]["lines"],7)
        self.assertEqual(r["certified_lines"],7)
        self.assertTrue(r["all_projector_identities_exact"])
        self.assertEqual(r["stabilizer_checks"],168)

    def test_pairwise_local_plane_relations(self):
        r=self.report["relations_between_local_planes"]
        self.assertEqual(r["unordered_line_pairs"],21)
        self.assertEqual(r["intersection_dimension"],0)
        self.assertEqual(r["trace_of_projector_product"],"4/9 for every distinct line pair")

    def test_two_independent_channels(self):
        r=self.report["two_channel_product"]
        self.assertEqual(r["group_order"],28224)
        self.assertEqual(r["local_line_pairs"],49)
        self.assertEqual(r["pair_stabilizer_order"],576)

if __name__=="__main__": unittest.main()

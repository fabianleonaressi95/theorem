import unittest
from scripts.audit_geom_naressi_34_geometric_majorana_reflection import audit

class TestGeomNaressi34(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.r=audit()
    def test_completed_reflection_is_so6_involution(self):
        self.assertEqual(self.r["completed_reflection_square"],"I6")
        self.assertEqual(self.r["completed_reflection_det"],1)
        self.assertTrue(self.r["completed_reflection_symmetric"])
        self.assertTrue(self.r["seam_invariant"])
    def test_majorana_intertwiner(self):
        self.assertTrue(self.r["matches_compensator_reflection_on_3plane"])
        self.assertEqual(self.r["adapted_eigenvalues_cplus_cminus_n"],[1,-1,-1])
        self.assertEqual(self.r["logical_X_square"],"I8")
    def test_distinguish_bb31_complex_structure(self):
        self.assertEqual(self.r["BB31_E_square"],"-I6")
        self.assertEqual(self.r["Q_channel_swap_det"],-1)
    def test_spin_base_scope(self):
        self.assertEqual(self.r["w2_full_RP2"],"nonzero a^2")
        self.assertEqual(self.r["w2_restricted_base"],"zero")

if __name__=="__main__": unittest.main()

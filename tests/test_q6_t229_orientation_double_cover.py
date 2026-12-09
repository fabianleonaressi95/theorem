import unittest
from audits.q6_t229_orientation_double_cover import audit

class T229OrientationDoubleCoverTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.r=audit()
    def test_cells_and_links(self):
        self.assertEqual(self.r["f_vector"],(40,180,120))
        self.assertEqual(self.r["vertex_links"],"40 copies of C9")
        self.assertTrue(self.r["connected"])
    def test_deck_action(self):
        self.assertTrue(self.r["orientation_cover"])
        self.assertEqual(self.r["deck_involution"],"fixed-point-free, order 2")
        self.assertTrue(self.r["deck_reverses_fundamental_class"])
    def test_genus(self):
        self.assertTrue(self.r["orientable"])
        self.assertEqual(self.r["orientable_genus"],11)
    def test_integral_homology(self):
        self.assertEqual((self.r["H0"],self.r["H1"],self.r["H2"]),("Z","Z^22","Z"))
        self.assertEqual(self.r["H1_snf_rank"],119)
        self.assertEqual(self.r["H1_snf_invariants"].count(1),119)

if __name__=="__main__": unittest.main()

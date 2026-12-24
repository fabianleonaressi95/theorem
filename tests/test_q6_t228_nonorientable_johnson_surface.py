import unittest
from audits.q6_t228_nonorientable_johnson_surface import audit


class T228NonorientableJohnsonSurfaceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_exact_f_vector_and_edge_incidence(self):
        self.assertEqual(self.result["f_vector"], (20, 90, 60))
        self.assertEqual(self.result["edge_incidence"], "2 on every edge")

    def test_all_vertex_links_are_single_cycles(self):
        self.assertTrue(self.result["connected_closed_2_manifold"])
        self.assertEqual(self.result["vertex_links"], "20 copies of C9")

    def test_mixed_top_star_face_system(self):
        self.assertEqual(self.result["top_faces"], 30)
        self.assertEqual(self.result["star_faces"], 30)

    def test_nonorientability_and_genus(self):
        self.assertFalse(self.result["orientable"])
        self.assertEqual(self.result["nonorientable_genus"], 12)

    def test_integral_smith_certificate(self):
        self.assertEqual(self.result["boundary2_snf"]["rank"], 60)
        self.assertEqual(self.result["boundary2_snf"]["invariants"].count(1), 59)
        self.assertEqual(self.result["boundary2_snf"]["invariants"].count(2), 1)
        self.assertEqual(self.result["integral_homology"]["H1"], "Z^11 + Z/2")
        self.assertEqual(self.result["integral_homology"]["H2"], "0")


if __name__ == "__main__":
    unittest.main()

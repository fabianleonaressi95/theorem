import unittest
from audits.q6_t227_johnson_interface_filling import audit


class T227JohnsonInterfaceFillingTests(unittest.TestCase):
    def test_exact_f_vector_and_edge_incidence(self):
        result = audit()
        self.assertEqual(result["f_vector"], (20, 90, 60))
        self.assertEqual(result["edge_face_incidence"],
                         "exactly 2 for every edge")

    def test_vertex_links_are_singular_not_surface_links(self):
        result = audit()
        self.assertFalse(result["is_2_manifold"])
        self.assertEqual(
            result["vertex_links"],
            "20 copies of C3 disjoint-union C3 disjoint-union C3")

    def test_integral_homology_certificate(self):
        result = audit()
        self.assertEqual(result["incidence_graph"]["cycle_rank"], 26)
        self.assertEqual(result["integral_homology"]["H1"], "Z^26")
        self.assertEqual(result["integral_homology"]["H2"], "Z^15")
        self.assertEqual(result["euler_characteristic"], -10)


if __name__ == "__main__":
    unittest.main()

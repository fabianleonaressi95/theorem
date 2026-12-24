import unittest
from q6_heawood_normalized_laplacian_intertwiner import audit

class T373Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.c = audit()

    def test_graph_counts_and_degrees(self):
        c = self.c
        self.assertEqual((c["line_count"], c["state_count"]), (7, 56))
        self.assertEqual((c["source_vertex_count"], c["source_edge_count"]), (63, 168))
        self.assertEqual((c["target_vertex_count"], c["target_edge_count"]), (14, 21))
        self.assertEqual(c["fiber_sizes"], [8] * 7)
        self.assertEqual(c["source_line_degrees"], [24])
        self.assertEqual(c["source_state_degrees"], [3])
        self.assertEqual(c["target_degrees"], [3])
        self.assertTrue(c["degree_certificate"])

    def test_isometry_and_intertwining(self):
        c = self.c
        self.assertEqual(c["J_nonzero_entries"], 63)
        self.assertTrue(c["J_is_isometry"])
        self.assertTrue(c["exact_radical_scalar_certificate"])
        self.assertTrue(c["line_coefficient_numeric_check"])
        self.assertTrue(c["state_coefficient_numeric_check"])
        self.assertTrue(c["intertwines_normalized_laplacians"])

    def test_fiber_fluctuations_and_spectrum(self):
        c = self.c
        self.assertEqual(c["orthogonal_complement_dimension"], 49)
        self.assertTrue(c["orthogonal_complement_annihilated"])
        self.assertEqual(sum(m for _, m in c["normalized_laplacian_spectrum"]), 63)

if __name__ == "__main__":
    unittest.main()

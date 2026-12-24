import unittest
from scripts.audit_q6_su2_link_laplacian import audit

class TestQ6SU2LinkLaplacian(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = audit()

    def test_q6_cell_counts_and_spinor_dimension(self):
        r = self.result
        self.assertEqual(r["configuration_vertices"], 64)
        self.assertEqual(r["lifted_dimension_complex"], 128)
        self.assertEqual(r["Q6_edges"], 192)
        self.assertEqual(r["Q6_square_faces"], 240)

    def test_links_are_unitary_and_reverse(self):
        self.assertLess(self.result["max_link_unitarity_error"], 1e-12)
        self.assertLess(self.result["max_reverse_link_error"], 1e-12)

    def test_square_holonomy_is_computed_not_assumed_flat(self):
        r = self.result
        self.assertEqual(r["square_holonomy_count"], 240)
        self.assertGreater(r["square_holonomy_nontrivial_count"], 0)

    def test_covariant_laplacian(self):
        r = self.result
        self.assertLess(r["covariant_laplacian_hermitian_error"], 1e-12)
        self.assertTrue(r["covariant_laplacian_nonnegative_within_tolerance"])

if __name__ == "__main__":
    unittest.main()

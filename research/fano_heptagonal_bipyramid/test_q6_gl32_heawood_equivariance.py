import unittest
from q6_gl32_heawood_equivariance import audit


class T374GL32EquivarianceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.certificate = audit()

    def test_full_general_linear_group_order(self):
        self.assertEqual(self.certificate["group_order"], 168)
        self.assertEqual(self.certificate["invertible_3x3_binary_matrices"], 168)

    def test_transitive_actions_and_stabilizers(self):
        c = self.certificate
        self.assertEqual(c["point_orbit_size"], 7)
        self.assertEqual(c["line_orbit_size"], 7)
        self.assertEqual(c["point_stabilizer_sizes"], [24])
        self.assertEqual(c["line_stabilizer_sizes"], [24])

    def test_delta_and_fiber_equivariance(self):
        self.assertEqual(self.certificate["state_delta_equivariance_checks"], 168 * 56)

    def test_all_incidence_edges_are_equivariant(self):
        self.assertEqual(self.certificate["expanded_incidence_equivariance_checks"], 168 * 168)
        self.assertTrue(self.certificate["full_GL32_preserves_Fano_lines"])
        self.assertTrue(self.certificate["full_GL32_preserves_expanded_Q6_incidence"])

    def test_isometric_lift_and_normalized_laplacians_are_equivariant(self):
        c = self.certificate
        self.assertTrue(c["J_equivariant"])
        self.assertTrue(c["normalized_adjacency_intertwiner_GL32_equivariant"])
        self.assertTrue(c["normalized_laplacian_intertwiner_GL32_equivariant"])


if __name__ == "__main__":
    unittest.main()

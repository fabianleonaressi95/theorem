import unittest
from scripts.audit_fps_q6_dirac_link_transport import build_audit

class TestFPSQ6DiracLinkTransport(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r=build_audit()

    def test_graph_and_spinor_dimensions(self):
        r=self.r
        self.assertEqual(r["configuration_vertices"],64)
        self.assertEqual(r["Q6_edges"],192)
        self.assertEqual(r["Q6_square_faces"],240)
        self.assertEqual(r["spinor_fibre_dimension"],4)
        self.assertEqual(r["lifted_dimension_complex"],256)

    def test_transport_and_energy_operator(self):
        r=self.r
        self.assertLess(r["max_reverse_inverse_residual"],1e-10)
        self.assertLess(r["covariant_energy_matrix_hermiticity_residual"],1e-8)
        self.assertTrue(r["positive_semidefinite_within_tolerance"])

    def test_curvature_is_not_assumed_flat(self):
        self.assertEqual(len(self.r["square_holonomy_distances"]),240)
        self.assertGreater(self.r["nontrivial_square_holonomies"],0)

if __name__=="__main__":
    unittest.main()

import unittest
import numpy as np

from scripts.audit_t170_extended_jitterbug_barycentric_gradient import (
    R, audit, kiper_edge_audit, cardan_and_hexagon_audit,
    t098_face_audit, octahedral_tilt, direct_tilt, similarity_scale_fit,
)


class TestT170ExtendedJitterbugBarycentricGradient(unittest.TestCase):
    def test_kiper_symmetry_all_twelve_edges(self):
        rows = kiper_edge_audit()
        self.assertEqual(len(rows), 12)
        for row in rows:
            self.assertLess(row["reflection_residual"], 2e-10)
            self.assertLess(row["edge_fixed_residual"], 2e-10)
            self.assertLess(row["equal_radius_residual"], 2e-10)
            self.assertAlmostEqual(row["radius"], R/np.sqrt(6.0), places=9)

    def test_cardan_points_and_regular_hexagons(self):
        rows = cardan_and_hexagon_audit()
        self.assertEqual(len(rows), 8)
        for row in rows:
            self.assertLess(row["max_radius_error"], 2e-10)
            self.assertLess(row["max_hex_side_error"], 2e-10)
            self.assertLess(row["max_planarity_error"], 2e-10)

    def test_t098_facewise_gradient_barycentre(self):
        rows = t098_face_audit()
        self.assertEqual(len(rows), 24)
        for row in rows:
            self.assertLess(row["positive_centroid_error"], 2e-10)
            self.assertLess(row["paired_centroid_separation_error"], 2e-10)
            self.assertLess(row["mean_gradient_error"], 2e-10)
            self.assertLess(row["edge_length_error"], 2e-10)

    def test_exponential_tilt_closed_form(self):
        g=np.array([0.7,-1.1,0.4])
        for tau in (-0.8,0.0,0.6,1.2):
            c1,S1=octahedral_tilt(g,tau)
            c2,S2=direct_tilt(g,tau)
            self.assertTrue(np.allclose(c1,c2,atol=2e-10))
            self.assertTrue(np.allclose(S1,S2,atol=2e-10))
            eps=1e-6
            derivative=(octahedral_tilt(g,tau+eps)[0]-octahedral_tilt(g,tau-eps)[0])/(2*eps)
            self.assertTrue(np.allclose(derivative,S1@g,atol=2e-7))
        c0,S0=octahedral_tilt(g,0.0)
        self.assertTrue(np.allclose(c0,0.0,atol=1e-12))
        self.assertTrue(np.allclose(S0,(R**2/9)*np.eye(3),atol=1e-12))

    def test_similarity_common_scale_and_negative_control(self):
        base=np.array([[1.,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]])
        theta=0.37
        Q=np.array([[np.cos(theta),-np.sin(theta),0],[np.sin(theta),np.cos(theta),0],[0,0,1]])
        moved=2.4*(base@Q.T)+np.array([3.,-2.,1.])
        good=similarity_scale_fit(base,moved)
        self.assertAlmostEqual(good["scale"],2.4,places=10)
        self.assertLess(good["max_relative"],1e-12)
        bad=similarity_scale_fit(base,base@np.diag([2.0,1.0,0.7]))
        self.assertGreater(bad["max_relative"],1e-2)

    def test_full_audit_summary(self):
        result=audit()
        self.assertEqual(result["kiper_edge_symmetry"]["count"],12)
        self.assertEqual(result["t098"]["face_edge_pairs"],24)
        self.assertEqual(result["cardan_hexagon"]["face_count"],8)
        self.assertLess(result["exponential_tilt"]["max_covariance_error"],2e-10)


if __name__ == "__main__":
    unittest.main()

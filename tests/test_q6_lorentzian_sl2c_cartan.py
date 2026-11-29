import unittest

import numpy as np

from scripts.audit_q6_lorentzian_sl2c_cartan import (
    ETA,
    audit,
    build_lorentzian_links,
)
from scripts.audit_q6_ivm_psu_spinor import q6_edges


class Q6LorentzianSL2CCartanTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = build_lorentzian_links()
        cls.report = audit()

    def test_t163_frame_and_q6_edge_causality(self):
        frame = self.data["frame"]
        self.assertEqual(frame.shape, (4, 6))
        self.assertTrue(np.allclose(frame @ frame.T, np.eye(4), atol=1e-12))
        self.assertGreater(self.data["min_minor"], 1e-10)
        for g, h, _axis in q6_edges():
            edge = self.data["coordinates"][h] - self.data["coordinates"][g]
            self.assertLess(float(edge @ ETA @ edge), 0.0)

    def test_global_sl2c_edge_links_and_lorentz_representation(self):
        for (g, h), A in self.data["spin_links"].items():
            self.assertLess(abs(np.linalg.det(A) - 1.0), 1e-10)
            L = self.data["links"][(g, h)]
            self.assertLess(np.linalg.norm(L.T @ ETA @ L - ETA), 1e-9)
            self.assertGreater(np.linalg.det(L), 0.0)
            self.assertGreater(L[0, 0], 0.0)
            reverse = self.data["spin_links"][(h, g)]
            self.assertLess(np.linalg.norm(reverse @ A - np.eye(2)), 1e-10)

    def test_all_faces_and_cube_bianchi(self):
        report = self.report
        self.assertEqual(report["carrier"]["square_faces"], 240)
        self.assertEqual(report["carrier"]["coordinate_3_cubes"], 160)
        self.assertTrue(report["face_cartan"]["all_faces_have_nonzero_curvature"])
        self.assertTrue(report["face_cartan"]["all_faces_have_nonzero_torsion"])
        self.assertTrue(report["cubical_bianchi"]["all_residuals_below_1e-8"])

    def test_full_sl2c_gauge_covariance(self):
        report = self.report["full_SL2C_gauge_covariance"]
        self.assertLess(report["face_holonomy_gauge_covariance_max"], 1e-8)
        self.assertLess(report["face_torsion_gauge_covariance_max"], 1e-8)
        self.assertLess(report["gauged_cube_bianchi_max"], 1e-8)


if __name__ == "__main__":
    unittest.main()

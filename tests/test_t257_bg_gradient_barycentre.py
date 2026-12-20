import json
import unittest
from pathlib import Path

import numpy as np

from scripts.audit_t257_bg_gradient_barycentre import OUT_JSON, OUT_NPY, main


class T257BGGradientBarycentreTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        main()
        cls.report = json.loads(OUT_JSON.read_text())

    def test_audit_passes(self):
        self.assertEqual(self.report["verification"]["result"], "PASS")
        self.assertTrue(all(self.report["checks"].values()))

    def test_t098_exact_identities_are_preserved(self):
        t098 = self.report["t098_two_circle_gradient_barycentre"]
        self.assertEqual(t098["status"], "EXACT_CERTIFICATE")
        self.assertTrue(t098["t098_face_law"]["boundary_mean_gradient_identity"])
        self.assertTrue(t098["t098_face_law"]["two_circle_reflection_and_barycentre_separation"])
        self.assertLess(t098["p1_gradient"]["max_abs_gradient_error"], 1e-12)

    def test_q6_p1_projection_is_explicit_and_affine_exact(self):
        proj = self.report["q6_t162_barycentric_p1_vs_six_neighbour"]["p1_projection_matrix"]
        self.assertEqual(proj["shape"], [128, 64])
        self.assertLess(proj["linearity_residual"], 1e-10)
        self.assertLess(proj["affine_residual"], 1e-9)
        mat = np.load(OUT_NPY)
        self.assertEqual(mat.shape, (128, 64))

    def test_nonaffine_operator_defect_is_reported(self):
        bridge = self.report["q6_t162_barycentric_p1_vs_six_neighbour"]["nonaffine_bridge"]
        self.assertGreater(bridge["max_operator_residual"], 1e-6)

    def test_t146_structural_chain_checks_are_consumed(self):
        t146 = self.report["t146_dodecahedron_q6_dual_barycentre"]
        self.assertTrue(t146["all_structural_checks_pass"])
        self.assertLess(t146["dodecahedron_q6_edge_chain_boundary_residual"], 1e-9)
        self.assertLess(t146["q6_cubical_boundary_squared_zero_residual"], 1e-9)

    def test_external_laplacian_dependency_is_not_overclaimed(self):
        ext = self.report["external_t144_t145_t146_vesica_laplacian"]
        self.assertEqual(ext["status"], "TO_RECOVER_EXTERNAL_BRANCH")
        self.assertIn("T144-vesica-q6-dirichlet-commutator", ext["records"])


if __name__ == "__main__":
    unittest.main()

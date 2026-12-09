"""Regression tests for the 64-TG / T098 gradient-barycentre bridge."""
import unittest

import numpy as np

from scripts.audit_64tg_t098_gradient_barycentre_bridge import audit


class Test64TGT098GradientBarycentreBridge(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = audit()

    def test_barycentre_grid_and_central_inversion(self):
        result = self.report["barycentre_grid"]
        self.assertTrue(result["bijection_to_4x4x4"])
        self.assertEqual(result["ivm_A_count"], 20)
        self.assertEqual(result["ivm_B_count"], 20)
        self.assertEqual(result["middle_count"], 24)
        self.assertEqual(result["central_inversion_pairs"], 20)

    def test_exact_tetrahedral_covariance(self):
        result = self.report["tetrahedral_moments"]
        self.assertEqual(result["uniform_covariance_over_a2"], "I_3/160")
        self.assertLess(result["max_abs_covariance_error_at_a_1"], 1e-12)

    def test_p1_gradient_reproduces_affine_coordinates(self):
        result = self.report["p1_gradient"]
        self.assertTrue(result["affine_coordinate_fields_reproduced_on_all_64_tetrahedra"])
        self.assertLess(result["max_abs_gradient_error"], 1e-12)

    def test_t098_facewise_gradient_boundary_identity(self):
        result = self.report["t098_face_law"]
        self.assertEqual(result["triangular_faces_audited"], 256)
        self.assertTrue(result["boundary_mean_gradient_identity"])
        self.assertLess(result["max_abs_face_gradient_error"], 1e-12)

    def test_t098_reflected_barycentre_identity(self):
        result = self.report["t098_face_law"]
        self.assertTrue(result["two_circle_reflection_and_barycentre_separation"])
        self.assertLess(result["max_abs_reflection_error"], 1e-12)
        self.assertIn("not asserted to be a physical mesh face", result["scope"])

    def test_physical_extension_is_not_overclaimed(self):
        status = self.report["epistemic_status"]
        self.assertEqual(status["T098_facewise_two_circle_identities"], "EXACT")
        self.assertEqual(status["nonlinear_field_reconstruction_from_measured_data"], "NOT_TESTED")
        self.assertEqual(status["physical_identification_of_negative_branch"], "MODEL_DEPENDENT")


if __name__ == "__main__":
    unittest.main()

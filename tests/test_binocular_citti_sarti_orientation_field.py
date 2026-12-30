import unittest
import numpy as np

from scripts.audits.binocular_citti_sarti_orientation_field import METHODS, run


class BinocularOrientationFieldTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = run()

    def test_three_smooth_fields_cover_full_patch(self):
        fields = self.result["fields"]
        self.assertEqual([item["field"] for item in fields],
                         ["constant", "radial", "swirl"])
        for item in fields:
            self.assertEqual(item["sample_count"], 25)
            self.assertEqual(len(item["samples"]), 25)

    def test_all_methods_have_finite_bounded_field_gates(self):
        for field in self.result["fields"]:
            for method in METHODS:
                values = field["weighted_mean_gates"][method]
                for key in ("mean_orientation_gate", "mean_combined_gate"):
                    self.assertTrue(np.isfinite(values[key]))
                    self.assertGreaterEqual(values[key], 0.0)
                    self.assertLessEqual(values[key], 1.0)

    def test_every_sample_has_finite_residuals_and_gates(self):
        for field in self.result["fields"]:
            for sample in field["samples"]:
                self.assertGreater(sample["weight"], 0.0)
                for method in METHODS:
                    values = sample["methods"][method]
                    for key in ("forward_residual_rad", "reverse_residual_rad",
                                "orientation_gate", "panum_gate",
                                "combined_gate"):
                        self.assertTrue(np.isfinite(values[key]))
                    self.assertGreaterEqual(values["combined_gate"], 0.0)
                    self.assertLessEqual(values["combined_gate"], 1.0)

    def test_eye_swap_preserves_aggregated_combined_gates(self):
        for field, residuals in self.result["swap_aggregate_residuals"].items():
            for method in METHODS:
                self.assertLess(residuals[method], 1e-12)

    def test_patch_geometry_and_illustrative_widths_are_explicit(self):
        geometry = self.result["geometry"]
        self.assertEqual(geometry["patch_grid"], [5, 5])
        self.assertEqual(geometry["interocular_baseline_m"], 0.064)
        self.assertEqual(geometry["scene_depth_m"], 0.95)
        self.assertEqual(geometry["panum_sigma_arcmin_illustrative"], 5.0)
        self.assertEqual(geometry["orientation_sigma_degrees_illustrative"], 3.0)


if __name__ == "__main__":
    unittest.main()

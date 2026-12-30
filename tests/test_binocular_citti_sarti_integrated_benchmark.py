import unittest
import numpy as np

from scripts.audits.binocular_citti_sarti_integrated_benchmark import (
    run,
    disparity_at,
)


class IntegratedBinocularCittiSartiTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.result = run()

    def test_horopter_pair_has_negligible_endpoint_disparity(self):
        pair = self.result["horopter_pair"]
        self.assertLess(np.linalg.norm(pair["source_disparity"]), 1e-10)
        self.assertLess(np.linalg.norm(pair["target_disparity"]), 1e-8)

    def test_off_horopter_pair_has_larger_disparity(self):
        h = np.linalg.norm(self.result["horopter_pair"]["target_disparity"])
        o = np.linalg.norm(self.result["off_horopter_pair"]["target_disparity"])
        self.assertGreater(o, h + 1e-5)
        ratio = self.result["off_horopter_pair"]["gated_to_monocular_ratio"]
        self.assertGreater(ratio, 0.0)
        self.assertLess(ratio, 1.0)

    def test_panum_gate_attenuates_monocular_baseline(self):
        for key in ("horopter_pair", "off_horopter_pair"):
            pair = self.result[key]
            self.assertGreater(pair["monocular_product_baseline"], 0.0)
            self.assertGreaterEqual(pair["binocular_gated_kernel"], 0.0)
            self.assertLessEqual(
                pair["binocular_gated_kernel"],
                pair["monocular_product_baseline"] * (1.0 + 1e-12)
            )

    def test_eye_swap_and_endpoint_gate_formula(self):
        self.assertLess(self.result["eye_swap_residual"], 1e-12)
        self.assertLess(self.result["ratio_formula_residual"], 1e-12)

    def test_monocular_solver_mass_and_density(self):
        solver = self.result["monocular_solver"]
        self.assertLess(solver["mass_error"], 1e-12)
        self.assertGreaterEqual(solver["minimum_density"], -1e-14)
        self.assertTrue(np.isfinite(solver["boundary_cell_mass_fraction"]))

    def test_oblique_scene_has_nontrivial_interocular_orientation_residual(self):
        pair = self.result["oblique_pair"]
        source = abs(pair["source_orientation_transport"]["left_to_right_residual_rad"])
        target = abs(pair["target_orientation_transport"]["left_to_right_residual_rad"])
        self.assertGreater(max(source, target), 1e-6)
        self.assertLess(
            self.result["orientation_transport_reciprocity_residual_rad"], 1e-10
        )

    def test_orientation_gate_attenuates_oblique_pair(self):
        pair = self.result["oblique_pair"]
        self.assertGreater(pair["panum_to_monocular_ratio"], 0.0)
        self.assertLess(pair["orientation_gate_ratio"], 1.0)
        self.assertLess(
            pair["combined_to_monocular_ratio"],
            pair["panum_to_monocular_ratio"]
        )
        self.assertLessEqual(
            pair["binocular_panum_orientation_kernel"],
            pair["binocular_panum_kernel"] * (1.0 + 1e-12)
        )

    def test_oblique_eye_swap_is_invariant(self):
        self.assertLess(self.result["oblique_eye_swap_residual"], 1e-9)

    def test_three_tangent_identifications_are_reported(self):
        pair = self.result["oblique_pair"]
        source = pair["source_tangent_identifications"]
        target = pair["target_tangent_identifications"]
        methods = ("levi_civita", "direct_projection", "gnomonic_chart")
        for method in methods:
            self.assertTrue(np.isfinite(source[method + "_residual_rad"]))
            self.assertTrue(np.isfinite(target[method + "_residual_rad"]))
            self.assertGreaterEqual(
                pair["tangent_identification_gates"][method]["orientation_gate_ratio"],
                0.0
            )
            self.assertLessEqual(
                pair["tangent_identification_gates"][method]["orientation_gate_ratio"],
                1.0
            )
        self.assertAlmostEqual(
            source["levi_civita_residual_rad"],
            pair["source_orientation_transport"]["left_to_right_residual_rad"],
            places=12
        )

    def test_tangent_identification_comparison_is_eye_swap_symmetric(self):
        pair = self.result["oblique_pair"]
        swapped = self.result["oblique_swapped_pair"]
        for method in ("levi_civita", "direct_projection", "gnomonic_chart"):
            a = pair["tangent_identification_gates"][method]["combined_score"]
            b = swapped["tangent_identification_gates"][method]["combined_score"]
            self.assertLess(abs(a - b), 1e-8)

    def test_orientation_sweep_covers_multiple_directions_and_depths(self):
        sweep = self.result["orientation_sweep"]
        self.assertEqual(len(sweep), 6)
        for sample in sweep:
            self.assertEqual(set(sample["gate_ratios"]), {
                "levi_civita", "direct_projection", "gnomonic_chart"
            })
            for value in sample["gate_ratios"].values():
                self.assertTrue(np.isfinite(value))
                self.assertGreaterEqual(value, 0.0)
                self.assertLessEqual(value, 1.0)
        ys = {round(sample["target_m"][1], 6) for sample in sweep}
        zs = {round(sample["target_m"][2], 6) for sample in sweep}
        self.assertGreaterEqual(len(ys), 4)
        self.assertGreaterEqual(len(zs), 3)


if __name__ == "__main__":
    unittest.main()

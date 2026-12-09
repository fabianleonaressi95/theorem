import json
import math
import unittest
from pathlib import Path

from scripts.audit_rgs_q6_defect_scaling import analyze, ols


class RgsQ6DefectScalingTests(unittest.TestCase):
    def test_ols_recovers_affine_data(self):
        fit = ols([1, 2, 3, 4], [3, 5, 7, 9])
        self.assertAlmostEqual(fit["slope"], 2.0)
        self.assertAlmostEqual(fit["intercept"], 1.0)
        self.assertAlmostEqual(fit["r_squared"], 1.0)

    def test_archive_report_scaling_diagnostics(self):
        root = Path(__file__).resolve().parents[1]
        source_path = root / "reports/RGS_Q6_DEFECT_CROSS_CHANNEL_TRANSPORT_N8_2026-12-05.json"
        source = json.loads(source_path.read_text(encoding="utf-8"))
        result = analyze(source)
        self.assertEqual(result["levels_used"], [2, 3, 4, 5, 6, 7, 8])
        self.assertEqual([x["channel"] for x in result["channels"]], [1, 2, 3])
        for channel in result["channels"]:
            self.assertEqual(len(channel["window_power_exponents"]), 4)
            self.assertTrue(all(b > a for a, b in zip(
                channel["singular_values"], channel["singular_values"][1:]
            )))
            self.assertTrue(all(b > a for a, b in zip(
                channel["sigma_over_n"], channel["sigma_over_n"][1:]
            )))
        exponents = [c["global_power_fit"]["exponent"] for c in result["channels"]]
        self.assertTrue(all(math.isfinite(x) for x in exponents))
        self.assertLess(result["relative_coupling"]["values"][-1],
                        result["relative_coupling"]["values"][0])
        self.assertIn("NO_ASYMPTOTIC_OR_CONTINUUM_CLAIM", result["status"])

    def test_rejects_missing_refinement_level(self):
        source = {
            "levels": [{"n": 2, "cross_singular_values_descending": [1, 1, 1],
                        "relative_cross_coupling": 0.1}],
            "adjacent_level_transport": [],
            "archive_sha256": {},
        }
        with self.assertRaises(ValueError):
            analyze(source)


if __name__ == "__main__":
    unittest.main()

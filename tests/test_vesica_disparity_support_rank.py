"""Regression tests for the disparity-stratified Q6 support/rank audit."""
import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPT = ROOT / "scripts" / "audit_vesica_disparity_support_rank.py"
RESULT = ROOT / "audits" / "VESICA_DISPARITY_SUPPORT_RANK.json"


class DisparitySupportRankAuditTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        subprocess.run([sys.executable, str(SCRIPT)], cwd=ROOT, check=True,
                       capture_output=True, text=True)
        cls.data = json.loads(RESULT.read_text())

    def test_three_disparity_strata_share_one_fixed_grid(self):
        self.assertEqual(self.data["grid"]["n_points"], 25 * 17 * 25)
        self.assertEqual(len(self.data["regimes"]), 3)
        sizes = [v["C1_sphere"]["n_points"]
                 for v in self.data["regimes"].values()]
        self.assertEqual(sizes, [10625 // 3 + 1, 10625 // 3, 10625 // 3])

    def test_joint_support_and_centered_rank_bounds(self):
        for regime in self.data["regimes"].values():
            for key in ("C1_sphere", "C6_band_sensitivity"):
                m = regime[key]["joint_support"]
                rank = regime[key]["mixed_design_rank_centered"]
                self.assertGreaterEqual(m, 1)
                self.assertLessEqual(m, 64)
                self.assertLessEqual(rank, min(49, m - 1))
                self.assertEqual(len(regime[key]["singular_values_49"]), 49)

    def test_entropy_and_effective_support_are_consistent(self):
        import math
        for regime in self.data["regimes"].values():
            result = regime["C1_sphere"]
            self.assertGreaterEqual(result["joint_entropy_bits"], 0.0)
            self.assertLessEqual(result["joint_entropy_bits"], 6.0 + 1e-12)
            self.assertAlmostEqual(
                result["effective_joint_support_2_pow_H"],
                2 ** result["joint_entropy_bits"], places=8)

    def test_exact_algebraic_dimension_is_not_relabelled(self):
        self.assertIn("EXACT_CERTIFICATE",
                      self.data["interpretation"]["algebraic_q6"])
        self.assertIn("OPEN",
                      self.data["interpretation"]["continuous_manifold_or_physiological_limit"])


if __name__ == "__main__":
    unittest.main()

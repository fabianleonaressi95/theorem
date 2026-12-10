import unittest
import numpy as np

from scripts.audits.q6_track_b_relative_metro_cochain_transfer import (
    audit_transfer, build_whitney_extension,
)


class RelativeMetroCochainTransferTests(unittest.TestCase):
    def test_exact_cubical_to_fan_cochain_map(self):
        ops = build_whitney_extension()
        self.assertEqual(ops["E0"].shape, (304, 64))
        self.assertEqual(ops["E1"].shape, (1152, 192))
        self.assertEqual(ops["E2"].shape, (960, 240))
        self.assertEqual(ops["cochain_defect_d0"], 0.0)
        self.assertEqual(ops["cochain_defect_d1"], 0.0)

    def test_degree_one_extension_preserves_core_edges(self):
        ops = build_whitney_extension()
        y = np.arange(192, dtype=float)[:, None]
        extended = ops["E1"] @ y
        np.testing.assert_array_equal(extended[:192, 0], y[:, 0])

    def test_report_does_not_claim_metric_isometry(self):
        report = audit_transfer()
        self.assertEqual(report["status"], "EXACT_COCHAIN_MAP")
        self.assertIn("No metric-isometry claim", " ".join(report["limitations"]))


if __name__ == "__main__":
    unittest.main()

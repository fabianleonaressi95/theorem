import unittest
import numpy as np

from scripts.audits.q6_track_b_relative_metro_cochain_transfer import (
    audit_prefix_ranks, audit_transfer, build_relative_edge_filtration,
    build_whitney_extension,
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


    def test_relative_edge_filtration_and_prefix_restrictions(self):
        edge_data = build_relative_edge_filtration()
        self.assertEqual(edge_data["vertex_count"], 6896)
        self.assertEqual(edge_data["midpoint_edges"].shape, (6592, 2))
        self.assertEqual(edge_data["edges"].shape, (165440, 2))
        self.assertEqual(edge_data["prefix_edge_counts"][0], 0)
        self.assertEqual(edge_data["prefix_edge_counts"][1], 7892)
        self.assertEqual(edge_data["prefix_edge_counts"][304], 165440)

        rng = np.random.default_rng(20261210)
        y_q6 = rng.normal(size=(192, 6))
        report = audit_prefix_ranks(
            y_q6, edge_data, operators=build_whitney_extension()
        )
        self.assertEqual(report["prefix_count"], 305)
        self.assertEqual(report["rows"][0]["joint_rank"], 0)
        self.assertEqual(report["Y_TU"].shape, (165440, 6))

        degenerate = audit_prefix_ranks(
            np.zeros((192, 6)), edge_data, operators=build_whitney_extension()
        )
        self.assertFalse(degenerate["all_nonempty_prefixes_rank_A3_B3_joint6"])
        self.assertEqual(degenerate["rows"][1]["joint_rank"], 0)

    def test_report_does_not_claim_metric_isometry(self):
        report = audit_transfer()
        self.assertEqual(report["status"], "EXACT_COCHAIN_MAP")
        self.assertIn("No metric-isometry claim", " ".join(report["limitations"]))


if __name__ == "__main__":
    unittest.main()

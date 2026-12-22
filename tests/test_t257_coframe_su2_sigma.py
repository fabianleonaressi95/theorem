import unittest

from scripts.audit_t257_coframe_su2_sigma import (
    CENTER_CONFIDENCE,
    build_comparison,
    q6_edge_css_index,
)
from scripts.audit_q6_antipodal_isometry import EDGE_INDEX


class T257CoframeSu2SigmaTest(unittest.TestCase):
    def test_q6_edge_to_css_index_adjacent(self):
        # vertices 0=000000 and 1=000001 differ in bit0; base vertex is 0.
        idx = q6_edge_css_index(0, 1)
        self.assertIn(idx, range(192))
        edge = tuple(-1 if i == 0 else 0 for i in range(6))
        self.assertEqual(idx, EDGE_INDEX[edge])
        # orientation does not matter for the undirected edge index.
        self.assertEqual(q6_edge_css_index(1, 0), idx)

    def test_comparison_certificate_structure(self):
        data = build_comparison(t_values=[0.5])
        self.assertEqual(data["certificate"], "t257_coframe_su2_sigma_comparison")
        self.assertEqual(data["parameters"]["walks_per_t"], 8)
        self.assertEqual(data["results"]["total_walks"], 8)
        self.assertIn(data["verdict"], {
            "NO_NEAR_CENTER_SAMPLE",
            "CENTER_SIGN_MATCHES_Z2_ON_NEAR_CENTER",
            "CENTER_SIGN_MISMATCH_OR_GAUGE_DEPENDENT",
        })
        self.assertEqual(data["verification"]["result"], "PASS")
        for key in ("sign_match_all", "sign_match_near_center", "mismatch_count"):
            self.assertIn(key, data["results"])

    def test_center_confidence_threshold(self):
        self.assertGreaterEqual(CENTER_CONFIDENCE, 0.5)
        self.assertLessEqual(CENTER_CONFIDENCE, 1.0)


if __name__ == "__main__":
    unittest.main()

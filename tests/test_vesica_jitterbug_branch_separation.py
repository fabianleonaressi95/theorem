import unittest

from scripts.audit_vesica_jitterbug_branch_separation import (
    audit,
    plane_multiplicities_mo,
    plane_multiplicities_mt,
)


class StachelBranchSeparationTests(unittest.TestCase):
    def test_mo_has_eight_distinct_panel_planes(self):
        for t in (0.1, 0.25, 0.5, 0.75, 0.9):
            self.assertEqual(plane_multiplicities_mo(t), [1] * 8)

    def test_mt_has_four_panel_planes_each_doubled(self):
        for lam in (0.1, 0.2, 1.0 / 3.0, 0.4, 0.49):
            self.assertEqual(plane_multiplicities_mt(lam), [2] * 4)

    def test_branch_separation_audit(self):
        report = audit()
        self.assertEqual(report["status"], "PASS")
        self.assertEqual(report["M_O"]["distinct_panel_plane_count"], 8)
        self.assertEqual(report["M_T"]["distinct_panel_plane_count"], 4)


if __name__ == "__main__":
    unittest.main()

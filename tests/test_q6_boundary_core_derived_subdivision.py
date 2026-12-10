import unittest

from scripts.audits.q6_boundary_core_derived_subdivision import build_report


class TestQ6BoundaryCoreDerivedSubdivision(unittest.TestCase):
    def test_local_obstruction_is_repaired_after_barycentric_subdivision(self):
        report = build_report()
        self.assertEqual(
            report["status"],
            "EXACT_LOCAL_MODEL_PASS_BOUNDARY_DERIVED_STAR_SEPARATION",
        )
        self.assertTrue(report["original_boundary_star_obstruction_reproduced"])
        self.assertEqual(len(report["prefixes_checked"]), 3)
        self.assertTrue(all(
            row["all_nonadjacent_star_intersections_inside_sdK"]
            for row in report["prefixes_checked"]
        ))

    def test_scope_does_not_claim_trace_realization(self):
        report = build_report()
        self.assertIn("not identified", report["not_certified"])


if __name__ == "__main__":
    unittest.main()

import unittest

from scripts.audits.q6_ambient_codim4_6_link_screen import (
    audit_higher_codimension,
)


class Q6HigherCodimensionLinkScreenTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = audit_higher_codimension()

    def test_all_three_higher_codimension_strata_are_present(self):
        strata = self.report["strata"]
        self.assertEqual(set(strata), {"codim_3", "codim_2", "codim_1"})
        self.assertEqual(
            [strata[k]["link_dimension"] for k in ("codim_3", "codim_2", "codim_1")],
            [3, 4, 5],
        )
        self.assertTrue(all(v["ambient_faces"] > 0 for v in strata.values()))

    def test_report_does_not_overclaim_pl_recognition(self):
        self.assertFalse(self.report["pl_ball_or_sphere_claim"])
        self.assertEqual(
            self.report["status"],
            "PASS_Q6_HIGHER_CODIMENSION_DIAGNOSTIC_COMPLETED",
        )


if __name__ == "__main__":
    unittest.main()

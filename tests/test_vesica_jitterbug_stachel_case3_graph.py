import unittest

from scripts.audit_vesica_jitterbug_stachel_case3_graph import (
    Case3Scenario,
    audit_all,
)


class StachelCase3GraphTests(unittest.TestCase):
    def test_primary_case3_identifications(self):
        report = Case3Scenario().audit()
        self.assertIn(["K123", "K145"], report["knot_equivalence_classes_among_named_knots"])
        self.assertIn(["K236", "K456"], report["knot_equivalence_classes_among_named_knots"])
        self.assertIn(["Q2", "Q4"], report["quadrangle_equivalence_classes"])
        self.assertIn(["Q3", "Q5"], report["quadrangle_equivalence_classes"])
        self.assertEqual(report["collapsed_quadrangles"], ["Q1", "Q6"])

    def test_q2_additional_degeneracy(self):
        report = Case3Scenario(collapse_q2=True).audit()
        self.assertEqual(report["collapsed_quadrangles"], ["Q1", "Q2", "Q4", "Q6"])

    def test_q3_additional_degeneracy(self):
        report = Case3Scenario(collapse_q3=True).audit()
        self.assertEqual(report["collapsed_quadrangles"], ["Q1", "Q3", "Q5", "Q6"])

    def test_both_additional_degeneracies(self):
        report = Case3Scenario(collapse_q2=True, collapse_q3=True).audit()
        self.assertEqual(
            report["collapsed_quadrangles"],
            ["Q1", "Q2", "Q3", "Q4", "Q5", "Q6"],
        )

    def test_no_mechanical_dof_is_fabricated(self):
        for scenario in audit_all()["scenarios"]:
            self.assertEqual(scenario["mechanism_mobility"]["status"], "NOT_ESTABLISHED")
            self.assertIsNone(scenario["mechanism_mobility"]["internal_dof"])
            self.assertEqual(
                scenario["graph_mobility"]["status"],
                "LITERATURE_REPORTED_NOT_RECOMPUTED",
            )

    def test_audit_marks_missing_incidence_as_blocker(self):
        report = audit_all()
        self.assertEqual(report["status"], "PASS")
        self.assertIn("complete ordered endpoint incidence for all 12 spherical bars",
                      report["blocking_data"])


if __name__ == "__main__":
    unittest.main()

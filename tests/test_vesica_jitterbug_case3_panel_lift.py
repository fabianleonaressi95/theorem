"""Tests for the Case-3 spherical-graph to rigid-panel constraint assembly."""
import unittest
from scripts.audit_vesica_jitterbug_case3_panel_lift import audit, assemble, panel_incidence

class Case3PanelLiftAssemblyTests(unittest.TestCase):
    def test_expands_quotient_to_all_physical_joints(self):
        edges, incident = panel_incidence()
        self.assertEqual(len(edges), 12)
        self.assertEqual(len(incident), 8)
        self.assertTrue(all(len(value) == 3 for value in incident.values()))
        self.assertTrue(all(sum(edge in incident[p] for p in incident) == 2 for edge in edges))

    def test_plane_and_metric_constraint_counts(self):
        data = assemble()
        self.assertEqual(data["plane_matrix"].shape, (24, 44))
        self.assertEqual(data["plane_rank"], 24)
        self.assertEqual(len(data["metric_pairs"]), 24)

    def test_case3_dap_angles_are_retained_with_multiplicity(self):
        data = assemble()
        self.assertEqual(len(data["dap_cosines"]), 12)
        self.assertLess(max(abs(value - 1.0 / 3.0) for value in data["dap_cosines"]), 1e-10)

    def test_audit_does_not_claim_a_mechanical_lift(self):
        result = audit()
        self.assertEqual(result["status"], "ASSEMBLED_NOT_SOLVED")
        self.assertEqual(result["feasibility_status"], "OPEN_NONLINEAR_METRIC_SYSTEM_NOT_SOLVED")
        self.assertTrue(result["physical_joint_multiplicity_preserved"])

if __name__ == "__main__":
    unittest.main()

import unittest

from scripts.audits.q6_selected_3d_link_global_diagnostic import (
    audit_selected_3link_global_diagnostics,
)


class Q6Selected3DLinkGlobalDiagnosticTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = audit_selected_3link_global_diagnostics()

    def test_all_ambient_two_faces_are_processed(self):
        self.assertGreater(self.report["ambient_2_faces"], 0)
        self.assertGreater(self.report["distinct_threshold_states"], 0)
        self.assertGreater(self.report["nonempty_selected_states"], 0)

    def test_global_diagnostics_are_reported_without_ball_claim(self):
        self.assertTrue(self.report["all_selected_triangle_incidences_are_one_or_two"])
        self.assertIn(1, self.report["dual_component_histogram"])
        self.assertIn("boundary_euler_characteristic_histogram", self.report)
        self.assertIn("does not assert", self.report["scope"])


if __name__ == "__main__":
    unittest.main()

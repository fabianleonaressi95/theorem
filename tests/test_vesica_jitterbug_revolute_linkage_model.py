import unittest
from scripts.audit_vesica_jitterbug_revolute_linkage_model import audit

class JitterbugRevoluteLinkageModelTests(unittest.TestCase):
    def test_documented_link_and_joint_counts(self):
        report = audit()
        self.assertEqual(report["status"], "PASS")
        counts = report["counts"]
        self.assertEqual(counts["ternary_face_links"], 8)
        self.assertEqual(counts["binary_DAP_links"], 12)
        self.assertEqual(counts["total_links"], 20)
        self.assertEqual(counts["revolute_joints"], 24)
        self.assertEqual(counts["revolute_joints_per_ternary_link"], 3)
        self.assertEqual(counts["revolute_joints_per_binary_link"], 2)

    def test_generic_mobility_count_is_overconstrained(self):
        self.assertEqual(audit()["generic_spatial_mobility_count"], -6)

    def test_missing_axis_geometry_is_not_misreported_as_pass(self):
        geometry = audit()["geometric_axis_audit"]
        self.assertEqual(geometry["status"], "NOT_RUN")
        self.assertIn("No measured or CAD-derived", geometry["reason"])
        self.assertIn("PHYSICAL_AXIS_GEOMETRY_OPEN", audit()["epistemic_status"])

if __name__ == "__main__":
    unittest.main()

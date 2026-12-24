import unittest

from scripts.audits.q6_ambient_codim3_link_disks import (
    audit_codim3_link_thresholds,
)


class Q6AmbientCodim3LinkTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = audit_codim3_link_thresholds()

    def test_all_distinct_link_threshold_states_are_disks_or_spheres(self):
        r = self.report
        self.assertEqual(r["ambient_codim3_faces"], 153600)
        self.assertEqual(r["distinct_threshold_states"], 359656)
        self.assertEqual(r["full_sphere_states"], 153600)
        self.assertEqual(r["proper_disk_states"], 206056)
        self.assertTrue(r["all_proper_selected_sets_are_connected_disks"])

    def test_state_histogram(self):
        self.assertEqual(
            self.report["state_histogram"],
            {"disk": 206056, "sphere": 153600},
        )


if __name__ == "__main__":
    unittest.main()

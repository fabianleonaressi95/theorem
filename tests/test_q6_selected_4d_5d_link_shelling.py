import unittest

from scripts.audits.q6_selected_4d_5d_link_shelling import (
    audit_selected_4d_5d_link_shellings,
)


class Q6Selected4D5DLinkShellingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = audit_selected_4d_5d_link_shellings()

    def test_both_link_dimensions_are_present(self):
        self.assertIn("link_dimension_4", self.report["strata"])
        self.assertIn("link_dimension_5", self.report["strata"])
        for row in self.report["strata"].values():
            self.assertGreater(row["ambient_faces"], 0)
            self.assertGreater(row["full_sphere_states"], 0)
            self.assertGreater(row["proper_selected_states"], 0)

    def test_every_proper_state_is_classified(self):
        for row in self.report["strata"].values():
            self.assertEqual(
                row["greedy_shellable_PL_ball_states"]
                + row["greedy_stuck_inconclusive_states"],
                row["proper_selected_states"],
            )

    def test_scope_is_local_and_calibrated(self):
        self.assertIn("does not yet prove", self.report["scope"])

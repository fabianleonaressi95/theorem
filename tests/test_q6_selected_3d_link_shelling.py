import unittest

from scripts.audits.q6_selected_3d_link_shelling import audit_shellability


class Q6Selected3DLinkShellingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = audit_shellability()

    def test_closed_states_are_full_ambient_links(self):
        self.assertEqual(self.report["closed_states"], 54832)
        self.assertEqual(
            self.report["closed_states_equal_full_ambient_link"], 54832
        )

    def test_every_boundary_state_is_classified(self):
        self.assertEqual(self.report["boundary_states"], 137454)
        self.assertEqual(
            self.report["greedy_shellable_boundary_states"]
            + self.report["greedy_stuck_boundary_states"],
            137454,
        )

    def test_scope_does_not_overclaim(self):
        self.assertIn("inconclusive", self.report["scope"])

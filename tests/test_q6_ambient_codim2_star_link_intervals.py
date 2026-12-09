import unittest

from scripts.audits.q6_ambient_codim2_star_link_intervals import (
    audit_cycle_thresholds,
)


class Q6AmbientCodim2StarLinkTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = audit_cycle_thresholds()

    def test_all_codimension_two_links_are_cycles(self):
        r = self.report
        self.assertEqual(r["ambient_codim1_faces"], 161280)
        self.assertEqual(r["ambient_codim2_faces"], 222720)
        self.assertEqual(
            r["codim2_link_cycle_length_histogram"],
            {4: 184320, 6: 38400},
        )
        self.assertTrue(r["all_codim2_links_are_cycles"])

    def test_every_prefix_selects_one_interval_or_the_whole_cycle(self):
        r = self.report
        self.assertEqual(r["prefix_cuts_per_link"], 303)
        self.assertEqual(r["link_thresholds_checked"], 67484160)
        self.assertTrue(
            r["all_selected_facet_sets_are_empty_full_or_one_interval"]
        )


if __name__ == "__main__":
    unittest.main()

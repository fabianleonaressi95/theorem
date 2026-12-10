import unittest

from scripts.audits.q6_codim1_link_s0_states import (
    audit_codim1_zero_sphere_states,
)


class Q6Codim1LinkS0Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.report = audit_codim1_zero_sphere_states()

    def test_all_ambient_codimension_one_links_are_s0(self):
        self.assertEqual(self.report["ambient_codim1_faces"], 161280)
        self.assertTrue(self.report["all_ambient_links_are_two_point_spheres"])

    def test_every_prefix_selects_a_valid_subset_of_s0(self):
        self.assertEqual(self.report["prefix_cuts_per_face"], 303)
        self.assertEqual(self.report["link_cut_states_checked"], 48867840)
        self.assertTrue(
            self.report["all_selected_links_are_empty_singleton_or_full_S0"]
        )
        self.assertEqual(
            sum(self.report["selected_point_count_histogram"].values()),
            48867840,
        )


if __name__ == "__main__":
    unittest.main()
